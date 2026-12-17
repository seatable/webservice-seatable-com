"""
Migrate a Baserow database to the current SeaTable base.

Usage
-----
1. Create a Python script in the target SeaTable base and paste this file into it.
2. Fill in the CONFIGURATION section (Baserow database token and database ID).
3. Run it once with SIMULATION = True to see what would be done, then with SIMULATION = False.
The SeaTable token is provided automatically by the script context.

Running from a local IDE (e.g. if the SeaTable editor stops the script because it runs too
long): pip install seatable-api requests, then set SEATABLE_API_TOKEN (and SEATABLE_SERVER_URL
for a self-hosted server) in the CONFIGURATION section.

Security: a script stored in a base can be read by the collaborators of that base.
Remove the Baserow token from the script once the migration is done.

Steps
-----
1. Read Baserow: tables, fields (types, options, formulas, links), rows. Nothing is ever written.
2. Create the tables and simple columns in SeaTable, then insert the rows.
3. Create the link columns (both sides of each relation) and the links.
4. Create the computed columns: count, lookup and rollup fields as link-formula columns (formula
   column as a fallback), formulas translated into SeaTable formulas. Columns that cannot be
   recreated are imported as static values. Everything that needs checking is listed in the
   final report.
"""

import json
import re
import time

import requests
from seatable_api import Base, context
from seatable_api.constants import ColumnTypes

# ============================== CONFIGURATION ==============================

# SeaTable: filled in automatically when run from the SeaTable script editor.
# To run from a local IDE (no execution time limit), replace '' with the base API token
# and, for a self-hosted server, the server URL.
SEATABLE_SERVER_URL = context.server_url or 'https://cloud.seatable.io'
SEATABLE_API_TOKEN = context.api_token or ''   # API token of the target base (read-write)

BASEROW_URL = 'https://api.baserow.io'   # self-hosted Baserow: URL of your server
BASEROW_TOKEN = ''          # Baserow: Settings > Database tokens (read permission is enough)
BASEROW_DATABASE_ID = ''    # number after /database/ in the Baserow URL

SIMULATION = True           # True: read Baserow and log what would be done, without changing SeaTable

ONLY_TABLES = None          # e.g. ['Customers', 'Orders']; None = all tables
TABLE_PREFIX = ''           # prefix added to the names of the tables created in SeaTable
ID_COLUMN = 'Baserow ID'    # column holding the original row ID (traceability); None = no column
IMPORT_FILES = True         # download the files and upload them to SeaTable
PERCENT_AS_FRACTION = True  # Baserow stores 50 for 50 %; SeaTable (percent format) expects 0.5
PREFER_LINK_FORMULA = True  # lookups/rollups as link-formula columns (falls back to formula columns)

# ===========================================================================

REPORT = []


def log(msg):
    print(msg, flush=True)


def warn(msg):
    REPORT.append(msg)
    log('  ! ' + msg)


def plan(msg):
    """Log an action that is only simulated."""
    log('  [simulation] ' + msg)


def chunks(items, size=1000):
    for i in range(0, len(items), size):
        yield items[i:i + size]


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
                delay = int(r.headers.get('Retry-After') or 2 ** attempt)
                log(f'  (Baserow: HTTP {r.status_code}, new attempt in {delay} s)')
                time.sleep(delay)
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


def download(url):
    # File URLs are public: the Baserow token is deliberately not sent to the file storage
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    return r.content


SKIPPED_TYPES = ('button', 'password', 'form_view_edit_row')
COMPUTED_TYPES = ('formula', 'count', 'rollup', 'lookup')


def safe_name(name, used):
    """Unique name without the characters that would make it unusable in SeaTable formulas
    (dots and braces), and without the leading underscore of the SeaTable system columns."""
    clean = re.sub(r'\s+', ' ', re.sub(r'[.{}`]', ' ', name)).strip().lstrip('_') or 'Column'
    result, n = clean, 2
    while result.lower() in used:
        result, n = f'{clean} ({n})', n + 1
    used.add(result.lower())
    return result


def extract(baserow, database_id):
    """Read the whole Baserow database and return the list of its tables."""
    log('== Reading Baserow')
    available = baserow.get('/api/database/tables/all-tables/')
    selected = [t for t in available if str(t['database_id']) == str(database_id)]
    if not selected:
        raise SystemExit(f'No table found in database {database_id}: check BASEROW_DATABASE_ID and the '
                         'permissions of the token. Databases this token can access: '
                         f'{sorted({t["database_id"] for t in available}) or "none"}')
    tables, table_names = [], set()
    for t in sorted(selected, key=lambda t: (t['order'], t['id'])):
        if ONLY_TABLES and t['name'] not in ONLY_TABLES:
            continue
        fields = baserow.get(f'/api/database/fields/table/{t["id"]}/')
        fields.sort(key=lambda f: not f.get('primary'))  # the primary field becomes the first column
        used = {ID_COLUMN.lower()} if ID_COLUMN else set()
        for f in fields:
            f['key'] = f'field_{f["id"]}'
            f['title'] = safe_name(f['name'], used)
        rows = baserow.rows(t['id'])
        log(f'  {t["name"]}: {len(fields)} fields, {len(rows)} rows')
        tables.append({'id': t['id'], 'name': safe_name(TABLE_PREFIX + t['name'], table_names),
                       'fields': fields, 'rows': rows})
    return tables


# --------------------------- value conversion ------------------------------

def plain(value):
    """Simplify a Baserow value: options, linked rows, collaborators and files become text."""
    if isinstance(value, list):
        return [plain(v) for v in value]
    if isinstance(value, dict):
        if 'value' in value:                       # option, linked row or lookup item
            return plain(value['value'])
        for k in ('visible_name', 'name', 'url'):  # file, collaborator, link
            if value.get(k):
                return value[k]
        return json.dumps(value, ensure_ascii=False)
    return value


def to_text(value):
    value = plain(value)
    if value is None or value == 'NaN':
        return None
    if isinstance(value, bool):
        return 'true' if value else 'false'
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    if isinstance(value, list):
        return ', '.join(t for t in (to_text(v) for v in value) if t) or None
    return str(value)


def to_number(value):
    """Baserow returns numbers as strings ("12.50"); divisions by zero are returned as "NaN"."""
    try:
        n = float(value)
    except (TypeError, ValueError):
        return None
    if n != n or n in (float('inf'), float('-inf')):
        return None
    return int(n) if n.is_integer() else n


# ------------------------------ SeaTable -----------------------------------

def st(fn, *args, **kwargs):
    """SeaTable call, retried when the rate limit is hit."""
    for attempt in range(5):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            if ('429' in str(e) or 'too many' in str(e).lower()) and attempt < 4:
                time.sleep(15 * (attempt + 1))
                continue
            raise


FIRST_COLUMN_TYPES = ('text', 'number', 'date', 'single-select')  # other types: text

