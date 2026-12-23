# Hillshade mosaics in web mercator, one a zoom level, from the elevation tiles: SHADE_z.npy (uint8, 128 = flat) and its corner in tiles (SHADE.json).
# Drawing blends the two levels nearest the picture's own scale, so the ground is sharp at every zoom and never shimmers.
#   python3 -I shade.py DEMDIR OUTDIR Z [Z ...]
import sys, os, json, math, numpy as np, cv2, glob
cv2.setNumThreads(2); D, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
for z in map(int, sys.argv[3:]):
    T = [tuple(map(int, os.path.basename(p)[:-4].split('_'))) for p in glob.glob(f'{D}/{z}/*.png')]; x0, x1 = min(t[0] for t in T), max(t[0] for t in T); y0, y1 = min(t[1] for t in T), max(t[1] for t in T)
    H, W = (y1 - y0 + 1) * 256, (x1 - x0 + 1) * 256; E = np.zeros((H, W), np.float32)
    for x, y in T:
        im = cv2.imread(f'{D}/{z}/{x}_{y}.png')
        if im is None: continue
        im = im.astype(np.float32); E[(y - y0) * 256:(y - y0 + 1) * 256, (x - x0) * 256:(x - x0 + 1) * 256] = im[..., 2] * 256 + im[..., 1] + im[..., 0] / 256 - 32768
    E = cv2.GaussianBlur(np.maximum(E, 0), (0, 0), 0.7)
    lat = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * (np.arange(H) / 256 + y0 + 0.5 / 256) / 2 ** z)))); m = (156543.034 / 2 ** z * np.cos(np.radians(lat)))[:, None].astype(np.float32)   # metres a pixel
    ex = 4.6 * (float(m.mean()) / 700) ** 0.42                                     # flatter country drawn a little stronger, calmer up close
    gx = np.gradient(E, axis=1) / m * ex; gy = -np.gradient(E, axis=0) / m * ex; slope = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(gy, -gx); zen = math.radians(50); out = np.zeros((H, W), np.float32)
    for az, w in ((315, .55), (270, .25), (350, .20)): out += w * (np.cos(zen) * np.cos(slope) + np.sin(zen) * np.sin(slope) * np.cos(math.radians(360 - az + 90) - asp))
    r = np.clip(1 + 0.85 * (out / math.cos(zen) - 1), 0.5, 1.22); np.save(f'{OUT}/shade_{z}.npy', np.clip(r * 128, 0, 255).astype(np.uint8))
    J = json.load(open(f'{OUT}/shade.json')) if os.path.exists(f'{OUT}/shade.json') else {}; J[str(z)] = [x0, y0, W, H]; json.dump(J, open(f'{OUT}/shade.json', 'w')); print(z, W, H, flush=True)
