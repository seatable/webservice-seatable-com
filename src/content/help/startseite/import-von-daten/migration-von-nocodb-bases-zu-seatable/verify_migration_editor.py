"""
Check a NocoDB -> SeaTable migration made with the migration script.
Meant to be run in the migrated base.

The script is READ-ONLY on both sides. For every imported table it compares NocoDB and SeaTable:
  * row counts (missing and extra rows);
  * every simple column, value by value (numbers, dates, selects, checkboxes, text, attachments…);
  * links: exact linked records on "many to one" sides, number of links on the other sides;
  * computed columns (formulas, lookups, rollups): the value computed by SeaTable against the
    value computed by NocoDB. This is the check that catches badly translated formulas,
    time zone shifts and wrong percentage conversions.

Rows are matched through the ID column created by the migration (ID_COLUMN). If that column was
deleted, they are matched through the display column, provided its values are unique.

Usage: paste into a Python script of the migrated base, fill in the CONFIGURATION section, run.
From a local IDE (e.g. if the SeaTable editor stops the script because it runs too long):
pip install seatable-api requests, then also set SEATABLE_API_TOKEN (and SEATABLE_SERVER_URL).
Use the same ONLY_TABLES, TABLE_PREFIX, ID_COLUMN and PERCENT_AS_FRACTION values as the migration.
"""

import json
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
SEATABLE_API_TOKEN = context.api_token or ''   # API token of the target base (read-write)

NOCODB_URL = 'https://app.nocodb.com'
NOCODB_TOKEN = ''           # NocoDB: Account > API Tokens
NOCODB_BASE_ID = ''         # starts with "p", visible in the NocoDB URL

ONLY_TABLES = None          # same value as for the migration
TABLE_PREFIX = ''           # same value as for the migration
ID_COLUMN = 'NocoDB ID'     # same value as for the migration; None if it was not created/was deleted
PERCENT_AS_FRACTION = True  # same value as for the migration

MAX_EXAMPLES = 5            # differences shown per column
NUMBER_TOLERANCE = 1e-6     # absolute tolerance when comparing numbers

NOCODB_MAX_REQUESTS_PER_SECOND = 4  # NocoDB Cloud allows 5 requests/s per user: stay below

# ===========================================================================

LINK_UIDTS = ('Links', 'LinkToAnotherRecord')
COMPUTED_UIDTS = ('Formula', 'Lookup', 'Rollup')
NOT_IMPORTED_UIDTS = ('ID', 'ForeignKey', 'Button', 'Barcode', 'QrCode', 'Count')
NUMBER_UIDTS = ('Number', 'Decimal', 'Currency', 'Year', 'AutoNumber', 'Rating', 'Duration')
DATETIME_UIDTS = ('DateTime', 'CreatedTime', 'LastModifiedTime')
TEXT_UIDTS = ('User', 'CreatedBy', 'LastModifiedBy', 'Time', 'GeoData', 'PhoneNumber')
ERROR_VALUES = ('#ERROR', '#VALUE!', '#NAME?', '#DIV/0!', '#N/A', '#REF!', '#NUM!', '#NULL!')


def log(msg=''):
    print(msg, flush=True)


# ------------------------------- NocoDB ------------------------------------

