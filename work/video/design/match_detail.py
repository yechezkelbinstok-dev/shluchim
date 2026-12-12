# Bring a detail canvas's colours to the main canvas's (same projection): the low frequencies from the main base, the relief
# from the detail. Land and water matched apart, so shores do not bleed. python3 -I match_detail.py w1929eu w1929il2
import json, sys, numpy as np, cv2, os
from pyproj import Transformer
m, d = sys.argv[1], sys.argv[2]
S = {s['name']: s for s in json.load(open('frames.json'))}; Sm, Sd = S[m], S[d]
T = Transformer.from_crs('EPSG:4326', Sm['proj'], always_xy=True); xcm, ycm = T.transform(*Sm['center']); xcd, ycd = T.transform(*Sd['center'])
km, kd = Sm['k'] / 1000, Sd['k'] / 1000; sc = km / kd
x0 = Sm['W'] / 2 + (xcd - xcm) * km - Sd['W'] / 2 * sc; y0 = Sm['H'] / 2 - (ycd - ycm) * km - Sd['H'] / 2 * sc
src = f'out/{d}_base_raw.png'
if not os.path.exists(src): os.rename(f'out/{d}_base.png', src)
D = cv2.imread(src).astype(np.float32); M = cv2.imread(f'out/{m}_base.png').astype(np.float32)
h, w = D.shape[:2]; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
Mu = cv2.remap(M, x0 + gx * sc, y0 + gy * sc, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
water = cv2.imread(f'out/{d}_water.png', cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
out = D.copy()
for mask in (1 - water, water):
    mk = cv2.GaussianBlur(mask, (0, 0), 50) + 1e-4
    for c in range(3):
        a = cv2.GaussianBlur(Mu[..., c] * mask, (0, 0), 50) / mk; b = cv2.GaussianBlur(D[..., c] * mask, (0, 0), 50) / mk
        out[..., c] = np.where(mask > 0.5, D[..., c] * np.clip(a / np.maximum(b, 1), 0.7, 1.4), out[..., c])
cv2.imwrite(f'out/{d}_base.png', np.clip(out, 0, 255).astype(np.uint8))
print('matched', d, 'to', m, 'scale', round(sc, 4), 'offset', round(x0, 1), round(y0, 1))
