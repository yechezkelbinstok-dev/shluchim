# Central Powers (olive) area from a WWI frame -> polygons in lon/lat, clipped to the Eastern Front region
import json, sys, numpy as np, cv2
from pyproj import Transformer
from shapely.geometry import Polygon, MultiPolygon, box, Point
from shapely.ops import unary_union
W, H = 1920, 1080
F = json.load(open(sys.argv[1])); s, tx, ty, _ = F['params']
inv = Transformer.from_crs('+proj=mill', 'EPSG:4326', always_xy=True)
fwd = Transformer.from_crs('EPSG:4326', '+proj=mill', always_xy=True)
def px2ll(u, v): return inv.transform((np.asarray(u) - tx) / s, -(np.asarray(v) - ty) / s)
def ll2px(lo, la):
    x, y = fwd.transform(lo, la); return s * np.asarray(x) + tx, -s * np.asarray(y) + ty
def olive(a):
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV).astype(int)
    h, sat, val = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    m = (h >= 20) & (h <= 72) & (sat >= 25) & (val <= 200)   # olive, and fading-in gains closer to olive than to Russian blue
    text = (sat < 40) & (val > 200)            # white numbers / labels: unknown
    return m, text
def polys(rgbfile, region=(12, 44, 46, 62)):
    a = np.fromfile(rgbfile, dtype=np.uint8).reshape(H, W, 3)
    m, text = olive(a)
    m = m.astype(np.uint8)
    # labels sitting on the front: close small gaps, then fill text pixels from the neighbourhood majority
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    closed = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)
    m = np.where(text, closed, m).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    out = []
    if hier is None: return MultiPolygon()
    hier = hier[0]
    for i, c in enumerate(cs):
        if hier[i][3] != -1 or cv2.contourArea(c) < 400: continue
        holes = [cs[j] for j in range(len(cs)) if hier[j][3] == i and cv2.contourArea(cs[j]) > 400]
        def ring(cc):
            cc = cc[:, 0, :].astype(float); lo, la = px2ll(cc[:, 0], cc[:, 1]); return list(zip(lo, la))
        if len(c) < 4: continue
        p = Polygon(ring(c), [ring(hh) for hh in holes if len(hh) >= 4]).buffer(0)
        out.append(p)
    g = unary_union(out).intersection(box(*region))
    return g.simplify(0.02)
if __name__ == '__main__':
    fit, rgb, outjson = sys.argv[1], sys.argv[2], sys.argv[3]
    g = polys(rgb)
    json.dump(g.__geo_interface__, open(outjson, 'w'))
