# Place-based COL search for Israeli listings: "<Hebrew place> שלוחים" and "<Hebrew place> שליחות" (with the city when
# the place is one word), up to 3 pages each.  python3 col_search3.py <places.json> <out.json>
import json, sys, time, os
from concurrent.futures import ThreadPoolExecutor
sys.argv, OUT = sys.argv, sys.argv[2]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'col_search2.py')).read().split('\njobs = []')[0].split('OUT = sys.argv[1]')[0])
import re, html, subprocess, urllib.parse
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'col_search2.py')).read()
exec(src[src.index('def page('):src.index('jobs = []')].replace('range(1, 7)', 'range(1, 4)'))
P = json.load(open(sys.argv[1]))
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
def run(x):
    pl = x['place']
    if len(pl.split()) == 1 and x.get('city') and x['city'] not in pl: pl += ' ' + x['city']
    return x['id'], {pl + ' שלוחים': search(pl + ' שלוחים'), pl + ' שליחות': search(pl + ' שליחות')}
with ThreadPoolExecutor(3) as ex:
    for n, (i, r) in enumerate(ex.map(run, [x for x in P if x['id'] not in res]), 1):
        res[i] = r
        if n % 20 == 0: json.dump(res, open(OUT, 'w'), ensure_ascii=False); print(n, flush=True)
json.dump(res, open(OUT, 'w'), ensure_ascii=False); print('done', flush=True)
