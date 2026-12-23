# the countries of a map file on a given day (its fills, then each change of hands up to that day), as shapely shapes in map px
import json
from pyproj import Transformer
from shapely.geometry import Polygon
from shapely.ops import unary_union
S = {s['name']: s for s in json.load(open('frames.json'))}
def proj(cv):
    s = S[cv]; T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True); xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    return (lambda lo, la: (s['W'] / 2 + (T.transform(lo, la)[0] - xc) * k, s['H'] / 2 - (T.transform(lo, la)[1] - yc) * k)), (lambda x, y: I.transform((x - s['W'] / 2) / k + xc, yc - (y - s['H'] / 2) / k))
poly = lambda ps: unary_union([Polygon(q[0], [r for r in q[1:] if len(r) > 3]).buffer(0) for q in ps if len(q[0]) > 3])
def state(cv, day):
    M = json.load(open(f'out/{cv}.json')); P = {}
    for f in M['fills']: P[f['n']] = P.get(f['n'], Polygon()).union(poly(f['p']))
    for e in sorted(M.get('events') or [], key=lambda e: e['d']):
        if e['d'][:10] > day: break
        g = poly(e['p'])
        for n in list(P): P[n] = P[n].difference(g)
        P[e['to']] = P.get(e['to'], Polygon()).union(g)
    return M, {n: g for n, g in P.items() if not g.is_empty and g.area > 1}
