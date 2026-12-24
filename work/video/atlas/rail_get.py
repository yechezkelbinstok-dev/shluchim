# Railways with the dates they opened and closed (OpenHistoricalMap), tile by tile, two at a time; may be stopped and started again.
#   python3 -I rail_get.py OUTDIR W S E N STEP
import sys, os, json, urllib.request, urllib.parse, concurrent.futures as cf
OUT = sys.argv[1]; W, S, E, N, K = map(int, sys.argv[2:7]); os.makedirs(OUT, exist_ok=True)
def get(t):
    x, y = t; p = f'{OUT}/{x}_{y}_{K}.json'
    if os.path.exists(p): return t, -1
    q = f'[out:json][timeout:90];way["railway"~"^(rail|abandoned|razed|disused|narrow_gauge|construction|historic)$"]["service"!~"yard|spur|siding"]({y},{x},{y + K},{x + K});out tags geom;'
    for i in range(3):
        try:
            o = json.load(urllib.request.urlopen(urllib.request.Request('https://overpass-api.openhistoricalmap.org/api/interpreter', data=urllib.parse.urlencode({'data': q}).encode(), headers={'User-Agent': 'shetachim-map-build/1.0'}), timeout=100))
            R = [[w['id'], w['tags'].get('name', ''), w['tags'].get('start_date', ''), w['tags'].get('end_date', ''), w['tags'].get('railway', ''), [[round(g['lon'], 6), round(g['lat'], 6)] for g in w['geometry']]] for w in o['elements'] if w.get('geometry')]
            json.dump(R, open(p, 'w'), ensure_ascii=False); return t, len(R)
        except Exception as e: er = str(e)[:60]
    return t, er
with cf.ThreadPoolExecutor(2) as ex:
    for t, n in ex.map(get, [(x, y) for x in range(W, E, K) for y in range(S, N, K)]): print(t, n, flush=True)
print('DONE', flush=True)
