# The de facto line in Ukraine after CShapes ends (2019), as border sets for the world map (world_borders.py reads every day
# set in SETS): the owner, Dec 17, "Use de facto tho like when Russia annexes Ukraine parts". Each day the land Russia holds in
# Ukraine (DeepStateMap's areas: occupied, the parts of Donetsk and Lugansk held since 2014, Crimea, Tuzla; its grey "unknown
# status" ground left with Ukraine) goes to Russia, and the bits of Ukraine cut off behind the line go with it, as
# scripts/occupation-line.mjs does for the website. Days: 30 Sept 2022, the annexation of the four regions, as the land held
# then; 11 Nov 2022, Kherson's west bank back; the line at the start of 2024, 2025 and 2026; and today. Before 30 Sept 2022 the
# map has Ukraine as CShapes does (Crimea Russian from 18 March 2014). Front line: DeepStateMap.live (credit in the film).
#   python3 -I ukraine_sets.py SETS DSM_DIR      (DSM_DIR: h_ID.json from /api/history/ID/geojson, last.json from /api/history/last)
import sys, os, json, datetime as dt
from shapely.geometry import shape, mapping, Polygon, MultiPolygon, LineString, MultiLineString
from shapely.ops import unary_union, linemerge
SETS, DSM = sys.argv[1], sys.argv[2]
HELD = ('Окуповано /// Occupied', 'CADR and CALR', 'Occupied Crimea', 'Occupied Tuzla')
DAYS = {'2022-09-30': 'h_1664526365.json', '2022-11-11': 'h_1668200658.json', '2024-01-01': 'h_1704057558.json',
        '2025-01-01': 'h_1735678434.json', '2026-01-01': 'h_1767200597.json'}
last = json.load(open(f'{DSM}/last.json')); DAYS[dt.datetime.fromtimestamp(last['id'], dt.timezone.utc).strftime('%Y-%m-%d')] = 'last.json'
base_day = sorted(f[:-5] for f in os.listdir(SETS) if f.endswith('.json') and f[:-5] < '2022')[-1]
B = json.load(open(f'{SETS}/{base_day}.json'))
def geom(rings): return unary_union([Polygon(r[0], [q for q in r[1:] if len(q) > 2]).buffer(0) for r in rings])
def rings(g): return [[list(map(list, p.exterior.coords))] + [list(map(list, i.coords)) for i in p.interiors] for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon']
U = {f['n']: f for f in B['f']}; UKR0 = geom(U['Ukraine']['r']); RUS0 = geom(U['Russian Federation']['r'])
print('base', base_day, 'Ukraine', round(UKR0.area, 2), 'sq deg', file=sys.stderr)
for day, fn in sorted(DAYS.items()):
    d = json.load(open(f'{DSM}/{fn}')); fs = d['map']['features'] if 'map' in d else d['features']
    ps = []
    for f in fs:
        n = (f['properties'].get('name') or '').replace('\xa0', ' ')
        if 'Polygon' not in (f.get('geometry') or {}).get('type', '') or not any(k in n for k in HELD): continue
        g = shape({'type': f['geometry']['type'], 'coordinates': [[[c[:2] for c in r] for r in p] for p in f['geometry']['coordinates']] if f['geometry']['type'] == 'MultiPolygon'
                   else [[c[:2] for c in r] for r in f['geometry']['coordinates']]}).buffer(0)
        ps.append(g)
    held = unary_union(ps).buffer(0.01).buffer(-0.01).intersection(UKR0)
    rest = UKR0.difference(held); parts = sorted(getattr(rest, 'geoms', [rest]), key=lambda p: -p.area)
    main = parts[0]; cut = [p for p in parts[1:] if p.buffer(0.1).intersects(held)]   # (slivers along the old border, where the two outlines part)
    held = unary_union([held] + cut); ukr = UKR0.difference(held)
    held = unary_union([p for p in getattr(held, 'geoms', [held]) if p.area > 0.002])
    rus = unary_union([RUS0, held])
    # the border lines: the old ones, but for those through the held land (the international border along it), and the line
    lines = []
    hb = held.buffer(0.02)
    for l in B['b']:
        L = LineString(l)
        if L.length == 0: continue
        keep = L.difference(hb)
        for q in getattr(keep, 'geoms', [keep]):
            if q.geom_type == 'LineString' and q.length > 0.005: lines.append([list(c) for c in q.coords])
    front = held.boundary.intersection(UKR0.buffer(-0.015))
    front = linemerge([q for q in getattr(front, 'geoms', [front]) if q.geom_type == 'LineString'])
    for q in getattr(front, 'geoms', [front]):
        if q.geom_type == 'LineString' and q.length > 0.01: lines.append([[round(x, 4), round(y, 4)] for x, y in q.simplify(0.003).coords])
    out = dict(B); out['f'] = [dict(f, r=rings(ukr)) if f['n'] == 'Ukraine' else dict(f, r=rings(rus)) if f['n'] == 'Russian Federation' else f for f in B['f']]
    out['b'] = lines
    json.dump(out, open(f'{SETS}/{day}.json', 'w'))
    print(day, fn, f'held {held.area:.2f} sq deg', f'{len(lines)} lines', file=sys.stderr)