# Baserow number_separator -> SeaTable (decimal, thousands)
SEPARATORS = {'SPACE_COMMA': ('comma', 'space'), 'SPACE_PERIOD': ('dot', 'space'),
              'COMMA_PERIOD': ('dot', 'comma'), 'PERIOD_COMMA': ('comma', 'dot')}
CURRENCIES = {'$': 'dollar', '€': 'euro', '¥': 'yuan'}
RATE_STYLES = {'heart': 'dtable-icon-like', 'thumbs-up': 'dtable-icon-praise', 'flag': 'dtable-icon-flag'}

# Baserow colors, from the lightest to the darkest shade: light-blue, blue, dark-blue, darker-blue…
SHADES = ('light', '', 'dark', 'darker')
COLORS = {
    'blue': ('#F0F4FC', '#DAE4FD', '#ACC8F8', '#689EF1'), 'green': ('#ECFCF1', '#D0F6DC', '#A0EEBA', '#41DD75'),
    'cyan': ('#CFF5FA', '#A0EBF5', '#70E0EF', '#41D6EA'), 'orange': ('#FFFBF0', '#FFF4DA', '#FFE9B4', '#FFD269'),
    'yellow': ('#FFFBF0', '#FFE9B4', '#FFDD8F', '#FFD269'), 'red': ('#FFF2F0', '#FFDEDA', '#FFBDB4', '#FF7B69'),
    'brown': ('#F5E6DC', '#F5CEB0', '#F5C098', '#F5A96E'), 'purple': ('#F9F1FD', '#DFB9F7', '#CF96F2', '#BF73EE'),
    'pink': ('#F7E1F2', '#F7B2E7', '#F285D9', '#FF6DDE'), 'gray': ('#F5F5F5', '#D7D8D9', '#CDCECD', '#B5B5B7')}


def color_code(name, shade=None):
    """Hexadecimal code of a Baserow color name, optionally in another shade."""
    prefix, _, hue = (name or '').rpartition('-')
    if hue not in COLORS:
        hue = 'gray'
    shade = prefix if shade is None else shade
    return COLORS[hue][SHADES.index(shade) if shade in SHADES else 3]


def is_percent(field):
    return '%' in ((field.get('number_suffix') or '').strip(), (field.get('number_prefix') or '').strip())


def number_data(field):
    """column_data of a number column. SeaTable rejects partial data: all keys are mandatory."""
    prefix, suffix = (field.get('number_prefix') or '').strip(), (field.get('number_suffix') or '').strip()
    decimals = int(field.get('number_decimal_places') or 0)
    decimal, thousands = SEPARATORS.get(field.get('number_separator') or '', ('dot', 'no'))
    data = {'format': 'number', 'decimal': decimal, 'thousands': thousands,
            'enable_precision': decimals > 0, 'precision': decimals}
    if is_percent(field) and PERCENT_AS_FRACTION:
        data['format'] = 'percent'
    elif (prefix or suffix) in CURRENCIES:
        data['format'] = CURRENCIES[prefix or suffix]
    elif prefix or suffix:  # any other unit: custom currency symbol
        data.update({'format': 'custom_currency', 'currency_symbol': prefix or suffix,
                     'currency_symbol_position': 'before' if prefix else 'after'})
        if prefix and suffix:
            warn(f'"{field["name"]}": suffix "{suffix}" not kept (SeaTable allows a prefix or a suffix)')
    return data


def date_data(field):
    fmt = {'EU': 'DD/MM/YYYY', 'US': 'M/D/YYYY'}.get(field.get('date_format'), 'YYYY-MM-DD')
    if field.get('date_include_time'):  # the SeaTable API rejects "DD/MM/YYYY HH:mm"
        fmt = fmt.replace('/MM/', '.MM.') + ' HH:mm'
    return {'format': fmt}


def column_spec(field):
    """SeaTable column type and column_data for a simple Baserow field."""
    t = field['type']
    if t == 'long_text':
        return 'long-text', None
    if t in ('url', 'email', 'file'):
        return t, None
    if t == 'number':
        return 'number', number_data(field)
    if t == 'autonumber':
        return 'number', number_data({})
    if t == 'rating':
        return 'rate', {'rate_max_number': int(field.get('max_value') or 5),
                        'rate_style_color': color_code(field.get('color'), 'darker'),
                        'rate_style_type': RATE_STYLES.get(field.get('style'), 'dtable-icon-rate')}
    if t == 'boolean':
        return 'checkbox', None
    if t in ('date', 'created_on', 'last_modified'):
        return 'date', date_data(field)
    if t == 'duration':
        with_seconds = 's' in (field.get('duration_format') or '')
        return 'duration', {'format': 'duration', 'duration_format': 'h:mm:ss' if with_seconds else 'h:mm'}
    if t == 'single_select' or (t == 'ai' and field.get('ai_output_type') == 'choice'):
        return 'single-select', None
    if t == 'multiple_select':
        return 'multiple-select', None
    if t == 'ai':
        return 'long-text', None
    return 'text', None  # text, phone_number, uuid, created_by, multiple_collaborators, unknown types


# ------------------------- formula translation -----------------------------

class Unsupported(Exception):
    """The formula cannot be translated: the column is imported as static values."""


TOKENS = re.compile(r'''
    (?P<space>\s+|//[^\n]*|/\*.*?\*/)
  | (?P<num>\d+(?:\.\d+)?)
  | (?P<str>"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')
  | (?P<name>[A-Za-z_][A-Za-z0-9_]*)
  | (?P<op>!=|<=|>=|&&|\|\||[-+*/=<>(),])
''', re.X | re.S)

# Binary operators, from the lowest to the highest priority, with the equivalent function
OPERATORS = [{'||': 'or'}, {'&&': 'and'}, {'=': 'equal', '!=': 'not_equal'},
             {'>': 'greater_than', '<': 'less_than', '>=': 'greater_than_or_equal', '<=': 'less_than_or_equal'},
             {'+': 'add', '-': 'minus'}, {'*': 'multiply', '/': 'divide'}]


