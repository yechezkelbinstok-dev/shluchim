# Today's railways (OpenStreetMap) for the stretches OpenHistoricalMap has not drawn: no high-speed lines (but the old Moscow - St Petersburg line, tagged so today), no yards, no metros.
#   python3 rail_fill.py OUTDIR REGION ...      (regions of download.openstreetmap.fr/extracts)
import sys, os, json, subprocess, osmium
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
for r in sys.argv[2:]:
    n = r.split('/')[-1]; p = f'{OUT}/{n}.osm.pbf'; o = f'{OUT}/{n}.json'
    if os.path.exists(o): continue
    if subprocess.run(['curl', '-sfL', '--retry', '8', '--retry-delay', '15', '--retry-all-errors', '-m', '1500', '-A', 'shetachim-map-build/1.0', '-o', p, f'https://download.openstreetmap.fr/extracts/{r}-latest.osm.pbf']).returncode: print(n, 'download failed', flush=True); continue
    R = []
    for w in osmium.FileProcessor(p, osmium.osm.NODE | osmium.osm.WAY).with_locations('flex_mem').with_filter(osmium.filter.EntityFilter(osmium.osm.WAY)).with_filter(osmium.filter.KeyFilter('railway')):
        t = w.tags
        if t.get('railway') not in ('rail', 'abandoned', 'disused', 'razed') or (t.get('highspeed') == 'yes' and 'russia' not in r) or (t.get('service') and t.get('railway') == 'rail') or t.get('usage') in ('industrial', 'military'): continue
        g = [[round(q.lon, 6), round(q.lat, 6)] for q in w.nodes if q.location.valid()]
        if len(g) > 1: R.append([-w.id, t.get('name', ''), t.get('start_date', ''), '', 'osm' if t.get('railway') == 'rail' else 'osm-gone', g])
    json.dump(R, open(o, 'w'), ensure_ascii=False); os.remove(p); print(n, len(R), flush=True)
print('DONE', flush=True)
