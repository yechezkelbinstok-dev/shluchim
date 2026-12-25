# The open-pit mines of today, which the elevation tiles have and the map of 1745-1947 must not: a closed hole more than 60 m deep in country that is otherwise flat is no valley (Krivoy Rog, the pits by Stary Oskol and Kursk, Belchatow, the Rhine).
#   python3 -I mines.py DEMDIR SHADEDIR OUT.json      finds them in the pieces of zoom 8 (circles: lon, lat, radius in km, depth); shade.py fills them in from the land around
import sys, json, math, os, numpy as np, cv2; from scipy import ndimage as nd; from skimage.morphology import reconstruction
cv2.setNumThreads(1); D, SH, OUT = sys.argv[1:4]; J = json.load(open(f'{SH}/shade.json')); L = []; Z = 8; B, O = 6, 1
def tile(x, y):
    im = cv2.imread(f'{D}/{Z}/{x}_{y}.png') if os.path.exists(f'{D}/{Z}/{x}_{y}.png') else None
    if im is None: return np.zeros((256, 256), np.float32)
    im = im.astype(np.float32); return im[..., 2] * 256 + im[..., 1] + im[..., 0] / 256 - 32768
for name, x0, y0, W, H in J[str(Z)]:
    for by in range(y0, y0 + H // 256, B):
        for bx in range(x0, x0 + W // 256, B):
            E = np.vstack([np.hstack([tile(x, y) for x in range(bx - O, bx + B + O)]) for y in range(by - O, by + B + O)])
            if E.max() <= 0: continue
            E = np.maximum(E, -20 if name != 'me' else -500); s = E.copy(); s[1:-1, 1:-1] = E.max(); d = reconstruction(s, E, method='erosion') - E; lb, n = nd.label(d > 25)
            if not n: continue
            lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (by + B / 2) / 2 ** Z)))); m = 156.543034 / 2 ** Z * math.cos(math.radians(lat))      # km a pixel
            for i, sl in enumerate(nd.find_objects(lb), 1):
                q = lb[sl] == i; dep = float((d[sl] * q).max()); cy, cx = nd.center_of_mass(q); cy += sl[0].start; cx += sl[1].start; r = math.sqrt(q.sum() / math.pi) * m
                if dep < 60 or r > 9 or not (O * 256 <= cx < (B + O) * 256 and O * 256 <= cy < (B + O) * 256): continue
                a = int(12 / m); w = E[max(0, int(cy) - a):int(cy) + a, max(0, int(cx) - a):int(cx) + a]; rel = float(np.percentile(w, 90) - np.percentile(w, 15))
                X, Y = bx - O + cx / 256, by - O + cy / 256; lo = X / 2 ** Z * 360 - 180; la = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * Y / 2 ** Z)))); ext = max(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start) * m / 2
                L.append(dict(set=name, lon=round(lo, 3), lat=round(la, 3), r=round(max(r, ext), 2), depth=round(dep), relief=round(rel)))
L.sort(key=lambda q: -q['depth'] / (q['relief'] + 30)); json.dump(L, open(OUT, 'w'), indent=0); print(len(L))
