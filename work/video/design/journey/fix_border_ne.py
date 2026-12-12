# Borders and country outlines from Natural Earth for a canvas where the border has not moved since (the Canada - US line
# is the same in 1929 as today; the 1929 border set draws it round the lakes and rivers as a staircase).
# python3 -I fix_border_ne.py w1930us
import json, sys, numpy as np, shapefile
from pyproj import Transformer
from shapely.geometry import shape, box
NE = '../ne_admin'
for n in sys.argv[1:]:
    S = {s['name']: s for s in json.load(open('frames.json'))}[n]; F = json.load(open(f'out/{n}.json'))
    W, H = S['W'], S['H']; T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
    def ring(cs): cs = np.asarray(cs); x, y = T.transform(cs[:, 0], cs[:, 1]); return [[round(W / 2 + (a - xc) * k, 1), round(H / 2 - (b - yc) * k, 1)] for a, b in zip(x, y)]
    VB = box(S['center'][0] - 22, S['center'][1] - 10, S['center'][0] + 22, S['center'][1] + 10)
    lines = []
    for sr in shapefile.Reader(f'{NE}/ne_10m_admin_0_boundary_lines_land/ne_10m_admin_0_boundary_lines_land').iterShapeRecords():
        g = shape(sr.shape.__geo_interface__)
        if not g.intersects(VB): continue
        g = g.intersection(VB)
        for l in getattr(g, 'geoms', [g]):
            if l.geom_type == 'LineString' and len(l.coords) > 1: lines.append(ring(l.coords))
    fills = {}
    R = shapefile.Reader(f'{NE}/ne_10m_admin_0_countries_lakes/ne_10m_admin_0_countries_lakes'); flds = [f[0] for f in R.fields[1:]]
    for sr in R.iterShapeRecords():
        nm = dict(zip(flds, sr.record)).get('ADMIN')
        g = shape(sr.shape.__geo_interface__).buffer(0)
        if not g.intersects(VB): continue
        g = g.intersection(VB)
        for p in getattr(g, 'geoms', [g]):
            if p.geom_type == 'Polygon' and not p.is_empty: fills.setdefault(nm, []).append([ring(p.exterior.coords)] + [ring(i.coords) for i in p.interiors])
    F['borders'] = lines; F['fills'] = [{'n': k_, 'p': v} for k_, v in fills.items()]
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'))
    print(n, len(lines), 'border lines;', {k_: len(v) for k_, v in fills.items()})
