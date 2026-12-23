# National borders by date from OpenHistoricalMap (CC0): the list, then each relation's geometry, a file a relation (kept out of the repo, for size)
#   python3 -I ohm_get.py OUTDIR
import sys, json, re, os, time, urllib.request, urllib.parse
OUT = sys.argv[1]; os.makedirs(OUT + '/rel', exist_ok=True); URL = 'https://overpass-api.openhistoricalmap.org/api/interpreter'
def ask(q, n=4):
    for i in range(n):
        try:
            r = urllib.request.Request(URL, data=urllib.parse.urlencode({'data': q}).encode(), headers={'User-Agent': 'shetachim-map-build/1.0'})
            return json.load(urllib.request.urlopen(r, timeout=170))
        except Exception as e: print('retry', i, str(e)[:120], flush=True); time.sleep(8 * (i + 1))
yr = lambda s, d: int(re.match(r'\d{1,4}', str(s)).group()) if re.match(r'\d{1,4}', str(s)) else d
L = {}
for box in ('34,-12,72,20', '34,20,72,62', '20,-20,34,62', '12,-130,62,-52'):
    o = ask(f'[out:json][timeout:160];relation["boundary"="administrative"]["admin_level"="2"]({box});out tags;')
    for e in (o or {}).get('elements', []): L[e['id']] = e['tags']
    print(box, len(L), flush=True)
W = {i: t for i, t in L.items() if yr(t.get('end_date'), 2027) >= 1745 and yr(t.get('start_date'), 0) <= 1950}
json.dump(W, open(OUT + '/list.json', 'w'), ensure_ascii=False); todo = [i for i in W if not os.path.exists(f'{OUT}/rel/{i}.json')]; print('wanted', len(W), 'to fetch', len(todo), flush=True)
for k in range(0, len(todo), 6):
    o = ask(f'[out:json][timeout:160];relation(id:{",".join(map(str, todo[k:k + 6]))});out geom;')
    for e in (o or {}).get('elements', []): json.dump(e, open(f'{OUT}/rel/{e["id"]}.json', 'w'))
    print(k + 6, 'of', len(todo), flush=True); time.sleep(1)
print('DONE', len(os.listdir(OUT + '/rel')), flush=True)
