# The main lines of the North American Rail Network (US DOT, public domain), for the stretches OpenHistoricalMap has not drawn.
#   python3 -I rail_us.py OUT.json STATE ...
import sys, json, urllib.request, urllib.parse, concurrent.futures as cf
U = 'https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_North_American_Rail_Network_Lines/FeatureServer/0/query'
def ask(**k): return json.load(urllib.request.urlopen(urllib.request.Request(U, data=urllib.parse.urlencode(dict(k, f=k.get('f', 'json'))).encode(), headers={'User-Agent': 'shetachim-map-build/1.0'}), timeout=50))
def one(st):
    w = f"STATEAB='{st}' AND NET NOT IN ('Y','S','I')"; ids = sorted(ask(where=w, returnIdsOnly='true')['objectIds'] or []); o = []
    for i in range(0, len(ids), 1000):
        for f in ask(where=f'OBJECTID>={ids[i]} AND OBJECTID<={ids[min(i + 999, len(ids) - 1)]} AND {w}', outFields='OBJECTID,SUBDIV,NET', outSR='4326', f='geojson')['features']:
            g = f['geometry']
            for c in ([g['coordinates']] if g['type'] == 'LineString' else g['coordinates']): o.append([-f['properties']['OBJECTID'] - 10**12, f['properties']['SUBDIV'] or '', '', '', 'osm' if f['properties']['NET'] in ('M', 'O') else 'osm-gone', [[round(a, 6), round(b, 6)] for a, b, *_ in c]])
    print(st, len(ids), len(o), flush=True); return o
with cf.ThreadPoolExecutor(4) as ex: json.dump([w for r in ex.map(one, sys.argv[2:]) for w in r], open(sys.argv[1], 'w'))
print('DONE')
