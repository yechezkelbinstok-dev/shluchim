# Hillshade in web mercator from the elevation tiles, in pieces: NAME_z.npy (uint8, 128 = flat) and each piece's corner in tiles (shade.json: z -> [[name, x0, y0, W, H], ...]).
# Drawing blends the two levels nearest the picture's own scale; where a level has no piece the one below shows, the edges feathered.
#   python3 -I shade.py DEMDIR OUTDIR NAME W S E N Z [Z ...]
import sys, os, json, math, numpy as np, cv2, fcntl
cv2.setNumThreads(2); D, OUT, NAME = sys.argv[1:4]; w, s, e, n = map(float, sys.argv[4:8]); os.makedirs(OUT, exist_ok=True)
def xy(lo, la, z): k = 2 ** z; return (lo + 180) / 360 * k, (1 - math.log(math.tan(math.radians(la)) + 1 / math.cos(math.radians(la))) / math.pi) / 2 * k
for z in map(int, sys.argv[8:]):
    a, b = xy(w, n, z), xy(e, s, z); x0, y0, x1, y1 = int(a[0]), int(a[1]), int(b[0]), int(b[1]); W, H = (x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256
    out = np.lib.format.open_memmap(f'{OUT}/{NAME}_{z}.npy', 'w+', np.uint8, (H, W)); miss = 0; zen = math.radians(50)
    for r in range(y0, y1 + 1, 6):                                       # six rows of tiles at a time, with one more on each side
        R = range(r - 1, min(r + 6, y1 + 1) + 1); E = np.zeros((len(R) * 256, W), np.float32)
        for j, y in enumerate(R):
            for x in range(x0, x1 + 1):
                im = cv2.imread(f'{D}/{z}/{x}_{y}.png') if os.path.exists(f'{D}/{z}/{x}_{y}.png') else None
                if im is None: miss += y0 <= y <= y1; continue
                im = im.astype(np.float32); E[j * 256:j * 256 + 256, (x - x0) * 256:(x - x0 + 1) * 256] = im[..., 2] * 256 + im[..., 1] + im[..., 0] / 256 - 32768
        E = cv2.GaussianBlur(np.maximum(E, -430), (0, 0), 0.7); lat = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * ((np.arange(len(E)) + .5) / 256 + r - 1) / 2 ** z)))); m = (156543.034 / 2 ** z * np.cos(np.radians(lat)))[:, None].astype(np.float32)   # metres a pixel
        ex = 4.6 * (m / 700) ** 0.42                                     # flatter country drawn a little stronger, calmer up close
        gx = np.gradient(E, axis=1) / m * ex; gy = -np.gradient(E, axis=0) / m * ex; del E; slope = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(gy, -gx); o = np.zeros_like(gx)
        for az, k in ((315, .55), (270, .25), (350, .20)): o += k * (math.cos(zen) * np.cos(slope) + math.sin(zen) * np.sin(slope) * np.cos(math.radians(360 - az + 90) - asp))
        o = np.clip(np.clip(1 + 0.85 * (o / math.cos(zen) - 1), 0.5, 1.22) * 128, 0, 255).astype(np.uint8); k = min(6, y1 + 1 - r) * 256; out[(r - y0) * 256:(r - y0) * 256 + k] = o[256:256 + k]
    out.flush()
    with open(f'{OUT}/lock', 'w') as L:
        fcntl.flock(L, fcntl.LOCK_EX); p = f'{OUT}/shade.json'; J = json.load(open(p)) if os.path.exists(p) else {}; J[str(z)] = [q for q in J.get(str(z), []) if q[0] != NAME] + [[NAME, x0, y0, W, H]]; json.dump(J, open(p, 'w'))
    print(NAME, z, W, H, 'tiles missing', miss, flush=True)
