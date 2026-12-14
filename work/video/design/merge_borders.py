# Redraw a frame's borders with vassals folded into their overlord, so only the real state lines show.
import json, sys, numpy as np
from pyproj import Transformer
from shapely.geometry import Polygon, box, LineString
from shapely.ops import unary_union, linemerge
W, H = 1920, 1080
FOLD = {'Zaporozhian Cossacks': 'Russian Empire', 'Sloboda Ukraine': 'Russian Empire', 'Kalmyk Khanate': 'Russian Empire', 'Cossack Hetmanate': 'Russian Empire',
        'Principality of Moldavia': 'Ottoman Empire', 'Principality of Wallachia': 'Ottoman Empire', 'Duchy of Courland': 'Polish-Lithuanian Commonwealth'}
FILM = json.load(open('../film/film.json')); SPECS = {s['name']: s for s in json.load(open('frames.json'))}
LAND = unary_union([Polygon(*[c for c in [None]][0:0]) for _ in []] or [__import__('shapely.geometry', fromlist=['shape']).shape(f['geometry']).buffer(0) for f in json.load(open('land.json'))['features'] if f['geometry']])
for n in sys.argv[1:]:
    s = SPECS[n]; T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True)
    W, H = s.get('W', 1920), s.get('H', 1080)
    xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    groups = {}
    fold = dict(FOLD, **({'First French Empire': 'Russian Empire', 'Bessarabia': 'Russian Empire'} if s['set'] == 'C1812' else {}))
    for f in FILM['sets'][s['set']]['f']:
        if s['set'] == 'C1812' and f['n'] == 'First French Empire':   # only its part inside Russia (the conquest of 1812)
            polys = [Polygon(r[0], r[1:]).buffer(0).intersection(box(22.0, 50.0, 45.0, 58.5)) for r in f['r']]
        else: polys = [Polygon(r[0], r[1:]).buffer(0) for r in f['r']]
        groups.setdefault(fold.get(f['n'], f['n']), []).extend(polys)
    lines = unary_union([unary_union(v).boundary for v in groups.values()])
    VB = box(*s['vb']) if s.get('vb') else box(s['center'][0] - 25, s['center'][1] - 14, s['center'][0] + 25, s['center'][1] + 14); lines = lines.intersection(VB)
    lines = lines.difference(LAND.intersection(VB.buffer(1)).boundary.buffer(0.06))   # (the coast near the map only: the same, faster)
    # pieces joined into whole lines where they meet end to end (the CShapes sets' lines came in hundreds of short pieces, Dec 14)
    if not lines.is_empty and lines.geom_type == 'MultiLineString': lines = linemerge(lines)
    out = []
    for l in getattr(lines, 'geoms', [lines]):
        if l.geom_type != 'LineString' or len(l.coords) < 2: continue
        c = np.asarray(l.coords); x, y = T.transform(c[:, 0], c[:, 1])
        out.append([[round(W / 2 + (a - xc) * k, 1), round(H / 2 - (b - yc) * k, 1)] for a, b in zip(x, y)])
    F = json.load(open(f'out/{n}.json')); F['borders'] = out
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False); print(n, len(out), 'border lines')
