# For each city swept by sweep2.py: the dated lines (book year, book, line) that hold the city and a Chabad word.
# Books that matched without a line get a second, plain query (that book, the city and a Chabad word), only when the
# book is older than the earliest line already found.   python3 -I review.py <sweep dir> <cities file> > lines.json
import json, sys, os, re
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fts import fts
from books import BOOKS
D = sys.argv[1]; cities = [l.strip() for l in open(sys.argv[2]) if l.strip()]
CH = re.compile(r'\{\{\{(chabad|lubavitch|habad|jabad|loubavitch|lubavitcher|chabad-lubavitch)\}\}\}', re.I)
def good(line, city):
    t = line.replace('\n', ' | ')
    return bool(CH.search(t)) and city.split()[0].lower()[:5] in t.lower()
def fix(args):
    book, city = args
    fn = f'{D}/fix_{book}_{re.sub(r"[^A-Za-z0-9]+", "_", city)}.json'
    if os.path.exists(fn): return args, json.load(open(fn))
    q = f'identifier:{book} AND "{city}" AND (Chabad OR Lubavitch OR Habad OR Jabad OR Loubavitch)'
    try: h = fts(q, 3)
    except Exception: return args, None
    r = (h[0].get('highlight') or {}).get('text', []) if h else []
    json.dump(r, open(fn, 'w'), ensure_ascii=False); return args, r
out = {}; todo = []
for c in cities:
    fn = f'{D}/{re.sub(r"[^A-Za-z0-9]+", "_", c)}.json'
    if not os.path.exists(fn): continue
    hits = json.load(open(fn))
    rows = []
    for h in hits:
        y, name = BOOKS[h['id']]
        ls = [l.replace('\n', ' | ') for l in h['lines'] if good(l, c)]
        rows.append({'year': y, 'book': name, 'id': h['id'], 'lines': ls, 'empty': not h['lines']})
    out[c] = rows
    seen = [r['year'] for r in rows if r['lines']]
    first = min(seen) if seen else 9999
    todo += [(r['id'], c) for r in rows if r['empty'] and r['year'] < first]
with ThreadPoolExecutor(5) as ex:
    for (book, c), r in ex.map(fix, todo):
        for row in out[c]:
            if row['id'] == book and r:
                row['lines'] = [l.replace('\n', ' | ') for l in r if good(l, c)]; row['fixed'] = True
json.dump(out, sys.stdout, ensure_ascii=False, indent=0)
