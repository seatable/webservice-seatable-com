"""
Check a Baserow -> SeaTable migration made with the migration script.
Meant to be run in the migrated base.

The script is READ-ONLY on both sides. For every imported table it compares Baserow and SeaTable:
  * row counts (missing and extra rows);
  * every simple column, value by value (numbers, dates, selects, checkboxes, text, files…);
  * links: the exact linked rows, on both sides of each relation;
  * computed columns (formulas, lookups, rollups, counts): the value computed by SeaTable against
    the value computed by Baserow. This is the check that catches badly translated formulas,
    time zone shifts and wrong percentage conversions.

Rows are matched through the ID column created by the migration (ID_COLUMN). If that column was
deleted, they are matched through the first column, provided its values are unique.

Usage: paste into a Python script of the migrated base, fill in the CONFIGURATION section, run.
From a local IDE (e.g. if the SeaTable editor stops the script because it runs too long):
pip install seatable-api requests, then also set SEATABLE_API_TOKEN (and SEATABLE_SERVER_URL).
Use the same ONLY_TABLES, TABLE_PREFIX, ID_COLUMN and PERCENT_AS_FRACTION values as the migration.
"""

import json
import re
import time
from collections import Counter
from datetime import datetime, timezone

import requests
from seatable_api import Base, context

# ============================== CONFIGURATION ==============================

# SeaTable: filled in automatically when run from the SeaTable script editor.
# To run from a local IDE (no execution time limit), replace '' with the base API token
# and, for a self-hosted server, the server URL.
SEATABLE_SERVER_URL = context.server_url or 'https://cloud.seatable.io'
SEATABLE_API_TOKEN = context.api_token or ''   # API token of the migrated base

BASEROW_URL = 'https://api.baserow.io'   # self-hosted Baserow: URL of your server
BASEROW_TOKEN = ''          # Baserow: Settings > Database tokens (read permission is enough)
BASEROW_DATABASE_ID = ''    # number after /database/ in the Baserow URL

ONLY_TABLES = None          # same value as for the migration
TABLE_PREFIX = ''           # same value as for the migration
ID_COLUMN = 'Baserow ID'    # same value as for the migration; None if it was not created/was deleted
PERCENT_AS_FRACTION = True  # same value as for the migration

MAX_EXAMPLES = 5            # differences shown per column
NUMBER_TOLERANCE = 1e-6     # tolerance when comparing numbers

# ===========================================================================

SKIPPED_TYPES = ('button', 'password', 'form_view_edit_row')
COMPUTED_TYPES = ('formula', 'count', 'rollup', 'lookup')
NUMBER_TYPES = ('number', 'rating', 'autonumber', 'duration')
DATE_TYPES = ('date', 'created_on', 'last_modified')


def log(msg=''):
    print(msg, flush=True)


# ------------------------------- Baserow -----------------------------------

class Baserow:
    """Read-only client for the Baserow REST API, authenticated with a database token."""

    def __init__(self, url, token):
        url = url.rstrip('/')
        # The API of Baserow Cloud is not served by the address shown in the browser
        self.url = 'https://api.baserow.io' if url.endswith('//baserow.io') else url
        self.session = requests.Session()
        self.session.headers['Authorization'] = f'Token {token}'

    def get(self, path, **params):
        for attempt in range(6):
            r = self.session.get(self.url + path, params=params, timeout=120)
            if (r.status_code == 429 or r.status_code >= 500) and attempt < 5:
                time.sleep(int(r.headers.get('Retry-After') or 2 ** attempt))
                continue
            if r.status_code in (401, 403):
                raise SystemExit(f'Baserow refused access to {path}: check BASEROW_TOKEN and its read '
                                 f'permission on the tables of the database. {r.text[:200]}')
            r.raise_for_status()
            return r.json()

    def rows(self, table_id):
        rows, page = [], 1
        while True:
            data = self.get(f'/api/database/rows/table/{table_id}/', size=200, page=page)
            rows.extend(data['results'])
            if not data.get('next'):
                return rows
            page += 1


def safe_name(name, used):
    """Same renaming rules as in the migration script."""
    clean = re.sub(r'\s+', ' ', re.sub(r'[.{}`]', ' ', name)).strip().lstrip('_') or 'Column'
    result, n = clean, 2
    while result.lower() in used:
        result, n = f'{clean} ({n})', n + 1
    used.add(result.lower())
    return result