def parse_formula(formula):
    """Parse a Baserow formula into nested tuples: ('num', text), ('str', text), ('call', name, args)."""
    tokens, i = [], 0
    while i < len(formula):
        m = TOKENS.match(formula, i)
        if not m:
            raise Unsupported(f'unexpected character "{formula[i]}"')
        i = m.end()
        if m.lastgroup != 'space':
            tokens.append((m.lastgroup, m.group()))
    tokens.append(('end', ''))
    pos = 0

    def take(expected=None):
        nonlocal pos
        token = tokens[pos]
        if expected and token[1] != expected:
            raise Unsupported(f'syntax not understood near "{token[1]}"')
        pos += 1
        return token

    def binary(level):
        if level == len(OPERATORS):
            return primary()
        node = binary(level + 1)
        while tokens[pos][0] == 'op' and tokens[pos][1] in OPERATORS[level]:
            op = take()[1]
            node = ('call', OPERATORS[level][op], [node, binary(level + 1)])
        return node

    def primary():
        kind, text = take()
        if kind == 'num':
            return 'num', text
        if kind == 'str':
            return 'str', text[1:-1].replace('\\' + text[0], text[0])
        if text == '-':
            return 'call', 'minus', [('num', '0'), primary()]
        if text == '(':
            node = binary(0)
            take(')')
            return node
        if kind == 'name':
            if text.lower() in ('true', 'false') and tokens[pos][1] != '(':
                return 'call', text.lower(), []
            take('(')
            args = []
            while tokens[pos][1] != ')':
                args.append(binary(0))
                if tokens[pos][1] != ')':
                    take(',')
            take(')')
            return 'call', text.lower(), args
        raise Unsupported(f'syntax not understood near "{text}"')

    tree = binary(0)
    if tokens[pos][0] != 'end':
        raise Unsupported(f'syntax not understood near "{tokens[pos][1]}"')
    return tree


# Types of the expressions handled by the translator
FIELD_KINDS = {'number': 'number', 'rating': 'number', 'autonumber': 'number', 'duration': 'number',
               'count': 'number', 'boolean': 'bool', 'date': 'date', 'created_on': 'date', 'last_modified': 'date',
               'multiple_select': 'multi', 'multiple_collaborators': 'text', 'link_row': 'link', 'file': 'file'}
FORMULA_KINDS = {'number': 'number', 'duration': 'number', 'date_interval': 'number', 'boolean': 'bool',
                 'date': 'date', 'array': 'array', 'multiple_select': 'multi'}

COMPARISONS = {'equal': '=', 'not_equal': '<>', 'greater_than': '>', 'less_than': '<',
               'greater_than_or_equal': '>=', 'less_than_or_equal': '<='}
NUMBER_FUNCTIONS = {'abs': 'abs', 'ceil': 'ceiling', 'floor': 'floor', 'trunc': 'rounddown', 'int': 'rounddown',
                    'exp': 'exp', 'ln': 'ln', 'sqrt': 'sqrt', 'sign': 'sign', 'mod': 'mod', 'power': 'power',
                    'round': 'round', 'greatest': 'max', 'least': 'min'}
AGGREGATES = {'sum': 'sum', 'avg': 'average', 'min': 'min', 'max': 'max'}  # also the rollup functions
# Functions that only convert between Baserow types and have no effect in SeaTable
TRANSPARENT = ('tovarchar', 'error_to_null', 'tourl', 'toseconds', 'toduration', 'link', 'button')

# PostgreSQL date patterns (Baserow) -> SeaTable patterns
DATE_PATTERNS = [('FMMonth', 'MMMM'), ('Month', 'MMMM'), ('FMMon', 'MMM'), ('Mon', 'MMM'), ('FMDay', 'dddd'),
                 ('Day', 'dddd'), ('Dy', 'ddd'), ('YYYY', 'YYYY'), ('YY', 'YY'), ('FMMM', 'M'), ('MM', 'MM'),
                 ('FMDD', 'D'), ('DD', 'DD'), ('HH24', 'HH'), ('HH12', 'hh'), ('HH', 'hh'), ('MI', 'mm'),
                 ('SS', 'ss'), ('AM', 'A'), ('PM', 'A')]


def date_pattern(pattern):
    out, i = '', 0
    while i < len(pattern):
        match = next(((a, b) for a, b in DATE_PATTERNS if pattern.startswith(a, i)), None)
        if match:
            out += match[1]
            i += len(match[0])
        elif pattern[i].isalpha():
            raise Unsupported(f'date format "{pattern}"')
        else:
            out += pattern[i]
            i += 1
    return out


def quote(text):
    """SeaTable has no escape character in strings: use the quote that does not occur in the text."""
    if '"' not in text:
        return f'"{text}"'
    if "'" not in text:
        return f"'{text}'"
    raise Unsupported('text containing both kinds of quotes')


def strip_parentheses(code):
    """Remove the parentheses around a whole expression."""
    if not (code.startswith('(') and code.endswith(')')):
        return code
    depth, quoted = 0, None
    for i, ch in enumerate(code):
        if quoted:
            quoted = None if ch == quoted else quoted
        elif ch in '"\'':
            quoted = ch
        elif ch in '()':
            depth += 1 if ch == '(' else -1
            if depth == 0:
                return code[1:-1] if i == len(code) - 1 else code
    return code


