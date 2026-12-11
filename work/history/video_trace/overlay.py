import json, sys, numpy as np
from pyproj import Transformer
rgb, coast_json, fit, out = sys.argv[1:5]; W, H = 1920, 1080
a = np.fromfile(rgb, dtype=np.uint8).reshape(H, W, 3).copy()
F = json.load(open(fit)); T = Transformer.from_crs('EPSG:4326', F['proj'], always_xy=True); s, tx, ty, rot = F['params']
g = json.load(open(coast_json))
def lines(geom):
    t = geom['type']; c = geom['coordinates']
    if t == 'LineString': yield c
    elif t == 'MultiLineString': yield from c
    elif t == 'Polygon': yield from c
    elif t == 'MultiPolygon':
        for p in c: yield from p
geoms = g['geometries'] if 'geometries' in g else [f['geometry'] for f in g['features']]
for geom in geoms:
    for ln in lines(geom):
        ln = np.array(ln)
        if len(ln) < 2: continue
        # densify
        pts = np.concatenate([np.linspace(ln[i], ln[i+1], 8) for i in range(len(ln)-1)])
        pts = pts[(pts[:,0] > -40) & (pts[:,0] < 80) & (pts[:,1] > 20) & (pts[:,1] < 80)]
        if not len(pts): continue
        x, y = T.transform(pts[:,0], pts[:,1]); c, si = np.cos(rot), np.sin(rot)
        u = np.round(s*(c*x - si*y) + tx).astype(int); v = np.round(-s*(si*x + c*y) + ty).astype(int)
        ok = (u >= 0) & (u < W) & (v >= 0) & (v < H)
        a[v[ok], u[ok]] = [255, 0, 0]
a.tofile(out)