class NocoDB:
    def __init__(self, url, token):
        self.url = url.rstrip('/')
        self.session = requests.Session()
        self.session.headers['xc-token'] = token
        self._last = 0.0

    def get(self, path, **params):
        for attempt in range(6):
            wait = 1 / NOCODB_MAX_REQUESTS_PER_SECOND - (time.time() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.time()
            r = self.session.get(self.url + path, params=params, timeout=60)
            if r.status_code == 429:
                time.sleep(int(r.headers.get('Retry-After', 30)))
                continue
            if r.status_code >= 500 and attempt < 5:
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            return r.json()
        raise RuntimeError(f'NocoDB: repeated failure on {path}')

    def paged(self, path):
        rows, offset = [], 0
        while True:
            data = self.get(path, limit=1000, offset=offset)
            page = data.get('list') or []
            rows.extend(page)
            if not page or (data.get('pageInfo') or {}).get('isLastPage', True):
                return rows
            offset += len(page)


def read_nocodb(noco):
    tables = []
    for t in noco.get(f'/api/v2/meta/bases/{NOCODB_BASE_ID}/tables').get('list', []):
        if t.get('mm') or (ONLY_TABLES and t['title'] not in ONLY_TABLES):
            continue
        cols = noco.get(f'/api/v2/meta/tables/{t["id"]}').get('columns', [])
        for c in cols:
            if isinstance(c.get('meta'), str):
                try:
                    c['meta'] = json.loads(c['meta'])
                except ValueError:
                    c['meta'] = {}
        pk = next((c['title'] for c in cols if c.get('pk')), 'Id')
        user_cols = [c for c in cols if not c.get('system') and not c.get('pk')]
        pv = next((c['title'] for c in user_cols if c.get('pv')), user_cols[0]['title'] if user_cols else pk)
        tables.append({'id': t['id'], 'title': t['title'], 'pk': pk, 'pv': pv, 'columns': user_cols,
                       'records': noco.paged(f'/api/v2/tables/{t["id"]}/records')})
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

def is_empty(v):
    return v is None or v == '' or v == [] or v == {}


def as_number(v):
    if isinstance(v, bool):
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def as_datetime(v):
    try:
        d = datetime.fromisoformat(str(v).strip().replace('Z', '+00:00'))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def text_of(v):
    if v is None:
        return ''
    if isinstance(v, dict):
        for k in ('text', 'display_value', 'email', 'display_name', 'name', 'title'):
            if v.get(k) is not None:
                return str(v[k]).strip()
        return json.dumps(v, sort_keys=True, ensure_ascii=False)
    if isinstance(v, list):
        return ', '.join(text_of(x) for x in v)
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def as_list(v):
    if is_empty(v):
        return []
    return v if isinstance(v, list) else [v]


def split_multi(v):
    if isinstance(v, list):
        return [str(x) for x in v]
    return [x.strip() for x in str(v or '').split(',') if x.strip()]


def same_value(a, b):
    """Generic comparison, used for formulas, lookups and rollups."""
    if is_empty(a) and is_empty(b):
        return True, None
    if isinstance(a, list) or isinstance(b, list):
        la, lb = as_list(a), as_list(b)
        if len(la) == len(lb) and all(same_value(x, y)[0] for x, y in zip(sorted(la, key=text_of), sorted(lb, key=text_of))):
            return True, None
        if Counter(map(text_of, la)) == Counter(map(text_of, lb)):
            return True, None
        return False, None
    na, nb = as_number(a), as_number(b)
    if na is not None and nb is not None:
        return abs(na - nb) <= NUMBER_TOLERANCE, None
    if isinstance(a, str) and isinstance(b, str) and len(a) >= 10 and len(b) >= 10:
        da, db = as_datetime(a), as_datetime(b)
        if da and db:
            return compare_datetimes(da, db)
    return text_of(a) == text_of(b), None


def compare_datetimes(da, db):
    if da == db:
        return True, None
    hours = (db - da).total_seconds() / 3600
    if hours.is_integer() and abs(hours) <= 14:
        return False, f'shifted by {hours:+.0f} h (time zone?)'
    return False, None


def compare(col, nv, sv):
    """Compare a NocoDB value with the SeaTable value of the same column.
    Returns (ok, note)."""
    u = col['uidt']
    if isinstance(sv, str) and sv.strip().upper() in ERROR_VALUES:
        return False, 'SeaTable error value'
    if u in COMPUTED_UIDTS:
        return same_value(nv, sv)
    if u == 'Checkbox':
        return (bool(nv) and nv not in ('false', '0')) == bool(sv), None
    if is_empty(nv) and is_empty(sv):
        return True, None
    if u in NUMBER_UIDTS or u == 'Percent':
        na, nb = as_number(nv), as_number(sv)
        if na is not None and u == 'Percent' and PERCENT_AS_FRACTION:
            na /= 100
        return na is not None and nb is not None and abs(na - nb) <= NUMBER_TOLERANCE, None
    if u == 'Date':
        return text_of(nv)[:10] == text_of(sv)[:10], None
    if u in DATETIME_UIDTS:
        da, db = as_datetime(nv), as_datetime(sv)
        if da and db:
            return compare_datetimes(da, db)
        return False, 'unreadable date'
    if u == 'MultiSelect':
        return sorted(split_multi(nv)) == sorted(split_multi(sv)), None
    if u == 'Attachment':
        n, s = len(as_list(nv)), len(as_list(sv))
        return n == s, None if n == s else f'{n} file(s) in NocoDB, {s} in SeaTable'
    if u == 'JSON':
        try:
            a = json.loads(nv) if isinstance(nv, str) else nv
            b = json.loads(sv) if isinstance(sv, str) else sv
            return a == b, None
        except (TypeError, ValueError):
            pass
    if u in TEXT_UIDTS:
        return text_of(nv) == text_of(sv), None
    return text_of(nv) == text_of(sv), None


def short(v, size=60):
    s = text_of(v) if not isinstance(v, str) else v
    s = s.replace('\n', ' ')
    return s if len(s) <= size else s[:size - 1] + '…'


# -------------------------------- checks -----------------------------------

class Checker:
    def __init__(self, tables, base):
        self.tables = tables
        self.by_id = {t['id']: t for t in tables}
        self.base = base
        self.problems = []          # (table, column, message) for the final summary
        self.checked_columns = 0
        self.st_rows = {}           # table id -> {NocoDB id: SeaTable row}
        self.st_to_nid = {}         # table id -> {SeaTable _id: NocoDB id}

    def problem(self, table, column, message):
        self.problems.append((table, column, message))

    def match_rows(self, t, rows):
        name = TABLE_PREFIX + t['title']
        if ID_COLUMN and rows and ID_COLUMN in rows[0]:
            key = lambda row: text_of(row.get(ID_COLUMN))
            nkey = lambda rec: str(rec[t['pk']])
        else:
            values = [text_of(r.get(t['pv'])) for r in t['records']]
            if len(set(values)) != len(values):
                self.problem(name, None, f'no "{ID_COLUMN}" column and duplicate display values: '
                                         'rows cannot be matched, table not checked')
                return None
            key = lambda row: text_of(row.get(t['pv']))
            nkey = lambda rec: text_of(rec.get(t['pv']))
            log(f'  rows matched on the display column "{t["pv"]}"')
        st_by_key = {}
        for row in rows:
            st_by_key.setdefault(key(row), []).append(row)
        matched = {}
        for rec in t['records']:
            candidates = st_by_key.pop(nkey(rec), [])
            if candidates:
                matched[str(rec[t['pk']])] = candidates[0]
                if len(candidates) > 1:
                    self.problem(name, None, f'record {nkey(rec)} imported {len(candidates)} times')
        missing = len(t['records']) - len(matched)
        extra = sum(len(v) for v in st_by_key.values())
        log(f'  rows: NocoDB {len(t["records"])}, SeaTable {len(rows)}, matched {len(matched)}')
        if missing:
            self.problem(name, None, f'{missing} NocoDB record(s) not found in SeaTable')
        if extra:
            self.problem(name, None, f'{extra} SeaTable row(s) without NocoDB counterpart')
        return matched

    def load(self):
        existing = {t['name'] for t in self.base.list_tables()}
        for t in self.tables:
            name = TABLE_PREFIX + t['title']
            log(f'\n== {name}')
            if name not in existing:
                self.problem(name, None, 'table missing in SeaTable')
                log('  ! table missing in SeaTable')
                continue
            rows = read_seatable_rows(self.base, name)
            matched = self.match_rows(t, rows)
            if matched is None:
                log('  ! rows cannot be matched')
                continue
            self.st_rows[t['id']] = matched
            self.st_to_nid[t['id']] = {row['_id']: nid for nid, row in matched.items()}
            t['st_columns'] = {c['name']: c for c in self.base.list_columns(name)}

    def check_table(self, t):
        name = TABLE_PREFIX + t['title']
        matched = self.st_rows.get(t['id'])
        if matched is None:
            return
        log(f'\n== {name}: columns')
        records = {str(r[t['pk']]): r for r in t['records']}
        for col in t['columns']:
            title, u = col['title'], col['uidt']
            if u in NOT_IMPORTED_UIDTS:
                continue
            if title not in t['st_columns']:
                self.problem(name, title, 'column missing in SeaTable')
                log(f'  ! {title}: column missing in SeaTable')
                continue
            self.checked_columns += 1
            if u in LINK_UIDTS:
                diffs = self.check_link(t, col, records, matched)
            else:
                diffs = []
                for nid, row in matched.items():
                    ok, note = compare(col, records[nid].get(title), row.get(title))
                    if not ok:
                        diffs.append((nid, records[nid].get(title), row.get(title), note))
            st_type = t['st_columns'][title]['type']
            if not diffs:
                log(f'  ok  {title} ({u} -> {st_type})')
                continue
            log(f'  !!  {title} ({u} -> {st_type}): {len(diffs)} difference(s) out of {len(matched)} rows')
            notes = Counter(d[3] for d in diffs if d[3])
            for note, n in notes.items():
                log(f'        {n} × {note}')
            for nid, nv, sv, note in diffs[:MAX_EXAMPLES]:
                log(f'        record {nid}: NocoDB «{short(nv)}»  SeaTable «{short(sv)}»')
            summary = f'{len(diffs)} difference(s)'
            if notes:
                summary += ' (' + ', '.join(notes) + ')'
            self.problem(name, title, summary)

    def check_link(self, t, col, records, matched):
        """Exact IDs when NocoDB returns the linked record(s), link counts otherwise."""
        target_id = (col.get('colOptions') or {}).get('fk_related_model_id')
        target = self.by_id.get(target_id)
        back = self.st_to_nid.get(target_id, {})
        diffs = []
        for nid, row in matched.items():
            nv, sv = records[nid].get(col['title']), as_list(row.get(col['title']))
            st_ids = sorted(back.get(x.get('row_id') if isinstance(x, dict) else x, '?') for x in sv)
            if isinstance(nv, (dict, list)) and target:
                pk = target['pk']
                noco_ids = sorted(str(x.get(pk, x.get('Id', x.get('id')))) if isinstance(x, dict) else str(x)
                                  for x in as_list(nv))
                if noco_ids != st_ids:
                    diffs.append((nid, ', '.join(noco_ids), ', '.join(st_ids), None))
            else:
                count = int(nv or 0)
                if count != len(sv):
                    diffs.append((nid, f'{count} link(s)', f'{len(sv)} link(s)', 'different number of links'))
        return diffs

    def run(self):
        self.load()
        for t in self.tables:
            self.check_table(t)


# --------------------------------- main ------------------------------------

if not (NOCODB_TOKEN and NOCODB_BASE_ID):
    raise SystemExit('Please set NOCODB_TOKEN and NOCODB_BASE_ID in the CONFIGURATION section.')
if not SEATABLE_API_TOKEN:
    raise SystemExit('Please set SEATABLE_API_TOKEN in the CONFIGURATION section (needed outside the SeaTable script editor).')

log('== Reading NocoDB')
nocodb_tables = read_nocodb(NocoDB(NOCODB_URL, NOCODB_TOKEN))
log(f'  {len(nocodb_tables)} table(s), {sum(len(t["records"]) for t in nocodb_tables)} record(s)')

seatable = Base(SEATABLE_API_TOKEN, SEATABLE_SERVER_URL)
seatable.auth()
checker = Checker(nocodb_tables, seatable)
checker.run()

log('\n== Summary')
log(f'{len(nocodb_tables)} table(s), {checker.checked_columns} column(s) checked')
if not checker.problems:
    log('No difference found.')
else:
    log(f'{len(checker.problems)} problem(s):')
    for table, column, message in checker.problems:
        log(f'- {table}' + (f'.{column}' if column else '') + f': {message}')
log('\nNot checked: display formats (currency, percent, date format), views, column order.')
