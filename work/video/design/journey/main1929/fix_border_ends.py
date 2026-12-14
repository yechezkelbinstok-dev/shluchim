# Borders that reach the sea, drawn all the way to the coast. merge_borders.py takes the 1929 border set's own coasts out by
# cutting every line 0.06 deg (6.7 km) back from the real coast, so a border that runs into the sea stopped short of it: at
# the zoom the camera keeps over Eretz Yisroel the Egypt border ended well inland of Rafah, and where the set's coast there is
# off the real one it left a small T (two short stubs, pieces of the set's own coast) at its end (the owner, Dec 14). Here, on
# each built map: such a T's two stubs go, and every loose end near the sea is carried on, the way it was going, to the coast
# of the map as drawn (its water mask), never more than MAXD deg.
#   python3 -I fix_border_ends.py m1929 m1929eu m1929me m1929il m1929dan m1930us      (in the work folder's design/)
import json, sys, numpy as np, cv2
from pyproj import Transformer
MAXD = 0.12          # the longest a border is carried on to reach the coast, deg (the cut is 0.06 from the real coast)
NEAR = 0.075         # a loose end this near the sea (deg) was cut back from the coast
STUB = 0.08          # a T's arms no longer than this (deg) are pieces of the set's own coast
SP = {s['name']: s for s in json.load(open('frames.json'))}
for n in sys.argv[1:]:
    s = SP[n]; T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); I = Transformer.from_crs(s['proj'], 'EPSG:4326', always_xy=True)
    xc, yc = T.transform(*s['center']); k = s['k'] / 1000; W, H = s.get('W', 1920), s.get('H', 1080)
    def ll(x, y): return I.transform((x - W / 2) / k + xc, yc - (y - H / 2) / k)
    def px(lo, la): x, y = T.transform(lo, la); return W / 2 + (x - xc) * k, H / 2 - (y - yc) * k
    def degpx(x, y):                                     # map px per degree of latitude here
        lo, la = ll(x, y); a = np.array(px(lo, la)); b = np.array(px(lo, la + 0.01)); return float(np.hypot(*(b - a))) / 0.01
    wa = cv2.imread(f'out/{n}_wateralpha.png', cv2.IMREAD_UNCHANGED)
    sea = wa[..., 3] > 127 if wa is not None else None
    if sea is None or not sea.any(): print(n, 'no sea on this map'); continue
    dsea = cv2.distanceTransform((~sea).astype(np.uint8), cv2.DIST_L2, 5)     # px to the nearest sea
    def wet(x, y): xi, yi = int(round(x)), int(round(y)); return 0 <= xi < W and 0 <= yi < H and bool(sea[yi, xi])
    def dist_sea(x, y): xi, yi = min(W - 1, max(0, int(round(x)))), min(H - 1, max(0, int(round(y)))); return float(dsea[yi, xi])
    F = json.load(open(f'out/{n}.json')); L = [list(map(tuple, l)) for l in F['borders']]
    key = lambda p: (round(p[0], 1), round(p[1], 1))
    def graph():
        G = {}
        for i, l in enumerate(L):
            if l is None or len(l) < 2: continue
            G.setdefault(key(l[0]), []).append((i, 0)); G.setdefault(key(l[-1]), []).append((i, -1))
        return G
    def arm(G, node, i, end):
        """follow a chain from node out along line i (leaving at its `end`) until a node that is not a plain joint"""
        lines, length = [], 0.0
        while True:
            l = L[i]; lines.append(i); length += sum(np.hypot(l[j + 1][0] - l[j][0], l[j + 1][1] - l[j][1]) for j in range(len(l) - 1))
            far = key(l[-1] if end == 0 else l[0]); nb = [e for e in G.get(far, []) if e[0] != i]
            if len(G.get(far, [])) != 2 or not nb: return lines, length, far
            i, e2 = nb[0]; end = e2
    edge = lambda p: p[0] < 3 or p[1] < 3 or p[0] > W - 3 or p[1] > H - 3
    # 1. a T near the sea with two short arms ending loose: the arms go
    G = graph(); gone = []
    for node, es in G.items():
        if len(es) != 3: continue
        dp = degpx(*node); arms = [arm(G, node, i, e) for i, e in es]
        short = [a for a in arms if a[1] < STUB * dp and len(G.get(a[2], [])) == 1 and not edge(a[2]) and dist_sea(*a[2]) < NEAR * dp]
        if len(short) == 2 and dist_sea(*node) < 2 * NEAR * dp:
            for a in short:
                for i in a[0]: L[i] = None
            gone.append(node)
    # 2. every loose end near the sea, carried on to the coast the way the line was going
    G = graph(); ext = []
    for node, es in G.items():
        if len(es) != 1 or edge(node): continue
        dp = degpx(*node); tee = node in gone            # (a T's last arm: its end is where the set's coast was, further in)
        if dist_sea(*node) > (2 * NEAR if tee else NEAR) * dp: continue
        i, e = es[0]; l = L[i]; p = np.array(l[e], float)
        # the way it was going: from a point about 0.02 deg back along the line (through its joints)
        back, q, ii, ee, acc = 0.02 * dp, p, i, e, 0.0
        while True:
            ll_ = L[ii]; seq = ll_[::-1] if ee == -1 else ll_; j = 1
            while j < len(seq) and acc < back: acc += float(np.hypot(seq[j][0] - seq[j - 1][0], seq[j][1] - seq[j - 1][1])); q = np.array(seq[j], float); j += 1
            if acc >= back: break
            far = key(seq[-1]); nb = [x for x in G.get(far, []) if x[0] != ii]
            if len(G.get(far, [])) != 2 or not nb: break
            ii, ee = nb[0]
        d = p - q; nd = float(np.hypot(*d))
        if nd < 1e-6: continue
        d /= nd; hit = None
        for t in np.arange(0.5, (1.4 if tee else 1) * MAXD * dp, 0.5):
            x, y = p + d * t
            if wet(x, y): hit = (round(float(x), 1), round(float(y), 1)); break
        if hit is None: print(f'  {n}: loose end at {ll(*p)[0]:.3f},{ll(*p)[1]:.3f} does not reach the sea that way; left'); continue
        if e == -1: l.append(hit)
        else: l.insert(0, hit)
        ext.append((ll(*p), float(np.hypot(hit[0] - p[0], hit[1] - p[1])) / dp))
    F['borders'] = [[list(p) for p in l] for l in L if l is not None]
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
    print(n, f'{len(gone)} T end(s) cleared', ' '.join(f'{ll(*g)[0]:.3f},{ll(*g)[1]:.3f}' for g in gone), f'| {len(ext)} border(s) carried to the coast:',
          ', '.join(f'{a[0]:.2f},{a[1]:.2f} +{dd:.3f}' for a, dd in ext))