class Translator:
    """Translate the formulas of one table. Every expression is emitted with its type, so that the
    conversions Baserow and SeaTable do not make in the same way can be written explicitly."""

    def __init__(self, tables, table):
        self.tables = {t['id']: t for t in tables}
        self.table = table
        self.deps = set()    # (table id, field id) of the fields used by the formula
        self.notes = []      # differences worth mentioning in the report

    def translate(self, formula):
        code, _ = self.emit(parse_formula(formula))
        return strip_parentheses(code)

    # --- fields ---
    def field(self, table, name):
        f = next((f for f in table['fields'] if f['name'] == name), None)
        if not f:
            raise Unsupported(f'unknown field "{name}"')
        if f['type'] in SKIPPED_TYPES:
            raise Unsupported(f'uses the field "{name}", which is not imported')
        self.deps.add((table['id'], f['id']))
        return f

    def kind(self, f):
        if f['type'] in ('formula', 'lookup', 'rollup'):
            return FORMULA_KINDS.get(f.get('formula_type'), 'text')
        return FIELD_KINDS.get(f['type'], 'text')

    def link(self, name):
        """Link field and linked table."""
        f = self.field(self.table, name)
        if f['type'] != 'link_row':
            raise Unsupported(f'"{name}" is not a link field')
        target = self.tables.get(f['link_row_table_id'])
        if not target:
            raise Unsupported(f'link "{name}" points to a table that is not imported')
        return f, target

    def scaled(self, code, f):
        """Baserow calculates with 50 for 50 %, the SeaTable column contains 0.5."""
        return f'({code} * 100)' if percent_scale(f, self.tables) else code

    def linked_values(self, node):
        """(link name, target table, target field, condition) of an expression that returns one value
        per linked row: lookup(), lookup field, link field, optionally inside filter() or totext()."""
        if node[0] != 'call':
            return None
        name, args = node[1], node[2]
        if name in ('totext', 'tovarchar') and args:
            return self.linked_values(args[0])
        if name == 'filter' and len(args) == 2:
            inner = self.linked_values(args[0])
            if not inner or inner[3]:
                raise Unsupported('filter() on this expression')
            return inner[:3] + (self.condition(args[1], inner[0], inner[1]),)
        if name == 'lookup' and len(args) == 2 and args[0][0] == args[1][0] == 'str':
            f, target = self.link(args[0][1])
            return f['title'], target, self.field(target, args[1][1]), None
        if name == 'field':
            f = self.field(self.table, args[0][1])
            if f['type'] == 'link_row':
                _, target = self.link(f['name'])
                return f['title'], target, target['fields'][0], None
            if f['type'] == 'lookup':
                link = next((x for x in self.table['fields'] if x['id'] == f.get('through_field_id')), None)
                if link:
                    _, target = self.link(link['name'])
                    t = next((x for x in target['fields'] if x['id'] == f.get('target_field_id')), None)
                    if t:
                        self.deps.add((target['id'], t['id']))
                        return link['title'], target, t, None
        return None

    def condition(self, node, link_title, target):
        """Condition of filter(), rewritten as a condition on the columns of the linked table."""
        def local(n):
            if n[0] == 'call' and n[1] == 'lookup' and n[2][0][0] == 'str':
                if self.link(n[2][0][1])[0]['title'] != link_title:
                    raise Unsupported('filter() combining several links')
                return 'call', 'field', [n[2][1]]
            if n[0] == 'call' and n[1] == 'field':
                raise Unsupported('filter() using a field of the current table')
            return (n[0], n[1], [local(a) for a in n[2]]) if n[0] == 'call' else n

        inner = Translator(self.tables.values(), target)
        code, kind = inner.emit(local(node))
        self.deps |= inner.deps
        code = inner.as_bool(code, kind).replace('"', "'")
        return code

    def aggregate(self, name, node, separator=None):
        values = self.linked_values(node)
        if not values:
            raise Unsupported(f'{name}() on this expression')
        link, target, f, condition = values
        extra = f', "{condition}"' if condition else ''
        if name == 'count':
            return f'countlinks("{link}"{extra})', 'number'
        if f['type'] == 'link_row':
            raise Unsupported(f'{name}() on a link field')
        kind = self.kind(f)
        if name == 'join':
            if f is target['fields'][0] and not condition and separator == ', ':
                return "concatenate({%s}, '')" % link, 'text'  # the link column itself shows these values
            if separator != ' ':
                self.notes.append('join(): SeaTable separates the values with a space')
            return f'rollup("{link}", "{f["title"]}", "concatenate"{extra})', 'text'
        code = self.scaled(f'rollup("{link}", "{f["title"]}", "{AGGREGATES[name]}"{extra})', f)
        return code, 'date' if kind == 'date' else 'number'

    # --- conversions ---
    def as_text(self, code, kind):
        if kind in ('array', 'file'):  # SeaTable would silently keep the first value only
            raise Unsupported('conversion of several values into text')
        if kind == 'bool':
            return f"if({code}, 'true', 'false')"
        if kind == 'number':
            self.notes.append('numbers converted to text may lose their trailing zeros')
            column = re.fullmatch(r'\(?\{([^{}]+)\}(?: \* 100\))?', code)
            field = column and next((f for f in self.table['fields'] if f['title'] == column[1]), None)
            if field and (field['type'] == 'number' or field.get('formula_type') == 'number') \
                    and '"' not in field['title']:
                data = number_data(field)
                if (data['format'], data['decimal'], data['thousands']) != ('number', 'dot', 'no'):
                    # SeaTable would insert the formatted number ("€ 12,50"), Baserow the bare one
                    number = code if code.startswith('(') else f'({code} + 0)'
                    return f"""if(isempty("{field['title']}"), '', concatenate({number}, ''))"""
        return code if kind == 'text' else f"concatenate({code}, '')"

    def as_number(self, code, kind):
        if kind == 'bool':
            return f'if({code}, 1, 0)'
        if kind not in ('number', 'text'):
            raise Unsupported('calculation on a value that is not a number')
        return code

    def as_bool(self, code, kind):
        if kind != 'bool':
            raise Unsupported('condition that is not a logical value')
        return code

    def texts(self, args):
        return [self.as_text(*self.emit(a)) for a in args]

    def numbers(self, args):
        return [self.as_number(*self.emit(a)) for a in args]

    def is_blank(self, node):
        if node[0] == 'call' and node[1] == 'field':
            f = self.field(self.table, node[2][0][1])
            if '"' not in f['title']:
                return f'isempty("{f["title"]}")'
        code, kind = self.emit(node)
        return f"({self.as_text(code, kind)} = '')"

    def empty_dates(self, *nodes):
        """Tests for the empty date fields of an expression: SeaTable date functions return #VALUE!
        for an empty date, whereas Baserow returns an empty value."""
        tests = []
        for node in nodes:
            if node[:2] == ('call', 'field'):
                f = self.field(self.table, node[2][0][1])
                if self.kind(f) == 'date' and '"' not in f['title']:
                    tests.append(f'isempty("{f["title"]}")')
            elif node[0] == 'call' and node[1] != 'lookup':
                tests += self.empty_dates(*node[2])
        return list(dict.fromkeys(tests))

    def guard(self, code, *nodes):
        tests = self.empty_dates(*nodes)
        if not tests:
            return code
        present = [f'not({t})' for t in tests]
        return f'if({present[0] if len(present) == 1 else "and(" + ", ".join(present) + ")"}, {strip_parentheses(code)})'

    # --- expressions ---
    def emit(self, node):
        if node[0] == 'num':
            return node[1], 'number'
        if node[0] == 'str':
            return quote(node[1]), 'text'
        name, args = node[1], node[2]
        handler = getattr(self, 'fn_' + name, None)
        if handler:
            return handler(*args)
        if name in COMPARISONS:
            return self.compare(COMPARISONS[name], *args)
        if name in NUMBER_FUNCTIONS:
            return f'{NUMBER_FUNCTIONS[name]}({", ".join(self.numbers(args))})', 'number'
        if name in AGGREGATES or name in ('count', 'join'):
            if name == 'count' and args[0][:2] == ('call', 'field'):
                f = self.field(self.table, args[0][2][0][1])
                if f['type'] in ('multiple_select', 'file'):
                    return f'countItems("{f["title"]}")', 'number'
            return self.aggregate(name, args[0], args[1][1] if name == 'join' and args[1][0] == 'str' else None)
        if name in TRANSPARENT:
            return self.emit(args[0])
        raise Unsupported(f'function {name}() has no SeaTable equivalent')

    def fn_field(self, name):
        f = self.field(self.table, name[1])
        return self.scaled('{%s}' % f['title'], f), self.kind(f)

    def fn_lookup(self, link, target):
        f, table = self.link(link[1])
        t = self.field(table, target[1])
        if percent_scale(t, self.tables):
            raise Unsupported('lookup() of a percentage')
        return '{%s.%s}' % (f['title'], t['title']), 'array'

    def fn_true(self):
        return 'true()', 'bool'

    def fn_false(self):
        return 'false()', 'bool'

    def fn_and(self, *args):
        return f'and({", ".join(self.as_bool(*self.emit(a)) for a in args)})', 'bool'

    def fn_or(self, *args):
        return f'or({", ".join(self.as_bool(*self.emit(a)) for a in args)})', 'bool'

    def fn_not(self, arg):
        return f'not({self.as_bool(*self.emit(arg))})', 'bool'

    def fn_if(self, condition, a, b):
        test = self.as_bool(*self.emit(condition))
        (x, xk), (y, yk) = self.emit(a), self.emit(b)
        if xk == 'array' or yk == 'array':  # SeaTable returns option IDs instead of names
            raise Unsupported('if() returning the values of a lookup')
        if xk != yk:
            x, y, xk = self.as_text(x, xk), self.as_text(y, yk), 'text'
        return f'if({test}, {x}, {y})', xk

    def compare(self, op, a, b):
        (x, xk), (y, yk) = self.emit(a), self.emit(b)
        if 'number' in (xk, yk) and {xk, yk} <= {'number', 'bool'}:
            x, y = self.as_number(x, xk), self.as_number(y, yk)
        elif xk != yk or xk not in ('text', 'number', 'date', 'bool'):
            x, y = self.as_text(x, xk), self.as_text(y, yk)
        tests = self.empty_dates(a, b) if xk == yk == 'date' else []
        if tests:
            return f'and({", ".join(f"not({t})" for t in tests)}, {x} {op} {y})', 'bool'
        return f'({x} {op} {y})', 'bool'

    # arithmetic
    def interval(self, node):
        """(count, unit) for dateAdd(): date_interval('1 day') or a duration in seconds."""
        if node[:2] == ('call', 'date_interval') and node[2][0][0] == 'str':
            m = re.fullmatch(r'\s*(-?\d+)\s*(year|month|week|day|hour|minute|second)s?\s*', node[2][0][1])
            if m:
                return m.group(1), m.group(2) + 's'
        code, kind = self.emit(node)
        if kind != 'number':
            raise Unsupported('calculation on dates')
        return code, 'seconds'

    def fn_date_interval(self, _):
        raise Unsupported('date_interval() outside of a date calculation')

    def fn_add(self, a, b):
        if b[:2] != ('call', 'date_interval') and a[:2] != ('call', 'date_interval'):
            (x, xk), (y, yk) = self.emit(a), self.emit(b)
            if 'date' not in (xk, yk):
                if 'number' not in (xk, yk) and 'bool' not in (xk, yk):
                    return f'concatenate({self.as_text(x, xk)}, {self.as_text(y, yk)})', 'text'
                return f'({self.as_number(x, xk)} + {self.as_number(y, yk)})', 'number'
        else:
            yk = self.emit(b)[1] if a[:2] == ('call', 'date_interval') else None
        date, delta = (b, a) if yk == 'date' else (a, b)
        count, unit = self.interval(delta)
        return self.guard(f'dateAdd({self.emit(date)[0]}, {count}, "{unit}")', date), 'date'

    def fn_minus(self, a, b):
        x, xk = self.emit(a)
        if xk == 'date':
            if b[:2] != ('call', 'date_interval') and self.emit(b)[1] == 'date':
                return self.guard(f'dateDif({self.emit(b)[0]}, {x}, "S")', a, b), 'number'
            count, unit = self.interval(b)
            count = f'-{count}' if count.isdigit() else f'-1 * {count}'
            return self.guard(f'dateAdd({x}, {count}, "{unit}")', a), 'date'
        y = self.as_number(*self.emit(b))
        if a == ('num', '0'):
            return f'(-1 * {y})', 'number'
        return f'({self.as_number(x, xk)} - {y})', 'number'

    def fn_multiply(self, a, b):
        return '(%s * %s)' % tuple(self.numbers([a, b])), 'number'

    def fn_divide(self, a, b):
        return '(%s / %s)' % tuple(self.numbers([a, b])), 'number'

    def fn_log(self, base, number):
        return 'log(%s, %s)' % tuple(self.numbers([number, base])), 'number'

    def fn_even(self, arg):
        return f'(mod({self.numbers([arg])[0]}, 2) = 0)', 'bool'

    def fn_odd(self, arg):
        return f'(mod({self.numbers([arg])[0]}, 2) <> 0)', 'bool'

    def fn_is_nan(self, arg):
        return f'iserror({self.emit(arg)[0]})', 'bool'

    def fn_when_nan(self, arg, default):
        x, y = self.numbers([arg, default])
        return f'if(iserror({x}), {y}, {x})', 'number'

    def fn_row_id(self):
        if not ID_COLUMN:
            raise Unsupported('row_id() without ID_COLUMN')
        self.notes.append(f'row_id() replaced with the column "{ID_COLUMN}", which is empty for new rows')
        return 'value({%s})' % ID_COLUMN, 'number'

    # text
    def fn_totext(self, arg):
        values = self.linked_values(arg)
        if values and arg[:2] != ('call', 'field'):
            raise Unsupported('totext() on linked rows')
        return self.as_text(*self.emit(arg)), 'text'

    def fn_concat(self, *args):
        return f'concatenate({", ".join(self.texts(args))})', 'text'

    def fn_t(self, arg):
        code, kind = self.emit(arg)
        return (code if kind == 'text' else "''"), 'text'

    def fn_tonumber(self, arg):
        return f'value({self.texts([arg])[0]})', 'number'

    def fn_upper(self, arg):
        return f'upper({self.texts([arg])[0]})', 'text'

    def fn_lower(self, arg):
        return f'lower({self.texts([arg])[0]})', 'text'

    def fn_trim(self, arg):
        return f'trim({self.texts([arg])[0]})', 'text'

    def fn_length(self, arg):
        return f'len({self.texts([arg])[0]})', 'number'

    def fn_left(self, text, count):
        return f'left({self.texts([text])[0]}, {self.numbers([count])[0]})', 'text'

    def fn_right(self, text, count):
        return f'right({self.texts([text])[0]}, {self.numbers([count])[0]})', 'text'

    def fn_replace(self, *args):
        return f'substitute({", ".join(self.texts(args))})', 'text'

    def fn_search(self, text, needle):
        code = 'find(%s, %s, 1)' % tuple(self.texts([needle, text]))
        return f'if(iserror({code}), 0, {code})', 'number'  # find() returns #VALUE! if nothing is found

    def fn_contains(self, text, needle):
        return 'not(iserror(find(%s, %s, 1)))' % tuple(self.texts([needle, text])), 'bool'

    def fn_has_option(self, options, name):
        x, y = self.texts([options, name])
        return f"not(iserror(find(concatenate(', ', {y}, ','), concatenate(', ', {x}, ','), 1)))", 'bool'

    def fn_isblank(self, arg):
        return self.is_blank(arg), 'bool'

    fn_is_null = fn_isblank

    def fn_when_empty(self, arg, default):
        (x, xk), (y, _) = self.emit(arg), self.emit(default)
        return f'if({self.is_blank(arg)}, {y}, {x})', xk

    # dates
    def date(self, node):
        code, kind = self.emit(node)
        if kind != 'date':
            raise Unsupported('date function on a value that is not a date')
        return code

    def fn_now(self):
        return 'now()', 'date'

    def fn_today(self):
        return 'today()', 'date'

    def fn_year(self, arg):
        return self.guard(f'year({self.date(arg)})', arg), 'number'

    def fn_month(self, arg):
        return self.guard(f'month({self.date(arg)})', arg), 'number'

    def fn_day(self, arg):
        return self.guard(f'day({self.date(arg)})', arg), 'number'

    def fn_second(self, arg):
        return self.guard(f'second({self.date(arg)})', arg), 'number'

    def fn_datetime_format(self, date, pattern):
        if pattern[0] != 'str':
            raise Unsupported('datetime_format() with a calculated format')
        code = f'datetimeFormat({self.date(date)}, {quote(date_pattern(pattern[1]))})'
        return self.guard(code, date), 'text'

    def fn_datetime_format_tz(self, date, pattern, _):
        self.notes.append('time zone argument ignored')
        return self.fn_datetime_format(date, pattern)

    def fn_todate(self, text, pattern):
        p = pattern[1] if pattern[0] == 'str' else ''
        if any(p.count(part) != 1 for part in ('YYYY', 'MM', 'DD')) or re.search('[A-Za-z]', re.sub('YYYY|MM|DD', '', p)):
            raise Unsupported('todate() with this format')
        code = self.texts([text])[0]
        parts = [f'value(mid({code}, {p.index(x) + 1}, {len(x)}))' for x in ('YYYY', 'MM', 'DD')]
        return f'date({", ".join(parts)})', 'date'

    def fn_date_diff(self, unit, start, end):
        u = unit[1].lower() if unit[0] == 'str' else ''
        a, b = self.date(start), self.date(end)
        if u in ('yy', 'yyyy', 'year'):
            return self.guard(f'(year({b}) - year({a}))', start, end), 'number'
        if u in ('mm', 'm', 'month'):
            return self.guard(f'((year({b}) - year({a})) * 12 + month({b}) - month({a}))', start, end), 'number'
        seconds = {'wk': 604800, 'ww': 604800, 'week': 604800, 'dd': 86400, 'd': 86400, 'day': 86400,
                   'hh': 3600, 'hour': 3600, 'mi': 60, 'n': 60, 'minute': 60, 's': 1, 'ss': 1, 'second': 1}.get(u)
        if not seconds:
            raise Unsupported('date_diff() with this unit')
        code = f'dateDif({a}, {b}, "S")'
        return self.guard(code if seconds == 1 else f'rounddown({code} / {seconds})', start, end), 'number'