def read_baserow(baserow):
    tables, table_names = [], set()
    available = baserow.get('/api/database/tables/all-tables/')
    for t in sorted(available, key=lambda t: (t['order'], t['id'])):
        if str(t['database_id']) != str(BASEROW_DATABASE_ID) or (ONLY_TABLES and t['name'] not in ONLY_TABLES):
            continue
        fields = baserow.get(f'/api/database/fields/table/{t["id"]}/')
        fields.sort(key=lambda f: not f.get('primary'))
        used = {ID_COLUMN.lower()} if ID_COLUMN else set()
        for f in fields:
            f['key'] = f'field_{f["id"]}'
            f['title'] = safe_name(f['name'], used)
        tables.append({'id': t['id'], 'name': safe_name(TABLE_PREFIX + t['name'], table_names),
                       'fields': fields, 'rows': baserow.rows(t['id'])})
    return tables


# ------------------------------ SeaTable -----------------------------------

def read_seatable_rows(base, table_name):
    rows, start = [], 0
    while True:
        page = base.list_rows(table_name, start=start, limit=1000)
        rows.extend(page)
        if len(page) < 1000:
            return rows
        start += len(page)


# ----------------------------- comparison ----------------------------------

def plain(value):
    """Simplify a Baserow value: options, linked rows, collaborators and files become text."""
    if isinstance(value, list):
        return [plain(v) for v in value]
    if isinstance(value, dict):
        if 'value' in value:
            return plain(value['value'])
        for k in ('visible_name', 'name', 'url', 'display_value', 'text'):
            if value.get(k) is not None:
                return value[k]
        return json.dumps(value, sort_keys=True, ensure_ascii=False)
    return value


def flatten(value):
    """List of the non-empty elements of a value, nested lists included."""
    if isinstance(value, list):
        return [x for v in value for x in flatten(v)]
    return [] if value is None or value == '' else [value]


def is_error(value):
    """Baserow returns NaN where SeaTable returns an error such as #DIV/0!"""
    return value == 'NaN' or (isinstance(value, str) and re.fullmatch(r'#[A-Z/0]+[!?]?', value) is not None)


def as_number(v):
    if isinstance(v, bool):
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def as_datetime(v):
    s = str(v).strip()
    if not re.match(r'^\d{4}-\d{2}-\d{2}', s):
        return None
    try:
        d = datetime.fromisoformat(s.replace('Z', '+00:00'))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def text_of(v):
    if isinstance(v, list):
        return ', '.join(text_of(x) for x in flatten(v))
    if v is None:
        return ''
    if isinstance(v, bool):
        return 'true' if v else 'false'
    n = as_number(v)
    if n is not None and n == n and n.is_integer() and abs(n) < 1e15 and not str(v).startswith(('0', '+')):
        return str(int(n))
    return str(v).strip()


def compare_dates(a, b, with_time):
    """Compare two dates; dates without a time are compared as calendar days."""
    if not with_time:
        return str(a)[:10] == str(b)[:10], None
    da, db = as_datetime(a), as_datetime(b)
    if not da or not db:
        return str(a) == str(b), None
    # SeaTable stores date and time with a precision of one minute
    minutes = (db - da).total_seconds() / 60
    if abs(minutes) < 1:
        return True, None
    if minutes % 60 == 0 and abs(minutes) <= 14 * 60:
        return False, f'shifted by {minutes / 60:+.0f} h (time zone?)'
    return False, None


def compare_values(a, b, scale, with_time):
    """Generic comparison, used for formulas, lookups, rollups and counts."""
    a, b = flatten(plain(a)), flatten(plain(b))
    if not a and not b:
        return True, None
    if len(a) == len(b) == 1:
        a, b = a[0], b[0]
        if is_error(a) or is_error(b):
            return is_error(a) and is_error(b), None if is_error(a) else 'SeaTable error value'
        if isinstance(a, bool) or isinstance(b, bool):
            return text_of(a) == text_of(b), None
        na, nb = as_number(a), as_number(b)
        if na is not None and nb is not None:
            return abs(na / scale - nb) <= NUMBER_TOLERANCE * max(1, abs(nb)), None
        if as_datetime(a) and as_datetime(b):
            return compare_dates(a, b, with_time)
        return text_of(a) == text_of(b), None
    numbers = [as_number(x) for x in a + b]
    if len(a) == len(b) and None not in numbers:
        pairs = zip(sorted(numbers[:len(a)]), sorted(numbers[len(a):]))
        return all(abs(x / scale - y) <= NUMBER_TOLERANCE * max(1, abs(y)) for x, y in pairs), None
    if len(a) == len(b) and all(as_datetime(x) for x in a + b):
        return all(compare_dates(x, y, with_time)[0] for x, y in zip(sorted(a), sorted(b))), None
    a, b = (sorted(text_of(part) for x in values for part in text_of(x).split(', ')) for values in (a, b))
    return a == b, None


def short(v, size=60):
    s = text_of(plain(v)).replace('\n', ' ')
    return s if len(s) <= size else s[:size - 1] + '…'


# -------------------------------- checks -----------------------------------

