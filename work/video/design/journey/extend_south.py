# Make a map taller at the bottom without moving anything on it: python3 -I extend_south.py w1813 400 (in the work folder).
# The rashab piece needs Nikolaev (the Rebbe's birthplace, 1902) well inside the picture, and w1813 ended 20 px below it.
# The frame grows by DH rows and its centre moves south by half of that, so every lon/lat keeps its pixel: the map's names,
# borders, dated events, the T'chum and the 1915 zones (all kept in pixels) stand as they were. The vectors already reach
# beyond the old edge (design.py clips them to the view box plus 2 degrees). Only the base picture needs the new rows:
# terrain.py and base.py run again on the taller frame, and the old picture is kept above the old edge, the new rows matched
# to its colour (base.py scales the land colour by the frame's mean, which the new rows change a little) and blended in
# over the last 60 rows. The old files are kept in out/NAME_pre_south/.
import json, sys, os, shutil, subprocess, numpy as np, cv2
from pyproj import Transformer

n, DH = sys.argv[1], int(sys.argv[2])
FR = json.load(open('frames.json')); s = next(f for f in FR if f['name'] == n)
T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True)
k = s['k'] / 1000; xc, yc = T.transform(*s['center']); H0, W0 = s['H'], s['W']
def pxf(center, H, lon, lat):
    cx, cy = T.transform(*center); x, y = T.transform(lon, lat); return W0 / 2 + (x - cx) * k, H / 2 - (y - cy) * k
new_center = list(I.transform(xc, yc - DH / 2 / k))
for lon, lat in [(31.99, 46.97), (39.72, 47.23), (13.4, 52.52), (30.315, 59.939)]:
    a, b = pxf(s['center'], H0, lon, lat), pxf(new_center, H0 + DH, lon, lat)
    assert abs(a[0] - b[0]) < 1e-3 and abs(a[1] - b[1]) < 1e-3, (lon, lat, a, b)
bk = f'out/{n}_pre_south'; os.makedirs(bk, exist_ok=True)
for f in (f'{n}_base.png', f'{n}_terrain.png', f'{n}_water.png', f'{n}.json'):
    if not os.path.exists(f'{bk}/{f}'): shutil.copy(f'out/{f}', f'{bk}/{f}')
old = cv2.imread(f'{bk}/{n}_base.png'); oldw = cv2.imread(f'{bk}/{n}_water.png', cv2.IMREAD_GRAYSCALE)
assert old.shape[:2] == (H0, W0), old.shape
s['H'] = H0 + DH; s['center'] = new_center
json.dump(FR, open('frames.json', 'w'), ensure_ascii=False, indent=1)
J = json.load(open(f'out/{n}.json')); J['H'] = H0 + DH; json.dump(J, open(f'out/{n}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
subprocess.run(['python3', '-I', 'terrain.py', n], check=True)
subprocess.run(['python3', '-I', 'base.py', n], check=True)
new = cv2.imread(f'out/{n}_base.png').astype(np.float32); neww = cv2.imread(f'out/{n}_water.png', cv2.IMREAD_GRAYSCALE)
assert new.shape[:2] == (H0 + DH, W0), new.shape
# colour match: land in the band above the old edge, where both pictures are well clear of it
land = (oldw[H0 - 400:H0 - 80] < 20) & (neww[H0 - 400:H0 - 80] < 20)
o, m = old[H0 - 400:H0 - 80].astype(np.float32)[land], new[H0 - 400:H0 - 80][land]
g = o.mean(0) / m.mean(0); print('colour match (BGR)', np.round(g, 4), 'from', land.sum(), 'px')
a = (1 - neww.astype(np.float32) / 255)[..., None]            # land 1, water 0: water colour does not depend on the mean
new = new * (1 - a) + np.clip(new * g, 0, 255) * a
out = new.copy(); out[:H0] = old
B = 60; w = np.linspace(1, 0, B, dtype=np.float32)[:, None, None]   # old weight over the last B rows above the old edge
out[H0 - B:H0] = old[H0 - B:H0].astype(np.float32) * w + new[H0 - B:H0] * (1 - w)
cv2.imwrite(f'out/{n}_base.png', np.clip(out + 0.5, 0, 255).astype(np.uint8))
wo = neww.copy(); wo[:H0] = oldw; cv2.imwrite(f'out/{n}_water.png', wo)
print(n, 'now', W0, 'x', H0 + DH, 'centre', new_center)
