# Put today's Canada - US border, and the two countries' outlines for the tints, on the w1930us canvas (out/w1930us.json).
# The 1929 border set (Cliopatria) draws the line round the Great Lakes, the Niagara and the Detroit and St Clair rivers as a
# coarse staircase, which showed as steps on land and tint spilling across the rivers. The border there was the same in 1929
# as today (the treaty lines of 1783-1842, surveyed and fixed by the 1908 boundary treaty), so Natural Earth's 1:10m
# admin-0 countries (public domain) give the right line. Run from this folder: python3 fix_border.py
# Needs ../../../../.cache/ne_10m_admin_0_countries.geojson (naturalearthdata.com, not committed).
import json, os
import numpy as np
from pyproj import Transformer
from shapely.geometry import shape, box
from shapely.ops import linemerge

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
spec = next(s for s in json.load(open('../frames.json')) if s['name'] == 'w1930us')
W, H = spec['W'], spec['H']
T = Transformer.from_crs('EPSG:4326', spec['proj'], always_xy=True); I = Transformer.from_crs(spec['proj'], 'EPSG:4326', always_xy=True)
xc, yc = T.transform(*spec['center']); k = spec['k'] / 1000.0
def px(lon, lat):
    x, y = T.transform(lon, lat); return W / 2 + (np.asarray(x) - xc) * k, H / 2 - (np.asarray(y) - yc) * k
ex = np.concatenate([np.linspace(0, W, 40), np.full(40, W), np.linspace(W, 0, 40), np.zeros(40)])
ey = np.concatenate([np.zeros(40), np.linspace(0, H, 40), np.full(40, H), np.linspace(H, 0, 40)])
lo, la = I.transform(xc + (ex - W / 2) / k, yc - (ey - H / 2) / k)
VB = box(min(lo) - 3, min(la) - 2, max(lo) + 3, max(la) + 2)
def ring_px(cs):
    cs = np.asarray(cs); x, y = px(cs[:, 0], cs[:, 1]); return [[round(float(a), 1), round(float(b), 1)] for a, b in zip(x, y)]

NE = {f['properties']['ADMIN']: shape(f['geometry']) for f in json.load(open('../../../../.cache/ne_10m_admin_0_countries.geojson'))['features']
      if f['properties']['ADMIN'] in ('Canada', 'United States of America')}
us, ca = NE['United States of America'].buffer(0), NE['Canada'].buffer(0)
F = json.load(open('out/w1930us.json'))
names = {'United States of America': us, 'British Colonial Empire': ca}   # the 1929 set calls Canada's fill British Colonial Empire
assert sorted(f['n'] for f in F['fills']) == sorted(names), [f['n'] for f in F['fills']]
for f in F['fills']:
    g = names[f['n']].intersection(VB); pp = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type == 'Polygon' and not p.is_empty: pp.append([ring_px(p.exterior.coords)] + [ring_px(i.coords) for i in p.interiors])
    f['p'] = pp
# the shared edge of the two countries, clipped to the view
b = us.boundary.intersection(ca.boundary).intersection(VB)
parts = [g for g in getattr(b, 'geoms', [b]) if g.geom_type in ('LineString', 'MultiLineString')]
m = linemerge([l for g in parts for l in getattr(g, 'geoms', [g])])
F['borders'] = [ring_px(l.coords) for l in getattr(m, 'geoms', [m]) if len(l.coords) > 1]
json.dump(F, open('out/w1930us.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print('fills', [(f['n'], len(f['p'])) for f in F['fills']], 'border lines', len(F['borders']), 'points', sum(map(len, F['borders'])))