def percent_scale(field, tables):
    """True if the values of the SeaTable column are 100 times smaller than those of the Baserow field:
    percentage fields, and the lookups and rollups that read them."""
    if not PERCENT_AS_FRACTION:
        return False
    if field['type'] == 'number':
        return is_percent(field)
    if field['type'] == 'lookup' or (field['type'] == 'rollup' and field.get('rollup_function') in AGGREGATES):
        for t in tables.values():
            for f in t['fields']:
                if f['id'] == field.get('target_field_id'):
                    return percent_scale(f, tables)
    return False


# ------------------------------- import ------------------------------------

class Importer:
    def __init__(self, tables, base):
        self.tables = tables
        self.by_id = {t['id']: t for t in tables}
        self.fields = {f['id']: (t, f) for t in tables for f in t['fields']}
        self.base = base
        self.created = set()                        # (table id, field id) that exist in SeaTable
        self.row_map = {t['id']: {} for t in tables}  # Baserow row ID -> SeaTable _id
        self.types = {}                             # field id -> chosen SeaTable column type

    # --- columns ----------------------------------------------------------

    def add_column(self, table, name, ctype, data=None):
        if SIMULATION:
            plan(f'add column {table["name"]}.{name} ({ctype})')
            return None
        try:
            return st(self.base.insert_column, table['name'], name, ColumnTypes(ctype), column_data=data)
        except Exception as e:
            raise RuntimeError(f'{table["name"]}.{name} ({ctype}): {e}') from e

    def add_options(self, table, field):
        """Create the options in SeaTable; values without an option in Baserow are added too."""
        options = {}
        for o in field.get('select_options') or []:
            options.setdefault(str(o['value']), color_code(o.get('color')))
        for row in table['rows']:
            value = plain(row.get(field['key']))
            for v in value if isinstance(value, list) else [value]:
                if v:
                    options.setdefault(str(v), color_code('gray'))
        if SIMULATION:
            plan(f'    {len(options)} options: {", ".join(options)}')
        elif options:
            st(self.base.add_column_options, table['name'], field['title'],
               [{'name': n, 'color': c, 'textColor': '#212529'} for n, c in options.items()])

    def create_tables(self):
        log('== Creating tables')
        existing = {t['name'] for t in st(self.base.list_tables)}
        clash = [t['name'] for t in self.tables if t['name'] in existing]
        if clash:
            msg = f'Tables already exist in SeaTable: {clash}. Use TABLE_PREFIX or delete them.'
            if not SIMULATION:
                raise SystemExit(msg)
            warn(msg)

        for t in self.tables:
            log(f'  {t["name"]}')
            for f in t['fields']:
                if f['title'] != f['name']:
                    warn(f'{t["name"]}."{f["name"]}" renamed to "{f["title"]}"')
            first = t['fields'][0]
            ctype, data = ('text', None) if first['type'] in COMPUTED_TYPES else column_spec(first)
            if ctype not in FIRST_COLUMN_TYPES:
                if ctype not in ('email', 'url', 'long-text'):
                    warn(f'{t["name"]}.{first["title"]} ({first["type"]}): type not allowed in the first '
                         'column of a SeaTable table, imported as text')
                ctype, data = 'text', None
            if SIMULATION:
                plan(f'create table {t["name"]} (first column {first["title"]}, {ctype})')
            else:
                column = {'column_name': first['title'], 'column_type': ctype}
                if data:
                    column['column_data'] = data
                st(self.base.add_table, t['name'], lang='en', columns=[column])
            self.register(t, first, ctype)

            if ID_COLUMN:
                self.add_column(t, ID_COLUMN, 'text')
            for f in t['fields'][1:]:
                name = f'{t["name"]}.{f["title"]}'
                if f['type'] in COMPUTED_TYPES + ('link_row',):
                    continue
                if f['type'] in SKIPPED_TYPES:
                    warn(f'{name} ({f["type"]}) not imported')
                    continue
                ctype, data = column_spec(f)
                self.add_column(t, f['title'], ctype, data)
                self.register(t, f, ctype)
                if f['type'] in ('created_by', 'last_modified_by', 'multiple_collaborators'):
                    warn(f'{name} ({f["type"]}) imported as text (names)')
                elif f['type'] in ('created_on', 'last_modified', 'autonumber', 'uuid', 'ai'):
                    warn(f'{name} ({f["type"]}) imported as static values')

    def register(self, table, field, ctype):
        self.types[field['id']] = ctype
        self.created.add((table['id'], field['id']))
        if ctype in ('single-select', 'multiple-select'):
            self.add_options(table, field)

    # --- rows -------------------------------------------------------------

    def convert(self, field, value):
        ctype = self.types[field['id']]
        if value in (None, '', []):
            return None
        if ctype in ('number', 'rate', 'duration'):
            n = to_number(value)
            if n is not None and ctype == 'number' and is_percent(field) and PERCENT_AS_FRACTION:
                n = round(n / 100, 12)
            return None if ctype == 'rate' and not n else n
        if ctype == 'checkbox':
            return bool(value)
        if ctype == 'date':
            return value
        if ctype == 'multiple-select':
            return [str(v) for v in plain(value)]
        if ctype == 'file':
            return self.upload_files(value)
        return to_text(value)

    def upload_files(self, files):
        if not IMPORT_FILES:
            return None
        if SIMULATION:
            self.simulated_files += len(files)
            return None
        uploaded = []
        for f in files:
            name = f.get('visible_name') or f['name']
            try:
                uploaded.append(st(self.base.upload_bytes_file, name.replace('/', '_'), download(f['url'])))
            except Exception as e:
                warn(f'File "{name}" not transferred: {e}')
        return uploaded or None

    def insert_rows(self):
        log('== Inserting rows')
        for t in self.tables:
            fields = [f for f in t['fields'] if f['id'] in self.types]
            self.simulated_files = 0
            rows = []
            for r in t['rows']:
                row = {f['title']: self.convert(f, r.get(f['key'])) for f in fields}
                if ID_COLUMN:
                    row[ID_COLUMN] = str(r['id'])
                rows.append({k: v for k, v in row.items() if v is not None})
            ids = [r['id'] for r in t['rows']]
            if SIMULATION:
                self.row_map[t['id']] = {i: f'sim-{i}' for i in ids}
                files = f', {self.simulated_files} file(s) to transfer' if self.simulated_files else ''
                plan(f'insert {len(rows)} rows into {t["name"]}{files}')
                continue
            for part, part_ids in zip(chunks(rows), chunks(ids)):
                res = st(self.base.batch_append_rows, t['name'], part) or {}
                new_ids = [r['_id'] for r in res.get('row_ids', [])]
                if len(new_ids) != len(part):
                    raise RuntimeError(f'{t["name"]}: SeaTable did not return the IDs of the created rows')
                self.row_map[t['id']].update(zip(part_ids, new_ids))
            log(f'  {t["name"]}: {len(rows)} rows')

    # --- links ------------------------------------------------------------

    def create_links(self):
        log('== Links')
        done = set()
        for t, f in list(self.fields.values()):
            if f['type'] != 'link_row' or f['id'] in done:
                continue
            target = self.by_id.get(f['link_row_table_id'])
            if not target:
                warn(f'Link {t["name"]}.{f["title"]} points to a table that is not imported: skipped')
                continue
            _, other = self.fields.get(f.get('link_row_related_field_id')) or (None, None)
            done |= {f['id'], other['id'] if other else None}

            src_map, tgt_map = self.row_map[t['id']], self.row_map[target['id']]
            links, missing = {}, 0
            for row in t['rows']:
                linked = [v['id'] for v in row.get(f['key']) or []]
                found = [tgt_map[i] for i in linked if i in tgt_map]
                missing += len(linked) - len(found)
                if found:
                    links[src_map[row['id']]] = found
            if missing:
                warn(f'{t["name"]}.{f["title"]}: {missing} link(s) to rows that could not be found')

            self.created.add((t['id'], f['id']))
            if other:
                self.created.add((target['id'], other['id']))
                opposite = other['title']
            else:
                opposite = safe_name(f'{t["name"]} - {f["title"]}', {x['title'].lower() for x in target['fields']})
                warn(f'{t["name"]}.{f["title"]}: one-way link in Baserow, but links always have two sides in '
                     f'SeaTable: column "{opposite}" added to {target["name"]}')
            if SIMULATION:
                plan(f'link column {t["name"]}.{f["title"]} <-> {target["name"]}.{opposite}: {len(links)} linked rows')
                continue

            before = {c['key'] for c in st(self.base.list_columns, target['name'])}
            column = st(self.base.insert_column, t['name'], f['title'], ColumnTypes.LINK,
                        column_data={'table': t['name'], 'other_table': target['name']})
            # SeaTable creates the column of the other side automatically: rename it
            new = [c for c in st(self.base.list_columns, target['name'])
                   if c['type'] == 'link' and c['key'] not in before | {column['key']}]
            if new and new[0]['name'] != opposite:
                st(self.base.rename_column, target['name'], new[0]['key'], opposite)
            for part in chunks(list(links)):
                st(self.base.batch_update_links, column['data']['link_id'], t['name'], target['name'], part,
                   {r: links[r] for r in part})
            log(f'  {t["name"]}.{f["title"]} <-> {target["name"]}.{opposite}: {len(links)} linked rows')

    # --- computed columns -------------------------------------------------

    def computed_spec(self, table, field):
        """(formula, link-formula column_data or None, dependencies, notes); raises Unsupported."""
        if field.get('formula_type') == 'invalid' or field.get('error'):
            raise Unsupported(f'invalid in Baserow ({field.get("error")})')
        translator = Translator(self.tables, table)
        if field['type'] == 'formula':
            code = translator.translate(field['formula'])
            return code, None, translator.deps, list(dict.fromkeys(translator.notes))

        _, link = self.fields.get(field.get('through_field_id')) or (None, None)
        if not link:
            raise Unsupported('link field not found')
        _, target_table = translator.link(link['name'])
        data = {'link_column': link['title']}
        if field['type'] == 'count':
            return f'countlinks("{link["title"]}")', {**data, 'formula': 'count_links'}, translator.deps, []

        _, target = self.fields.get(field.get('target_field_id')) or (None, None)
        if not target or target['type'] in SKIPPED_TYPES:
            raise Unsupported('target field not imported')
        translator.deps.add((target_table['id'], target['id']))
        if field['type'] == 'lookup':
            data.update({'formula': 'lookup', 'level1_linked_column': target['title']})
            if target['type'] == 'link_row':  # show the first column of the table linked in turn
                far = self.by_id.get(target['link_row_table_id'])
                if not far:
                    raise Unsupported('lookup of a link to a table that is not imported')
                data['level2_linked_column'] = far['fields'][0]['title']
            return '{%s.%s}' % (link['title'], target['title']), data, translator.deps, []

        method = AGGREGATES.get(field.get('rollup_function'))
        if not method:
            raise Unsupported(f'rollup function "{field.get("rollup_function")}" has no SeaTable equivalent')
        data.update({'formula': 'rollup', 'summary_column': target['title'], 'summary_method': method})
        return f'rollup("{link["title"]}", "{target["title"]}", "{method}")', data, translator.deps, []

    def create_computed(self):
        log('== Computed columns')
        pending = [(t, f) for t in self.tables for f in t['fields'] if f['type'] in COMPUTED_TYPES]
        progress = True
        while pending and progress:
            progress, remaining = False, []
            for t, f in pending:
                try:
                    formula, link_formula, deps, notes = self.computed_spec(t, f)
                except Unsupported as e:
                    self.add_static(t, f, str(e))
                    progress = True
                    continue
                # A formula in the first column already exists as text: wait for the others only
                if deps - self.created:
                    remaining.append((t, f))
                    continue
                self.create_computed_column(t, f, formula, link_formula, notes)
                progress = True
            pending = remaining
        for t, f in pending:
            self.add_static(t, f, 'depends on a column that is not imported')

    def create_computed_column(self, table, field, formula, link_formula, notes):
        name = f'{table["name"]}.{field["title"]}'
        is_first = field is table['fields'][0]
        link_formula = link_formula if PREFER_LINK_FORMULA and not is_first else None
        to_check = f'{name}: formula to be checked → {formula}' + ''.join(f' ({n})' for n in notes)
        if SIMULATION:
            self.created.add((table['id'], field['id']))
            if link_formula:
                plan(f'add link-formula column {name} ({link_formula["formula"]})')
            else:
                plan(f'add formula column {name} → {formula}')
            if field['type'] == 'formula':
                REPORT.append(to_check)
            return
        if link_formula:
            try:
                column = st(self.base.insert_column, table['name'], field['title'], ColumnTypes.LINK_FORMULA,
                            column_data=link_formula)
                if link_formula['formula'] == 'rollup':
                    self.set_format(table, field, column)
                self.created.add((table['id'], field['id']))
                log(f'  {name}: link-formula ({link_formula["formula"]})')
                return
            except Exception as e:
                log(f'    link-formula rejected for {name}: {e}')
        try:
            if is_first:
                self.convert_first_column(table, field, formula)
            else:
                column = st(self.base.insert_column, table['name'], field['title'], ColumnTypes.FORMULA,
                            column_data={'formula': formula})
                self.set_format(table, field, column)
        except Exception as e:
            self.add_static(table, field, f'formula rejected by SeaTable ({e}) → {formula}')
            return
        self.created.add((table['id'], field['id']))
        log(f'  {name}: formula → {formula}')
        REPORT.append(to_check)

    def convert_first_column(self, table, field, formula):
        """Turn the first column, created as text, into a formula column."""
        result = {'number': 'number', 'duration': 'number', 'date': 'date', 'boolean': 'bool'}
        self.modify_column(table, '0000', 'formula', {
            'formula': formula, 'result_type': result.get(field.get('formula_type'), 'string'),
            **self.computed_format(field)})

    def modify_column(self, table, key, ctype, data):
        """Change the type and data of a column. The seatable-api library cannot send the data along
        with the type: the API is called directly."""
        r = st(requests.put, f'{self.base.server_url}/api-gateway/api/v2/dtables/{self.base.dtable_uuid}/columns/',
               headers=self.base.headers, timeout=180,
               json={'op_type': 'modify_column_type', 'table_name': table['name'], 'column': key,
                     'new_column_type': ctype, 'column_data': data})
        if r.status_code >= 400:
            raise RuntimeError(r.text[:200])

    def computed_format(self, field):
        """Display format (currency, decimals, date format…) of a formula or rollup column."""
        if field.get('formula_type') == 'date':
            return date_data(field)
        if field.get('formula_type') != 'number':
            return {}
        data = number_data(field)
        if data['format'] == 'percent' and not percent_scale(field, self.by_id):
            # The translated formulas calculate with 50 for 50 %, as in Baserow
            data.update({'format': 'custom_currency', 'currency_symbol': '%', 'currency_symbol_position': 'after'})
        return data

    def set_format(self, table, field, column):
        """SeaTable ignores the display format when a computed column is created: set it afterwards."""
        data = self.computed_format(field)
        if not data or data == number_data({}):
            return
        try:
            self.modify_column(table, column['key'], column['type'], {**column['data'], **data})
        except Exception as e:  # the values are correct, only their display differs
            log(f'    display format not applied to {table["name"]}.{field["title"]}: {e}')

    def add_static(self, table, field, reason):
        name = f'{table["name"]}.{field["title"]}'
        warn(f'{name} ({field["type"]}) imported as static values: {reason}')
        self.created.add((table['id'], field['id']))
        if field is table['fields'][0]:
            return  # the first column already contains the values as text
        kind = field.get('formula_type') or 'number'
        if kind in ('number', 'duration'):
            data = number_data(dict(field, number_prefix='', number_suffix='') if is_percent(field) else field)
            self.add_column(table, field['title'], 'number', data)
            convert = to_number
        elif kind == 'date':
            self.add_column(table, field['title'], 'date', date_data(field))
            convert = to_text
        elif kind == 'boolean':
            self.add_column(table, field['title'], 'checkbox')
            convert = bool
        else:
            self.add_column(table, field['title'], 'text')
            convert = to_text
        values = {r['id']: convert(r.get(field['key'])) for r in table['rows']}
        updates = [{'row_id': self.row_map[table['id']][i], 'row': {field['title']: v}}
                   for i, v in values.items() if v is not None]
        if SIMULATION:
            plan(f'    fill {len(updates)} rows of {name}')
            return
        for part in chunks(updates):
            st(self.base.batch_update_rows, table['name'], part)

    def run(self):
        self.create_tables()
        self.insert_rows()
        self.create_links()
        self.create_computed()


# --------------------------------- main ------------------------------------

def main():
    if not (BASEROW_TOKEN and BASEROW_DATABASE_ID):
        raise SystemExit('Please set BASEROW_TOKEN and BASEROW_DATABASE_ID in the CONFIGURATION section.')
    if not SEATABLE_API_TOKEN:
        raise SystemExit('Please set SEATABLE_API_TOKEN in the CONFIGURATION section '
                         '(needed outside the SeaTable script editor).')
    if SIMULATION:
        log('*** SIMULATION: Baserow is read, nothing is created or changed in SeaTable ***\n')

    base = Base(SEATABLE_API_TOKEN, SEATABLE_SERVER_URL)
    base.auth()
    base.timeout = 180  # large files and batches
    tables = extract(Baserow(BASEROW_URL, BASEROW_TOKEN), BASEROW_DATABASE_ID)
    Importer(tables, base).run()

    log('\n== Report')
    log('\n'.join('- ' + r for r in REPORT) if REPORT else 'Nothing to report.')
    if SIMULATION:
        log('\nSimulation finished: set SIMULATION = False to run the migration.')


main()
