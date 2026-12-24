# The car rides of 1929 along the roads as the Survey of Palestine drew them (1:20,000 sheets, 1928-47, georeferenced by Palestine Open Maps):
# the red main roads are picked out of the sheets, and each ride follows them, kept by the ride's old rough line (traced from the 1933 Motor Map).
#   python3 survey.py LEG ...   -> $S/atlas/rides/rr1930.LEG.json and a check picture in $S/names
import sys, os, json, math, subprocess, concurrent.futures as cf, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atlas as at, film as fm, prep_common as pc
from skimage.graph import MCP_Geometric
Z, O = 15, at.D + '/../pom/tiles/pal20k-1940s'
xy = lambda lo, la: (np.stack([(np.asarray(lo) + 180) / 360, (1 - np.arcsinh(np.tan(np.radians(la))) / np.pi) / 2], -1) * 2 ** Z * 256)
def ll(P): P = np.asarray(P, float) / (2 ** Z * 256); return np.stack([P[..., 0] * 360 - 180, np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * P[..., 1]))))], -1)
def tile(t):
    p = f'{O}/{Z}/{t[0]}_{t[1]}.jpg'; os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p):
        r = subprocess.run(['curl', '-s', '-m', '25', '-A', 'shetachim-map-build/1.0', '-o', p, '-w', '%{http_code}', f'https://palopenmaps.org/tiles/pal20k-1940s/{Z}/{t[0]}/{t[1]}.jpg'], capture_output=True, text=True)
        if r.stdout != '200': open(p, 'w').close()
    return cv2.imread(p) if os.path.getsize(p) else None
def road(I):
    """the red main roads of a piece of the sheets, 0-1: dark red, about 6 px wide; not the brown contours (1-2 px), not the built-up blocks"""
    I = I.astype(np.float32); b, g, r = I[..., 0], I[..., 1], I[..., 2]; red = ((r - g > 32) & (r - b > 34) & (g < 112) & (r < 205)).astype(np.uint8)
    red = cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); thin = cv2.morphologyEx(red, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    # (on the coast's sheets a thin red line between two black ones: dark and reddish at once, which the contours, pale red, and the black lines are not)
    q = cv2.GaussianBlur(I, (0, 0), 1.5); thin |= cv2.morphologyEx(((q[..., 2] < 172) & (q[..., 2] - q[..., 1] > 19) & (q[..., 2] - q[..., 0] > 22)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    blob = cv2.dilate(cv2.morphologyEx(red, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))), np.ones((9, 9), np.uint8)); m = thin.copy(); m[blob > 0] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8); ok = np.maximum(st[:, 2], st[:, 3]) >= 14; ok[0] = False
    return ok[lab], blob > 0
def trace(P, wide=900, via=()):
    """along the red roads from the first point of P to the last, never more than `wide` m from P (lon, lat); via: points it must go through"""
    q = xy(P[:, 0], P[:, 1]); mpp = 156543.03 * math.cos(math.radians(P[:, 1].mean())) / 2 ** Z; w = wide / mpp; x0, y0 = np.floor((q.min(0) - w) / 256).astype(int); x1, y1 = np.floor((q.max(0) + w) / 256).astype(int)
    G = np.zeros(((y1 - y0 + 1) * 256, (x1 - x0 + 1) * 256), np.uint8); o = np.array([x0, y0]) * 256; cv2.polylines(G, [np.round(q - o).astype(np.int32)], False, 1, int(2 * w))
    T = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if G[(y - y0) * 256:(y - y0 + 1) * 256, (x - x0) * 256:(x - x0 + 1) * 256].any()]; miss = 0; I = np.full((*G.shape, 3), 255, np.uint8)
    with cf.ThreadPoolExecutor(6) as ex:
        for t, i in zip(T, ex.map(tile, T)):
            if i is None: miss += 1
            else: I[(t[1] - y0) * 256:(t[1] - y0 + 1) * 256, (t[0] - x0) * 256:(t[0] - x0 + 1) * 256] = i
    m, blob = road(I); near = cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 3); mid = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 3)
    far = cv2.distanceTransform((1 - cv2.polylines(np.zeros_like(G), [np.round(q - o).astype(np.int32)], False, 1, 3)).astype(np.uint8), cv2.DIST_L2, 5) / w
    c = np.where(m, 1.6 - np.minimum(mid, 3) * .2, np.where(blob, 5, 6 + np.minimum(near, 20) * .35)) * (1 + .25 * far); c[G == 0] = -1
    S = [q[0], *[xy(*v) for v in via], q[-1]]; W = []
    for a, b in zip(S, S[1:]):
        a, b = [tuple(int(np.clip(round(v), 0, n - 1)) for v, n in zip((u - o)[::-1], G.shape)) for u in (a, b)]; M = MCP_Geometric(c); M.find_costs([a], [b]); W += M.traceback(b)[len(W) > 0:]
    W = np.array(W)[:, ::-1]; on = m[W[:, 1], W[:, 0]] | blob[W[:, 1], W[:, 0]] | (near[W[:, 1], W[:, 0]] < 4); k = np.ones(9) / 9; p = np.pad(W.astype(float), ((4, 4), (0, 0)), 'edge'); s = np.stack([np.convolve(p[:, i], k, 'valid') for i in (0, 1)], 1); s[0], s[-1] = W[0], W[-1]
    L = cv2.approxPolyDP((s * 8).astype(np.int32)[:, None], 5, False)[:, 0] / 8 + .5; gaps = []; j = 0
    while j < len(on):
        if not on[j]:
            e = j
            while e < len(on) and not on[e]: e += 1
            if (e - j) * mpp > 150: gaps.append((round((e - j) * mpp), tuple(np.round(ll(W[j] + o), 4).tolist())))
            j = e
        else: j += 1
    return ll(L + o), dict(km=round(len(W) * mpp / 1000 * 1.1, 1), on_red=round(float(on.mean()), 3), missing_tiles=miss, gaps=gaps), (I, s, o)
