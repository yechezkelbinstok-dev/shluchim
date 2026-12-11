import json, sys, numpy as np
from shapely.geometry import shape
from shapely import contains_xy
from shapely.ops import unary_union
from pyproj import Transformer
from scipy.optimize import differential_evolution
rgb, land, out = sys.argv[1:4]; W, H = 1920, 1080
a = np.fromfile(rgb, dtype=np.uint8).reshape(H, W, 3).astype(int)
mask = (np.abs(a - np.array([215, 224, 238])).sum(2) > 45)
valid = np.ones((H, W), bool); valid[:130, :420] = False; valid[1000:, :] = False
L = unary_union([shape(x) for x in json.load(open(land))['geometries']])
lon, lat = np.meshgrid(np.arange(-30, 75, 0.15), np.arange(22, 78, 0.15)); lon, lat = lon.ravel(), lat.ravel()
isl = contains_xy(L, lon, lat)
T = Transformer.from_crs('EPSG:4326', '+proj=mill', always_xy=True); X, Y = T.transform(lon, lat)
def sc(q):
    s = np.exp(q[0]); u = np.round(s * X + q[1]).astype(int); v = np.round(-s * Y + q[2]).astype(int)
    ok = (u >= 0) & (u < W) & (v >= 0) & (v < H); u, v, il = u[ok], v[ok], isl[ok]; k = valid[v, u]
    return 1.0 if k.sum() < 30000 else -(mask[v[k], u[k]] == il[k]).mean()
r = differential_evolution(sc, [(np.log(1.2e-4), np.log(4e-4)), (-500, 1500), (500, 3500)], popsize=40, maxiter=300, tol=1e-9, seed=5, polish=False)
print('score', round(-r.fun, 4), r.x)
json.dump({'proj': '+proj=mill', 'params': [float(np.exp(r.x[0])), float(r.x[1]), float(r.x[2]), 0.0]}, open(out, 'w'))
