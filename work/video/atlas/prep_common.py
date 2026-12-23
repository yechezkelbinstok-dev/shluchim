import numpy as np, shapely
from pyproj import Transformer
# east: Part 1. west: Part 2, one map from Chicago to Eretz Yisroel, so that nothing ever changes over.
PROJ = {'east': '+proj=lcc +lat_1=45 +lat_2=60 +lat_0=52 +lon_0=28 +datum=WGS84', 'west': '+proj=merc +lon_0=-25 +datum=WGS84'}
BOX = {'east': (-4, 42, 53, 64.5), 'west': (-100, 24, 55, 67)}
# px a km (of the projection) -> how far a line may stray, km. A third value: only there is it ever seen so near (W S E N)
LOD = {'east': {1.2: 0.3, 2.6: 0.13, 5.5: 0.06}, 'west': {0.35: 1.0, 0.7: 0.5, 1.3: 0.26, 3.2: 0.1, 26: (0.014, (32.5, 29.3, 37.8, 34.8))}}
# what men have built into the sea since: thin walls and harbours taken off the coast in these boxes (W S E N, km), and land made of the Zuiderzee
WALLS = [((29.3, 59.85, 30.25, 60.12), 0.3), ((34.93, 32.76, 35.10, 32.88), 0.35), ((34.60, 31.77, 34.68, 31.88), 1.1), ((34.7, 32.02, 34.83, 32.14), 0.08), ((34.82, 32.44, 34.92, 32.50), 0.12), ((34.3, 31.6, 34.6, 31.72), 0.08)]
POLDER = [(5.07, 52.36), (5.24, 52.325), (5.36, 52.28), (5.47, 52.265), (5.60, 52.36), (5.80, 52.47), (5.84, 52.56), (5.97, 52.62), (5.93, 52.73), (5.72, 52.83), (5.55, 52.82), (5.3, 52.7), (5.1, 52.5)]
YISROEL = (34.0, 29.4, 36.3, 33.6); HULA = [(35.606, 33.092), (35.622, 33.094), (35.634, 33.083), (35.637, 33.066), (35.632, 33.050), (35.624, 33.040), (35.618, 33.041), (35.612, 33.052), (35.603, 33.068), (35.601, 33.082)]
AREA = 'east'; _T = {}
def tr(a=None):
    a = a or AREA
    if a not in _T: _T[a] = (Transformer.from_crs('EPSG:4326', PROJ[a], always_xy=True), Transformer.from_crs(PROJ[a], 'EPSG:4326', always_xy=True))
    return _T[a]
def pr(g, a=None): return shapely.transform(g, lambda c: np.stack(tr(a)[0].transform(c[:, 0], c[:, 1]), 1) / 1000 * [1, -1])
def ll2(lo, la, a=None): x, y = tr(a)[0].transform(lo, la); return x / 1000, -y / 1000
