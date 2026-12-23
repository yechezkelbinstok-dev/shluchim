# one still:  python3 still.py OUT.png DATE LON LAT PX_PER_KM [ROT_DEG]
import sys, os, time, shapely; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia, cv2, math, atlas as at, borders as bo, prep_common as pc, numpy as np
from shapely.ops import unary_union, linemerge
O = os.environ.get('OHM', '/tmp/claude-0/s/744041121381/scratchpad/ohm'); out, date, lon, lat, sc = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:6]); rot = math.radians(float(sys.argv[6])) if len(sys.argv) > 6 else 0
COL = {'Russian Empire': '#cfe3c0', 'Poland-Lithuania': '#f3dcc6', 'Kingdom of Prussia': '#cfd9ea', 'Ottoman Empire': '#ecd0d6', 'Sweden': '#f3e8bd', 'Kingdom of Hungary': '#e6dcc0', 'Crimean Khanate': '#e2d4ea', 'Duchy of Warsaw': '#f3dcc6', 'Austrian Empire': '#e6dcc0', 'Galicia and Lodomeria': '#e6dcc0'}
t0 = time.time(); a = at.Atlas('east'); W, H = 1920, 1080; cx, cy = pc.ll2(lon, lat); R = math.hypot(W, H) / 2 / sc + 60; v = shapely.box(cx - R, cy - R, cx + R, cy + R); F, L = [], {}
tol = 0.3 / sc; print('atlas', round(time.time() - t0, 1), flush=True)
for i, n, d0, d1 in bo.on(O, date):
    if n not in COL: continue
    P, ways = bo.poly(O, i); P = shapely.make_valid(P).intersection(v)
    if P.is_empty: continue
    q = []; [q.append([np.asarray(r.coords) for r in (g.exterior, *g.interiors)]) for g in getattr(P, 'geoms', [P]) if g.geom_type == 'Polygon']; F.append((COL[n], at.path(q))); print(n, d0, d1, i, flush=True)
    for k, l in ways.items(): 
        if l.intersects(v): L[k] = l
import pickle; land = pickle.load(open(f'{at.D}/east/land.pkl', 'rb'))[5.5]
LP = unary_union([shapely.Polygon(p[0], p[1:]).buffer(0) for p in land if shapely.box(p[0][:, 0].min(), p[0][:, 1].min(), p[0][:, 0].max(), p[0][:, 1].max()).intersects(v)]).intersection(v); shapely.prepare(LP)
inner = LP.buffer(-max(0.6, 1.2 / sc)); G = [shapely.simplify(l.intersection(v), tol) for l in L.values()]; G = [l.intersection(LP) for l in G if l.intersects(inner)]
B = [np.asarray(m.coords) for g in G for m in getattr(g, 'geoms', [g]) if m.geom_type == 'LineString' and m.length > 0.3 and m.intersects(inner)]
t0 = time.time(); im, M = a.frame(lon, lat, sc, F, at.lpath(B), rot); print('frame', round(time.time() - t0, 2)); cv2.imwrite(out, im)