def km(a, b): return 111.2 * np.hypot((a[..., 0] - b[..., 0]) * np.cos(np.radians(b[..., 1])), a[..., 1] - b[..., 1])
def long(P, pic=None, piece=12, over=4, **k):
    """a long ride, in pieces that overlap: each goes on from a point well inside the one before"""
    s = np.r_[0, np.cumsum(km(P[1:], P[:-1]))]; at_ = lambda u: np.array([np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])]); u = 0; here = P[0]; out = [P[0]]; R = []; n = 0
    while True:
        e = min(s[-1], u + piece + over); last = e >= s[-1] - 1e-6; m = (s > u) & (s < e); Q = np.vstack([here, P[m], at_(e)]); L, i, (I, w, o) = trace(Q, **k); R.append(i)
        if pic: h = I.copy(); cv2.polylines(h, [np.round(w * 8).astype(np.int32)], False, (255, 60, 0), 5, cv2.LINE_AA, 3); f = min(1, 1600 / max(h.shape)); cv2.imwrite(f'{pic}_{n}.jpg', cv2.resize(h, None, fx=f, fy=f, interpolation=3))
        n += 1
        if last: out += list(L[1:]); break
        d = km(L, at_(u + piece)); j = max(1, int(np.argmin(d))); out += list(L[1:j + 1]); here = L[j]; u += piece
    return np.array(out), dict(km=round(float(km(np.array(out)[1:], np.array(out)[:-1]).sum()), 1), on_red=[i['on_red'] for i in R], missing=sum(i['missing_tiles'] for i in R), gaps=[g for i in R for g in i['gaps']])
# where the old rough line is too far off to lead: the road read off the sheets by eye (from here the ride keeps within 250 m of these points)
GUIDE = {8: [(35.4848, 32.788), (35.4943, 32.7853), (35.5063, 32.7877), (35.5166, 32.7909), (35.5188, 32.7992), (35.526, 32.7956), (35.5278, 32.7978), (35.5316, 32.7963), (35.5316, 32.7934), (35.5394, 32.7906), (35.5415, 32.7902), (35.5402, 32.7963), (35.5359, 32.801), (35.5295, 32.8046), (35.5265, 32.8075), (35.5222, 32.8115), (35.5196, 32.818), (35.5162, 32.8234), (35.5115, 32.8274), (35.5099, 32.8364), (35.5153, 32.8447), (35.5243, 32.857), (35.5306, 32.8667), (35.5329, 32.8706), (35.5398, 32.8713), (35.5436, 32.876), (35.5498, 32.8806), (35.547, 32.8794), (35.5492, 32.8834), (35.547, 32.8864), (35.5535, 32.8891), (35.55, 32.8913), (35.541, 32.9007), (35.541, 32.9034), (35.5498, 32.9068), (35.544, 32.9137), (35.5434, 32.9303), (35.544, 32.9364), (35.547, 32.944), (35.5436, 32.9512), (35.5423, 32.9592), (35.5454, 32.9641), (35.5398, 32.9689), (35.5376, 32.9671), (35.5346, 32.9577), (35.5235, 32.9516), (35.5205, 32.9588), (35.5196, 32.9561), (35.5097, 32.9621), (35.5089, 32.9707), (35.5016, 32.9713), (35.4965, 32.967)]}
def guided(k, L, pic=None):
    """the ride L as far as the guide's start, then along the guide, each short piece by itself so no hairpin is cut"""
    G = np.array(GUIDE[k]); i = int(np.argmin(km(L, G[0]))); o = [L[:i + 1]]; on = []; here = L[i]
    for a in range(0, len(G) - 1, 3):
        q = G[a:a + 4]; Q = np.vstack([here, q[1:]]); R, inf, (I, w, f) = trace(Q, 250, via=q[1:-1]); on.append(inf['on_red']); o.append(R[1:]); here = R[-1]
    return np.concatenate(o), on
if __name__ == '__main__':
    from pyproj import Transformer; J = at.D + '/../jw/design/'; C = json.load(open(J + 'out/rr1930_clip.json')); F = {q['name']: q for q in json.load(open(J + 'frames.json'))}[C['canvas']]; T = Transformer.from_crs(F['proj'], 'EPSG:4326', always_xy=True); x0, y0 = Transformer.from_crs('EPSG:4326', F['proj'], always_xy=True).transform(*F['center'])
    P = np.array(C['path'], float); P = np.stack(T.transform((P[:, 0] - F.get('W', 1920) / 2) / F['k'] * 1000 + x0, y0 - (P[:, 1] - F.get('H', 1080) / 2) / F['k'] * 1000), 1); pd = np.array(C['pathd']); OUT = at.D + '/rides'
    for a in sys.argv[1:]:
        g = C['legs'][int(a.lstrip('='))]   # (=LEG: its line as it is, only the guided part made again)
        m = (pd >= g['d0'] - 1e-6) & (pd <= g['d1'] + 1e-6); L, i = (np.array(json.load(open(f'{OUT}/rr1930.{a[1:]}.json'))), 'kept') if a[0] == '=' else long(P[m], at.D + f'/../names/sv{a}')
        a = a.lstrip('=')
        if int(a) in GUIDE: L, on = guided(int(a), L); print('guide', on)
        json.dump(np.round(L, 6).tolist(), open(f'{OUT}/rr1930.{a}.json', 'w')); print(a, i, len(L), flush=True)
