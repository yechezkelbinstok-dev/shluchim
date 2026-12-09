# One full-text query per city over the old directories in books.py, with "near" phrases (city within 40 words of a
# Chabad word). Saves the raw hits per city.   python3 -I sweep2.py <out dir> <cities file, one per line>
import json, sys, os, re
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fts import fts
from books import BOOKS
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
cities = [l.strip() for l in open(sys.argv[2]) if l.strip()]
W = ['Chabad', 'Lubavitch', 'Habad', 'Jabad', 'Loubavitch', 'Lubavitcher']
IDS = 'identifier:(' + ' OR '.join(BOOKS) + ')'
def one(city):
    fn = f'{out}/{re.sub(r"[^A-Za-z0-9]+", "_", city)}.json'
    if os.path.exists(fn): return city, json.load(open(fn))
    c = city.replace('"', '')
    q = IDS + ' AND (' + ' OR '.join(f'"{c} {w}"~40' for w in W) + ')'
    try: hits = fts(q, 60)
    except Exception as e: return city, {'error': str(e)}
    r = [{'id': h['fields']['identifier'], 'lines': (h.get('highlight') or {}).get('text', [])} for h in hits]
    json.dump(r, open(fn, 'w'), ensure_ascii=False, indent=0); return city, r
n = 0
with ThreadPoolExecutor(5) as ex:
    for city, r in ex.map(one, cities):
        n += 1
        if isinstance(r, dict): print(n, city, 'ERROR', r['error'][:80], flush=True); continue
        ys = sorted(BOOKS[x['id']][0] for x in r)
        print(n, city, len(r), 'books; earliest', ys[0] if ys else None, flush=True)
