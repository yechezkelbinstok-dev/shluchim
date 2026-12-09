# Lines from sweep3 that hold the query word and a Chabad word or the city, per listing, oldest book first.
import json, sys, os, re, unicodedata
sys.path.insert(0, '/home/user/shluchim/work/founding-years/tools/olddir')
from books import BOOKS
src = open('sweep3.py').read()
ns = {}; exec(src.split('def q_for')[0].replace('from fts import fts', ''), ns)
toks = ns['toks']
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', (s or '').lower()) if unicodedata.category(c) != 'Mn')
CH = re.compile(r'chabad|lubavitch|habad|jabad|loubavitch', re.I)
work = json.load(open(sys.argv[1])); OUT = sys.argv[2]
res = {}
for x in work:
    city = x['city'] or ''
    words = [('s', d[1].strip()) for d in (x.get('dirs') or []) if d[1] and len(d[1].strip()) > 2] + [('n', t) for t in toks(x['name'], city)]
    rows = []
    for kind, wd in words:
        k = re.sub(r'[^A-Za-z0-9]+', '_', f'{wd}__{city}')[:120]
        fn = f'{OUT}/{k}.json'
        if not os.path.exists(fn): continue
        r = json.load(open(fn))
        for h in r['hits']:
            y, bn = BOOKS[h['id']]
            for l in h['lines']:
                t = l.replace('\n', ' | ')
                ft = fold(t)
                if fold(wd) not in ft: continue
                if kind == 'n' and not (CH.search(t) and fold(city.split(',')[0])[:5] in ft): continue
                if not (CH.search(t) or fold(city.split(',')[0])[:5] in ft): continue
                rows.append((y, bn, wd, t))
    if rows: res[x['id']] = (x, sorted(set(rows)))
for i, (x, rows) in sorted(res.items(), key=lambda kv: (kv[1][0]['cc'], kv[1][0]['city'] or '')):
    print(f"### {x['cc']} {i} {x['name']} | {x['city']} | {x['type']} | {x['cat']} listed={x['listed']} | {[d[1] for d in x['dirs']]}")
    for y, bn, wd, t in rows[:8]: print(f"   {y} {bn} [{wd}] {t[:300]}")
print(len(res), 'listings with lines', file=sys.stderr)
