# Inputs for building the 1929 main map (m1929) with the design pipeline (design.py, terrain.py, ... base.py) in a work folder:
#   land.json, lakes.json, rivers8.json (Natural Earth 10m, from the shapefiles), empty states_lines.json / states_pts.json,
#   and ../film/film.json holding only the border set C1929, cut from data/history-borders.topojson (Cliopatria v0.2.2) the
#   way work/video/film/build_film.py cuts its sets.
#   python3 prep_inputs.py NE_SHAPEFILE_DIR REPO WORK/design      (needs pyshp, shapely)
import json, sys, os, re
import shapefile
from shapely.geometry import shape, box, Polygon, MultiPolygon, mapping
from shapely.ops import unary_union
NE, REPO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
def shp2gj(name, out, keep=None):
    r = shapefile.Reader(os.path.join(NE, name)); fields = [f[0] for f in r.fields[1:]]; feats = []
    for sr in r.iterShapeRecords():
        p = dict(zip(fields, sr.record)); p = {k: v for k, v in p.items() if keep is None or k in keep}
        feats.append({'type': 'Feature', 'properties': p, 'geometry': sr.shape.__geo_interface__})
    json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(OUT, out), 'w')); print(out, len(feats), flush=True)
shp2gj('ne_10m_land.shp', 'land.json', keep=set())
shp2gj('ne_10m_lakes.shp', 'lakes.json')
shp2gj('ne_10m_rivers_lake_centerlines.shp', 'rivers8.json', keep={'name', 'name_en', 'scalerank', 'featurecla'})
for f in ('states_lines.json', 'states_pts.json'): json.dump({'type': 'FeatureCollection', 'features': []}, open(os.path.join(OUT, f), 'w'))
# ---- the 1929 border set (build_film.py's cut_set over its BB, on Natural Earth land)
BB = box(-130, 10, 75, 75)
def rnd(c, n=3): return [round(c[0], n), round(c[1], n)]
def rings(g):
    out = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type == 'Polygon' and p.area > 2e-4:
            out.append([[rnd(c) for c in p.exterior.coords]] + [[rnd(c) for c in i.coords] for i in p.interiors if i.length > 0.05])
    return out
land = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open(os.path.join(OUT, 'land.json')))['features']]).intersection(BB)
landp = land.buffer(0)
T = json.load(open(os.path.join(REPO, 'data/history-borders.topojson'))); sc, tr = T['transform']['scale'], T['transform']['translate']
arcs = []
for a in T['arcs']:
    x = y = 0; pts = []
    for dx, dy in a: x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
    arcs.append(pts)
def ring(ids):
    pts = []
    for i in ids:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts += a if not pts else a[1:]
    return pts
def geom(g):
    if g['type'] == 'Polygon': return Polygon(ring(g['arcs'][0]), [ring(r) for r in g['arcs'][1:]]).buffer(0)
    if g['type'] == 'MultiPolygon': return unary_union([Polygon(ring(p[0]), [ring(r) for r in p[1:]]).buffer(0) for p in g['arcs']])
    return None
by = {}
for g in T['objects']['borders']['geometries']:
    p = g['properties']
    if p['Name'].startswith('(') or not (p['FromYear'] <= 1929 <= p['ToYear']) or 'arcs' not in g: continue
    s = geom(g)
    if s is not None and not s.is_empty: by.setdefault(p['Name'], []).append(s)
P = {n: unary_union(v).intersection(BB) for n, v in by.items()}; P = {n: g for n, g in P.items() if not g.is_empty and g.area > 0.01}
allp = unary_union(list(P.values())); fills = []
for n, g in P.items():
    others = unary_union([h for k, h in P.items() if k != n])
    ext = g.union(g.buffer(0.2).difference(allp)).difference(others).intersection(landp)
    if not ext.is_empty: fills.append({'n': n, 'r': rings(ext)})
lines = []; names = list(P)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = P[names[i]], P[names[j]]
        if not a.buffer(0.05).intersects(b): continue
        s = a.boundary.intersection(b.buffer(0.03)).intersection(landp.buffer(-0.03))
        for l in getattr(s, 'geoms', [s]):
            if l.geom_type == 'LineString' and l.length > 0.3: lines.append([rnd(c) for c in l.coords])
os.makedirs(os.path.join(OUT, '../film'), exist_ok=True)
json.dump({'sets': {'C1929': {'f': fills, 'b': lines, 'l': []}}}, open(os.path.join(OUT, '../film/film.json'), 'w'), separators=(',', ':'))
print('C1929', len(fills), 'fills', len(lines), 'border lines', sorted(P)[:80])
