# python3 -I search2.py HOST THREADS: phrase searches for each listing's rabbi and (long) own name on one WordPress site;
# cached in hits2/HOST/<id>.json; re-runnable.
import json, os, sys, time, html, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
host, threads = sys.argv[1], int(sys.argv[2])
todo = json.load(open('todo.json'))
os.makedirs(f'hits2/{host}', exist_ok=True)
def q(term):
    url = f'https://{host}/wp-json/wp/v2/posts?' + urllib.parse.urlencode({'search': term, 'per_page': 100, '_fields': 'date,link,title,excerpt', 'orderby': 'date', 'order': 'asc'})
    err = ''
    for t in range(3):
        try:
            t0 = time.time()
            d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'shetachim-map-build/1.0'}), timeout=90))
            return [{'d': p['date'][:10], 't': html.unescape(p['title']['rendered']), 'l': p['link'], 'x': html.unescape(p.get('excerpt', {}).get('rendered', ''))[:400]} for p in d]
        except Exception as e:
            err = str(e); time.sleep(5 * (t + 1))
    return {'err': err}
def one(o):
    f = f"hits2/{host}/{o['id']}.json"
    if os.path.exists(f): return
    terms = ([f'"{o["rabbi"]}"'] if o['rabbi'] else []) + ([f'"{o["name"]}"'] if o['name'] and len(o['name']) > 12 else [])
    json.dump({t: q(t) for t in terms}, open(f, 'w'), ensure_ascii=False)
with ThreadPoolExecutor(threads) as ex: list(ex.map(one, todo))
print('done', host, len(os.listdir(f'hits2/{host}')))
