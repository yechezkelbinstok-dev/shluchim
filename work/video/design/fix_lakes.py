# Redraw a frame's lakes without reservoirs that did not exist yet in the frame's year (dam year from Natural Earth).
import json, sys, re, numpy as np
from pyproj import Transformer
from shapely.geometry import shape, box
W, H = 1920, 1080
NATURAL = {"Lake Il'Men'", 'Ozero Kubenskoye', 'Lake Imandra', 'Mjøsa', 'Lac Saint-Jean', 'Lake Abitibi', 'Lac Seul', 'Oulujärvi', 'Rikkavesi', 'Koitere', 'Ondozero', 'Umbozero Lake', 'Lake Kovdozero', 'Kemijärvi', 'Akkajaure', 'Stora Lulevatten'}
# reservoirs Natural Earth tags as plain lakes: a point inside, and the year the dam closed
UNTAGGED = [(31.505, 49.888, 1972)]   # Kaniv Reservoir on the Dnieper
from shapely.geometry import Point
LK = [f for f in json.load(open('lakes.json'))['features'] if f['geometry']]
SPECS = {s['name']: s for s in json.load(open('frames.json'))}
for n in sys.argv[1:]:
    s = SPECS[n]; F = json.load(open(f'out/{n}.json')); year = int(re.findall(r'\d{4}', F['en'])[-1])
    W, H = s.get('W', 1920), s.get('H', 1080)
    T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    VB = box(*s['vb']) if s.get('vb') else box(s['center'][0] - 30, s['center'][1] - 16, s['center'][0] + 30, s['center'][1] + 16)
    def ring(cs):
        c = np.asarray(cs); x, y = T.transform(c[:, 0], c[:, 1]); return [[round(W / 2 + (a - xc) * k, 1), round(H / 2 - (b - yc) * k, 1)] for a, b in zip(x, y)]
    out, dropped, gone = [], [], []
    for f in LK:
        p = f['properties']
        late = any(yr > year and shape(f['geometry']).buffer(0).contains(Point(x_, y_)) for x_, y_, yr in UNTAGGED)
        if late or p['featurecla'] == 'Reservoir' and p['name'] not in NATURAL and (p.get('year', -99) > year or p.get('year', -99) == -99 or not p['name']):
            dropped.append(p['name'] or '(unnamed)')
            g = shape(f['geometry']).buffer(0)
            if g.intersects(VB):
                for q in getattr(g, 'geoms', [g]):
                    if q.geom_type == 'Polygon': gone.append([ring(q.exterior.coords)])
            continue
        g = shape(f['geometry']).buffer(0)
        if not g.intersects(VB): continue
        for q in getattr(g, 'geoms', [g]):
            if q.geom_type == 'Polygon': out.append([ring(q.exterior.coords)] + [ring(i.coords) for i in q.interiors])
    F['lakes'] = out; F['reservoirs_gone'] = gone; json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
    print(n, year, len(out), 'lakes; left out', len(dropped), 'reservoirs')