class Checker:
    def __init__(self, tables, base):
        self.tables = tables
        self.fields = {f['id']: f for t in tables for f in t['fields']}
        self.base = base
        self.problems = []          # (table, column, message) for the final summary
        self.checked_columns = 0
        self.empty_zeros = 0        # computed cells: 0 in Baserow, empty in SeaTable
        self.matched = {}           # table id -> {Baserow row ID: SeaTable row}
        self.baserow_ids = {}       # table id -> {SeaTable _id: Baserow row ID}

    def problem(self, table, column, message):
        self.problems.append((table, column, message))

    def scale(self, field):
        """100 if the SeaTable column contains 0.5 where Baserow contains 50."""
        if not PERCENT_AS_FRACTION:
            return 1
        if field['type'] == 'number':
            affixes = (field.get('number_prefix') or '').strip(), (field.get('number_suffix') or '').strip()
            return 100 if '%' in affixes else 1
        if field['type'] in ('lookup', 'rollup') and field.get('target_field_id') in self.fields:
            return self.scale(self.fields[field['target_field_id']])
        return 1

    def match_rows(self, t, rows):
        if ID_COLUMN and ID_COLUMN in t['columns']:
            key, baserow_key = (lambda row: str(row.get(ID_COLUMN) or '')), (lambda r: str(r['id']))
        else:
            first = t['fields'][0]
            values = [text_of(plain(r.get(first['key']))) for r in t['rows']]
            if len(set(values)) != len(values):
                self.problem(t['name'], None, f'no "{ID_COLUMN}" column and duplicate values in the first '
                                              'column: rows cannot be matched, table not checked')
                return None
            key = lambda row: text_of(row.get(first['title']))
            baserow_key = lambda r: text_of(plain(r.get(first['key'])))
            log(f'  rows matched on the first column "{first["title"]}"')
        by_key = {}
        for row in rows:
            by_key.setdefault(key(row), []).append(row)
        matched = {}
        for r in t['rows']:
            candidates = by_key.pop(baserow_key(r), [])
            if candidates:
                matched[r['id']] = candidates[0]
                if len(candidates) > 1:
                    self.problem(t['name'], None, f'row {r["id"]} imported {len(candidates)} times')
        missing, extra = len(t['rows']) - len(matched), sum(len(v) for v in by_key.values())
        log(f'  rows: Baserow {len(t["rows"])}, SeaTable {len(rows)}, matched {len(matched)}')
        if missing:
            self.problem(t['name'], None, f'{missing} Baserow row(s) not found in SeaTable')
        if extra:
            self.problem(t['name'], None, f'{extra} SeaTable row(s) without Baserow counterpart')
        return matched

    def load(self):
        existing = {t['name']: t for t in self.base.list_tables()}
        for t in self.tables:
            log(f'\n== {t["name"]}')
            if t['name'] not in existing:
                self.problem(t['name'], None, 'table missing in SeaTable')
                log('  ! table missing in SeaTable')
                continue
            t['seatable_id'] = existing[t['name']]['_id']
            t['columns'] = {c['name']: c for c in self.base.list_columns(t['name'])}
            matched = self.match_rows(t, read_seatable_rows(self.base, t['name']))
            if matched is None:
                log('  ! rows cannot be matched')
                continue
            self.matched[t['id']] = matched
            self.baserow_ids[t['id']] = {row['_id']: i for i, row in matched.items()}

    def check_table(self, t):
        matched = self.matched.get(t['id'])
        if matched is None:
            return
        log(f'\n== {t["name"]}: columns')
        rows = {r['id']: r for r in t['rows']}
        for f in t['fields']:
            if f['type'] in SKIPPED_TYPES or \
                    (f['type'] == 'link_row' and f['link_row_table_id'] not in self.matched):
                continue
            title = f['title']
            column = t['columns'].get(title)
            if not column:
                self.problem(t['name'], title, 'column missing in SeaTable')
                log(f'  !!  {title}: column missing in SeaTable')
                continue
            self.checked_columns += 1
            if f['type'] == 'link_row':
                diffs = self.check_link(t, f, column, rows, matched)
            else:
                # Static values and number columns are converted once, when the rows are inserted
                scale = self.scale(f) if column['type'] in ('number', 'link-formula') else 1
                diffs = []
                for i, row in matched.items():
                    value = rows[i].get(f['key'])
                    ok, note = self.compare(f, column, value, row.get(title), scale)
                    if not ok:
                        diffs.append((i, value, row.get(title), note))
            label = f'{title} ({f["type"]} -> {column["type"]})'
            if not diffs:
                log(f'  ok  {label}')
                continue
            log(f'  !!  {label}: {len(diffs)} difference(s) out of {len(matched)} rows')
            notes = Counter(d[3] for d in diffs if d[3])
            for note, n in notes.items():
                log(f'        {n} × {note}')
            for i, a, b, _ in diffs[:MAX_EXAMPLES]:
                log(f'        row {i}: Baserow «{short(a)}»  SeaTable «{short(b)}»')
            self.problem(t['name'], title, f'{len(diffs)} difference(s)'
                         + (f' ({", ".join(notes)})' if notes else ''))

    def compare(self, f, column, a, b, scale):
        """Compare a Baserow value with the SeaTable value of the same column: (ok, note)."""
        t = f['type']
        if t in COMPUTED_TYPES:
            if f.get('formula_type') == 'boolean' and is_error(b):
                return False, 'SeaTable error value'
            if f.get('formula_type') == 'boolean':
                return bool(a) == (b is True or b == 'true'), None
            if f.get('array_formula_type') == 'single_file' and isinstance(b, list):
                return len(a or []) == len(flatten(b)), None  # SeaTable may rename files: "name (1).pdf"
            if b in (None, '') and as_number(a) == 0:  # no linked rows: 0 in Baserow, empty in SeaTable
                self.empty_zeros += 1
                return True, None
            return compare_values(a, b, scale, bool(f.get('date_include_time')))
        if t == 'boolean':
            return bool(a) == bool(b), None
        if t == 'rating':
            return (a or 0) == (b or 0), None
        if t == 'file':
            n, s = len(a or []), len(b or [])
            return n == s, None if n == s else f'{n} file(s) in Baserow, {s} in SeaTable'
        a, b = plain(a), plain(b)
        if not flatten(a) and not flatten(b):
            return True, None
        if t in NUMBER_TYPES and column['type'] != 'text':
            x, y = as_number(a), as_number(b)
            return x is not None and y is not None and \
                abs(x / scale - y) <= NUMBER_TOLERANCE * max(1, abs(y)), None
        if t in DATE_TYPES and column['type'] == 'date':
            return compare_dates(a, b, bool(f.get('date_include_time')))
        if t == 'multiple_select':
            return sorted(map(str, a or [])) == sorted(map(str, b or [])), None
        return text_of(a) == text_of(b), None

    def check_link(self, t, f, column, rows, matched):
        """Exact comparison of the linked rows."""
        back = self.baserow_ids[f['link_row_table_id']]
        diffs = []
        for i, row in matched.items():
            expected = sorted(v['id'] for v in rows[i].get(f['key']) or [])
            linked = row.get(f['title']) or []
            if len(linked) >= 50:  # list_rows returns 50 links at most: read them all
                linked = self.all_links(t, column, row['_id'])
            found = [back.get(x.get('row_id') if isinstance(x, dict) else x) for x in linked]
            if None in found or sorted(found) != expected:
                note = None if len(found) == len(expected) else 'different number of links'
                diffs.append((i, expected, [x or '?' for x in found], note))
        return diffs

    def all_links(self, t, column, row_id):
        links = []
        while True:
            query = [{'row_id': row_id, 'offset': len(links), 'limit': 100}]
            page = self.base.get_linked_records(t['seatable_id'], column['key'], query).get(row_id) or []
            links.extend(page)
            if len(page) < 100:
                return links

    def run(self):
        self.load()
        for t in self.tables:
            self.check_table(t)


