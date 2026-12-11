# Sample Natural Earth II colour for each pixel of a frame (feeds base.py's land colour field).
import json, sys, numpy as np, cv2
from pyproj import Transformer
W, H = 1920, 1080
SPECS = {s['name']: s for s in json.load(open('frames.json'))}
NE2 = cv2.imread('ne/NE2_HR_LC_SR_W_DR.tif', cv2.IMREAD_COLOR)
for n in sys.argv[1:]:
    s = SPECS[n]; I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True); T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True)
    W, H = s.get('W', 1920), s.get('H', 1080)
    xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float64), np.arange(H, dtype=np.float64))
    lo, la = I.transform(xc + (gx - W / 2) / k, yc - (gy - H / 2) / k)
    mx = ((np.asarray(lo) + 180) * 60 - 0.5).astype(np.float32); my = ((90 - np.asarray(la)) * 60 - 0.5).astype(np.float32)
    cv2.imwrite(f'out/{n}_terrain.png', cv2.remap(NE2, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)); print('terrain', n, flush=True)
