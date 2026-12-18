# red motor roads of the 1933 Survey of Palestine Motor Map -> skeleton -> polylines (scan pixels, full resolution)
import sys, json, numpy as np, cv2
from skimage.morphology import skeletonize
src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src); Hh, Ww = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
red = (((h <= 11) | (h >= 168)) & (s >= 85) & (v >= 70)).astype(np.uint8)
del hsv, h, s, v
area = np.zeros_like(red); area[700:12330, 560:8470] = 1          # inside the map frame
area[:2960, :3960] = 0; area[2960:5940, :3110] = 0; area[5940:8520, :2460] = 0   # the Haifa, Jerusalem and Jaffa insets
red &= area
red = cv2.morphologyEx(red, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))   # thin red hatching of towns and relief specks out; road strokes and dashes stay
red = cv2.erode(cv2.dilate(red, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (43, 43))), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))   # joins the dashes of second-class roads
n, lab, st, _ = cv2.connectedComponentsWithStats(red, 8)
keep = np.zeros(n, bool); keep[1:] = np.maximum(st[1:, 2], st[1:, 3]) >= 230       # drop the red distance figures and specks
red = keep[lab].astype(np.uint8)
cv2.imwrite(out + '_mask.png', cv2.resize(red * 255, (Ww // 6, Hh // 6), interpolation=cv2.INTER_AREA))
half = cv2.resize(red, (Ww // 2, Hh // 2), interpolation=cv2.INTER_AREA)
sk = skeletonize(half > 0).astype(np.uint8)
# skeleton -> graph: nodes are pixels with 1 or >2 neighbours; walk the chains between them
K = np.ones((3, 3), np.uint8); K[1, 1] = 0
nb = cv2.filter2D(sk, -1, K, borderType=cv2.BORDER_CONSTANT) * sk
ys, xs = np.nonzero(sk); P = set(zip(ys.tolist(), xs.tolist()))
isnode = lambda p: nb[p] != 2
D8 = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
seen, lines = set(), []
nodes = [p for p in P if isnode(p)]
for a in nodes:
    for dy, dx in D8:
        b = (a[0] + dy, a[1] + dx)
        if b not in P or (a, b) in seen: continue
        chain = [a, b]; seen.add((a, b)); seen.add((b, a))
        while not isnode(chain[-1]):
            c = chain[-1]; nxt = None
            for ey, ex in D8:
                d = (c[0] + ey, c[1] + ex)
                if d in P and d != chain[-2] and (c, d) not in seen: nxt = d; break
            if nxt is None: break
            seen.add((c, nxt)); seen.add((nxt, c)); chain.append(nxt)
        lines.append(chain)
deg = {}
for L in lines:
    for e in (L[0], L[-1]): deg[e] = deg.get(e, 0) + 1
# prune short spurs (stage ticks, letters touching a road): a chain with a free end shorter than 25 half-px (~1 km)
kept = [L for L in lines if not (len(L) < 35 and (deg[L[0]] == 1 or deg[L[-1]] == 1))]
out_lines = []
for L in kept:
    if len(L) < 3: continue
    a = np.array([[x * 2 + 1, y * 2 + 1] for y, x in L], np.float32).reshape(-1, 1, 2)
    s_ = cv2.approxPolyDP(a, 1.5, False).reshape(-1, 2)
    out_lines.append(s_.tolist())
json.dump(out_lines, open(out + '.json', 'w'))
print(len(lines), 'chains,', len(kept), 'kept,', sum(len(l) for l in out_lines), 'vertices')
