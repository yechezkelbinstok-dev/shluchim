# Taken out of Part 3's finished shades: places where the elevation tiles are at fault, each seen by eye on the map (python3 scratches.py DIR; prep_relief.py runs it last). Lines: [(longitude, latitude), ...].
# Along each line the shades come from the land on both sides of it. (An automatic search was tried and dropped: it takes real ridges, dunes and coasts for scratches.)
import sys, os, json, math, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
box = lambda w, s, e, n: [(w, s), (e, s), (e, n), (w, n), (w, s)]
LINES = [[(35.94, 29.031), (37.0, 29.031)],                            # a scratch in the north of Saudi Arabia (seen in June 1967)
         box(-79., 43., -78.5, 43.25), [(-79., 42.76), (-79., 42.5), (-79.26, 42.5)], [(-79.5, 42.5), (-79.5, 42.25), (-79.85, 42.25)],      # squares of another survey at Niagara and on the shore of Lake Erie
         [(-72.4225, 41.114), (-72.4225, 40.98), (-72.2, 40.98)], [(-72.4225, 41.114), (-72.2, 41.114)]]                              # ... and at the end of Long Island
def mend(s, z, x0, y0, P, r):
    k = 2 ** z * 256; Q = np.array([((lo + 180) / 360 * k - x0 * 256 - .5, (1 - math.log(math.tan(math.radians(la)) + 1 / math.cos(math.radians(la))) / math.pi) / 2 * k - y0 * 256 - .5) for lo, la in P]); H, W = s.shape
    a, b, c, d = max(0, int(Q[:, 0].min()) - 40), min(W, int(Q[:, 0].max()) + 40), max(0, int(Q[:, 1].min()) - 40), min(H, int(Q[:, 1].max()) + 40)
    if a >= b or c >= d: return 0
    m = np.zeros((d - c, b - a), np.uint8); L = lambda v, w: cv2.polylines(v, [np.round((Q - (a, c)) * 16).astype(np.int32)], False, 255, w, cv2.LINE_AA, 4); L(m, 2 * r + 1); g = s[c:d, a:b].astype(np.float32); o = (m == 0).astype(np.float32)
    f = cv2.GaussianBlur(g * o, (0, 0), r) / np.maximum(cv2.GaussianBlur(o, (0, 0), r), 1e-4); u = m.astype(np.float32) / 255; s[c:d, a:b] = np.uint8(np.clip(g * (1 - u) + f * u + .5, 0, 255)); return 1
if __name__ == '__main__':
    D = sys.argv[1]; J = json.load(open(f'{D}/shade.json'))
    for z, L in sorted(J.items(), key=lambda q: int(q[0])):
        z = int(z)
        if z < 5: continue
        for n, x0, y0, W, H in L: s = np.load(f'{D}/{n}_{z}.npy', mmap_mode='r+'); c = sum(mend(s, z, x0, y0, P, 4 if z > 7 else 3) for P in LINES); s.flush(); print(n, z, 'mended', c, flush=True)
