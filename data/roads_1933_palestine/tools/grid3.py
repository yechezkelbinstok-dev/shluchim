# track each printed grid line of the 1933 motor map (Palestine Grid, every 20 km) band by band, so fold kinks are kept
import sys, json, numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
g = cv2.imread(src, cv2.IMREAD_GRAYSCALE); H, W = g.shape
bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_RECT, (9, 9)))
th = (bh > 18).astype(np.uint8)
vert = cv2.morphologyEx(th, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, 81)))
hori = cv2.morphologyEx(th, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (81, 1)))
B, WIN = 150, 18
def track(img, axis, c_mid, a_mid, a_lo, a_hi):
    pts = {}
    for direction in (1, -1):
        c = c_mid; a = a_mid if direction == 1 else a_mid - B; miss = 0
        while a_lo <= a < a_hi:
            lo = int(round(c)) - WIN - miss * 3; hi = int(round(c)) + WIN + 1 + miss * 3
            prof = (img[a:a + B, lo:hi].sum(0) if axis == 'v' else img[lo:hi, a:a + B].sum(1)).astype(float)
            if prof.max() >= 0.35 * B:
                c = lo + float(np.argmax(prof)); pts[a + B / 2] = c; miss = 0
            else: miss = min(miss + 1, 6)
            a += direction * B
    a = np.array(sorted(pts)); c = np.array([pts[k] for k in a])
    if len(a) > 5:      # drop outliers against a running median
        med = np.array([np.median(c[max(0, i - 4): i + 5]) for i in range(len(c))]); ok = np.abs(c - med) < 5; a, c = a[ok], c[ok]
    return a, c
V, Hl = {}, {}
for k, x in [(-5, 640), (-4, 1600), (-3, 2580), (-2, 3546), (-1, 4500), (0, 5455), (1, 6413), (2, 7361), (3, 8325)]:
    a, c = track(vert, 'v', x, 6000, 700, 13300); V[k] = (a.tolist(), c.tolist())
    print('v', 180 + 20 * k, len(a), 'x range %.0f-%.0f' % (c.min(), c.max()) if len(c) else '')
for k, y in [(-3, 840), (-2, 1790), (-1, 2755), (0, 3720), (1, 4665), (2, 5625), (3, 6590), (4, 7555), (5, 8520), (6, 9480), (7, 10440), (8, 11400), (9, 12355)]:
    a, c = track(hori, 'h', y, 4500, 450, 8600); Hl[k] = (a.tolist(), c.tolist())
    print('h', 240 - 20 * k, len(a), 'y range %.0f-%.0f' % (c.min(), c.max()) if len(c) else '')
json.dump({'V': V, 'H': Hl}, open(out, 'w'))
