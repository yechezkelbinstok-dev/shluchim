import numpy as np, shapely
from pyproj import Transformer
PROJ = {'east': '+proj=lcc +lat_1=45 +lat_2=60 +lat_0=52 +lon_0=28 +datum=WGS84', 'west': '+proj=lcc +lat_1=36 +lat_2=60 +lat_0=48 +lon_0=15 +datum=WGS84'}
AREA = 'east'; _T = {}
def tr(a=None):
    a = a or AREA
    if a not in _T: _T[a] = (Transformer.from_crs('EPSG:4326', PROJ[a], always_xy=True), Transformer.from_crs(PROJ[a], 'EPSG:4326', always_xy=True))
    return _T[a]
def pr(g, a=None): return shapely.transform(g, lambda c: np.stack(tr(a)[0].transform(c[:, 0], c[:, 1]), 1) / 1000 * [1, -1])
def ll2(lo, la, a=None): x, y = tr(a)[0].transform(lo, la); return x / 1000, -y / 1000