# --------------------------------- main ------------------------------------

def main():
    if not (BASEROW_TOKEN and BASEROW_DATABASE_ID):
        raise SystemExit('Please set BASEROW_TOKEN and BASEROW_DATABASE_ID in the CONFIGURATION section.')
    if not SEATABLE_API_TOKEN:
        raise SystemExit('Please set SEATABLE_API_TOKEN in the CONFIGURATION section '
                         '(needed outside the SeaTable script editor).')

    log('== Reading Baserow')
    tables = read_baserow(Baserow(BASEROW_URL, BASEROW_TOKEN))
    if not tables:
        raise SystemExit('No table found: check BASEROW_DATABASE_ID, ONLY_TABLES and the permissions of the token.')
    log(f'  {len(tables)} table(s), {sum(len(t["rows"]) for t in tables)} row(s)')

    base = Base(SEATABLE_API_TOKEN, SEATABLE_SERVER_URL)
    base.auth()
    checker = Checker(tables, base)
    checker.run()

    log('\n== Summary')
    log(f'{len(tables)} table(s), {checker.checked_columns} column(s) checked')
    if not checker.problems:
        log('No difference found.')
    else:
        log(f'{len(checker.problems)} problem(s):')
        for table, column, message in checker.problems:
            log(f'- {table}' + (f'.{column}' if column else '') + f': {message}')
    if checker.empty_zeros:
        log(f'{checker.empty_zeros} computed cell(s) are empty in SeaTable and 0 in Baserow (no linked rows or '
            'empty source cell): not counted as differences.')
    log('\nNot checked: display formats (currency, percent, date format), views, column order.')


main()
