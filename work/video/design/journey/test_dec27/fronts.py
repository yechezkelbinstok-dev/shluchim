# The fronts of the wars, as one smooth field each: for every spot, the day the army reached it and the day it left. The front on any moment is that field's
# level line, so it moves on in one piece, never jumps, never leaves a knob, and starts at the border. The armies' columns lead along their real roads.
#   python3 fronts.py 1812          -> $S/atlas/fronts/1812.npz (T_in, T_out, what limits them) and a check picture in $S/names
import sys, os, json, math, datetime, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atlas as at, prep_common as pc, countries as co
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
OUT = f'{at.D}/fronts'; ST = 2.0                                       # km a cell
day = lambda s: (datetime.datetime.fromisoformat(s if 'T' in s else s + 'T12:00') - datetime.datetime(1970, 1, 1)).total_seconds() / 86400
class Grid:
    def __init__(s, w, so, e, n, area):
        X, Y = pc.ll2(np.r_[np.linspace(w, e, 60), np.linspace(w, e, 60), np.full(60, w), np.full(60, e)], np.r_[np.full(60, so), np.full(60, n), np.linspace(so, n, 60), np.linspace(so, n, 60)], area); s.area = area
        s.x0, s.y0 = X.min(), Y.min(); s.W, s.H = int((X.max() - X.min()) / ST) + 1, int((Y.max() - Y.min()) / ST) + 1
    def px(s, P): P = np.asarray(P, float); x, y = pc.ll2(P[:, 0], P[:, 1], s.area); return np.stack([(x - s.x0) / ST, (y - s.y0) / ST], 1)
    def fill(s, P): m = np.zeros((s.H, s.W), np.uint8); cv2.fillPoly(m, [np.round(s.px(P) * 16).astype(np.int32)], 1, cv2.LINE_8, 4); return m > 0
def smin(a, b, k): m = np.minimum(a, b); return m - k * np.log1p(np.exp(-np.abs(a - b) / k))
def smax(a, b, k): return -smin(-a, -b, k)
def chaikin(p, n):
    p = np.asarray(p, float)
    for _ in range(n): q = np.empty((2 * len(p) - 2, 2)); q[::2] = .75 * p[:-1] + .25 * p[1:]; q[1::2] = .25 * p[:-1] + .75 * p[1:]; p = np.vstack([p[:1], q, p[-1:]])
    return p
def spread(T):                                                         # (a field carried on past where it is known, from the nearest known spot)
    bad = ~np.isfinite(T); i = edt(bad, return_distances=False, return_indices=True); return T[tuple(i)]
def between(K, seed=None):
    """K: [(day, mask)], each holding the one before it -> the day each spot is taken, even between one shape and the next"""
    T = np.full(K[0][1].shape, np.inf); T[K[0][1]] = K[0][0]
    for (t0, A), (t1, B) in zip(K, K[1:]):
        g = B & ~A
        if not g.any(): continue
        a = edt(~A) if A.any() else edt(~seed); b = edt(B); u = a / np.maximum(a + b, 1e-6); T = np.where(g & ~np.isfinite(T), t0 + u * (t1 - t0), T)
    return T
def column(G, P, D, W, lag, back=False):
    """along the road P (cells) reached on the days D at its points: the day each spot beside it is taken, the sides after the head (or, going back, before the tail); W: half width in km"""
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; k = np.arange(0, s[-1] + 1, 1.0); Q = np.stack([np.interp(k, s, P[:, i]) for i in (0, 1)], 1); d = np.interp(k, s, D); w = np.interp(k, s, W) / ST; n = 25; d = np.convolve(np.pad(d, n, 'edge'), np.hanning(2 * n + 1) / np.hanning(2 * n + 1).sum(), 'valid') if len(d) > 60 else d
    T = np.full((G.H, G.W), -np.inf if back else np.inf)
    for (x, y), t, r in zip(Q, d, w):
        a, b, c, e = max(0, int(x - r)), min(G.W, int(x + r) + 2), max(0, int(y - r)), min(G.H, int(y + r) + 2)
        if a >= b or c >= e: continue
        u = ((np.arange(a, b) - x) ** 2 + ((np.arange(c, e) - y) ** 2)[:, None]) / r ** 2; L = np.where(u < .995, lag * u / np.maximum(1 - u, .005), np.inf); v = T[c:e, a:b]
        T[c:e, a:b] = np.maximum(v, t - L) if back else np.minimum(v, t + L)
    return T
import numba as nb, heapq
@nb.njit(cache=True)
def _march(T, src, v, st):
    H, W = T.shape; o = np.full((H, W), np.inf); done = np.zeros((H, W), np.bool_); q = [(0.0, 0, 0)]; q.clear()
    for y in range(H):
        for x in range(W):
            if src[y, x]: o[y, x] = T[y, x]; heapq.heappush(q, (o[y, x], y, x))
    while len(q):
        t, y, x = heapq.heappop(q)
        if done[y, x]: continue
        done[y, x] = True
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                a, b = y + dy, x + dx
                if (dy or dx) and 0 <= a < H and 0 <= b < W and not done[a, b] and np.isfinite(T[a, b]):
                    n = max(T[a, b], t + st * (dy * dy + dx * dx) ** .5 / v[a, b])
                    if n < o[a, b]: o[a, b] = n; heapq.heappush(q, (n, a, b))
    return o
def march(T, src, v):
    """the days T made into one advance out of src: no spot is taken before the line has come to it over land, and the line does no more than v km a day
    (a patch ahead of the line, or a strip that goes all at once, was what jumped; the owner, notes 199, 244, 245). With T and v of the time run backwards: no hole is left behind but at src"""
    return _march(np.asarray(T, float), np.asarray(src, bool), np.array(np.broadcast_to(np.asarray(v, float), np.shape(T))), ST)      # (v: one number, or one for each spot)
def close(T, ends, v):
    """the same from the other side: what is not yet taken always shrinks towards the places where it ends (ends: mask), at no more than v km a day"""
    return -march(-T, ends, v)
def years1812():
    import rail
    G = Grid(20, 51.3, 39.5, 58.3, 'east'); H = json.load(open('/home/user/shetachim/work/history/held_1812.json'))['keys']; sys.path.insert(0, at.D + '/../jw/design'); cw = os.getcwd(); os.chdir(at.D + '/../jw/design'); import front; aug = list(front.line([d for d in front.DEFS if d['held'] == 'Held by France'][0]).coords); os.chdir(cw); sys.path.pop(0)
    N = {}
    for d, k in H:                                                      # the land held, from known positions (held_1812.json): west of each edge
        if 'same' in k: N[d] = N[k['same']]; continue
        if 'tiny' in k: N[d] = G.fill(np.array([(17.0, k['tiny'][0][1])] + k['tiny'] + [(17.0, k['tiny'][-1][1])])) if k['tiny'] else np.zeros((G.H, G.W), bool); continue
        e = chaikin(aug if isinstance(k['edge'], str) else k['edge'], 4); N[d] = G.fill(np.vstack([[(12, 58.8), (e[0][0], 58.8)], e, [(19, e[-1][1]), (19, 45), (12, 45)]]))
    IN = [(day('1812-06-23T21:00'), N['1812-06-23'])]; OFF = []
    for d, _ in H[1:]:
        if d <= '1812-08-18': IN.append((day(d), IN[-1][1] | (N[d] if d > '1812-08-13' else edt(N[d]) > 7 / ST)))   # (7 km short of the edge until he is out of Liadi: the smoothing carries it on a little)
    seed = np.zeros((G.H, G.W), bool); x, y = G.px([(23.94, 54.885)])[0].astype(int); seed[y, x] = True; LIM = IN[-1][1]
    Tin = between(IN, seed); Tin = gf(spread(Tin), 9 / ST)
    B = [(day(d if d != '1812-10-19' else '1812-10-20'), N[d] & LIM) for d, _ in H if d >= '1812-10-19']
    for i in range(len(B) - 2, -1, -1): B[i] = (B[i][0], B[i][1] | B[i + 1][1])
    Tout = -between([(-t, m) for t, m in B[::-1]], seed); Tout = gf(spread(np.where(LIM, Tout, np.inf)), 14 / ST)
    inside = gf(np.where(LIM, edt(LIM), -edt(~LIM)) * ST, 10 / ST)
    R = rail.Rail(at.D + '/../gare', '1812-06-01', (19, 51, 40, 59)); C = json.load(open(at.D + '/../jw/design/out/alter_rebbe_clip.json')); import film; film.at.Atlas = lambda a: None; film.Film.plan = lambda s: None; film.FRONTS = {}; F = film.Film('alter_rebbe'); g = C['legs']
    his = F.path[(F.pd >= g[18]['d0'] - 1e-6) & (F.pd <= g[23]['d1'])]; lo, la = pc.tr('east')[1].transform(his[:, 0] * 1000, -his[:, 1] * 1000); his = np.stack([lo, la], 1); msk = int(np.argmin(rail.km(his, np.array([37.62, 55.75])))); his = his[:msk + 1]
    road = lambda *q: np.concatenate([R.ride([a, b])[0] for a, b in zip(q, q[1:])])
    def dated(P, K): i = [int(np.argmin(rail.km(P, np.array(q[:2])))) for q in K]; s = np.r_[0, np.cumsum(rail.km(P[1:], P[:-1]))]; return s, i
    Vi, Ko, Mi, Bo, Mo, Or = (25.28, 54.687), (23.9, 54.89), (27.56, 53.9), (28.5, 54.23), (30.34, 53.9), (30.42, 54.51); Be, Vt, Gl, Sm = (29.46, 55.05), (30.2, 55.19), (27.69, 55.14), (32.05, 54.78)
    COLS = [([Ko, Vi, Gl, Be, Vt], [(*Ko, '1812-06-23T22:00'), (*Vi, '1812-06-28'), (*Gl, '1812-07-17'), (*Be, '1812-07-24'), (*Vt, '1812-07-28')]), ([Vi, Mi, Bo, Or], [(*Vi, '1812-06-28'), (*Mi, '1812-07-08'), (*Bo, '1812-07-13'), (*Or, '1812-07-21')]), ([Bo, Mo], [(*Bo, '1812-07-13'), (*Mo, '1812-07-20')])]
    Tc = np.full_like(Tin, np.inf); lines = []
    for st, K in COLS:
        P = road(*st); s, i = dated(P, K); lines.append(P); Tc = np.minimum(Tc, column(G, G.px(P), np.interp(s, s[i], [day(k[2]) for k in K]), np.interp(s[-1] - s, [0, 90], [13., 46.]), 3.0))   # (narrow at its head, so it does not reach past the town it took)
    # the road to Moscow: the very road he fled by
    P = np.concatenate([road(Or, tuple(his[0])), his]); GO = [(*Or, '1812-07-26'), (31.0, 54.6, '1812-08-12'), (31.2, 54.6, '1812-08-13T18:00'), (31.43, 54.56, '1812-08-14T16:00'), (*Sm, '1812-08-17T18:00'), (33.3, 54.91, '1812-08-25'), (34.3, 55.21, '1812-08-29'), (35.0, 55.55, '1812-09-01'), (35.82, 55.52, '1812-09-06'), (36.03, 55.5, '1812-09-09'), (37.62, 55.75, '1812-09-14')]
    BACK = [(37.62, 55.75, '1812-10-19T18:00'), (36.03, 55.5, '1812-10-29'), (35.82, 55.52, '1812-10-30'), (35.0, 55.55, '1812-11-01'), (34.3, 55.21, '1812-11-03'), (33.3, 54.91, '1812-11-07'), (*Sm, '1812-11-15'), (31.43, 54.56, '1812-11-18'), (31.2, 54.6, '1812-11-19'), (*Or, '1812-11-21')]
    s, i = dated(P, GO); w = np.interp(s, s[[i[0], i[2], i[4], i[5], i[6], i[7], i[9], i[10] - 1 - np.searchsorted((s[-1] - s)[::-1], 18), i[10]]], [13, 24, 38, 32, 24, 18, 15, 13, 24]); Tm = column(G, G.px(P), np.interp(s, s[i], [day(k[2]) for k in GO]), w, 5.5)
    _, j = dated(P, BACK[::-1]); Tb = column(G, G.px(P), np.interp(s, s[j], [day(k[2]) for k in BACK[::-1]]), np.minimum(w, 24), 5.0, True); lines.append(P)
    return G, dict(Tin=Tin, Tout=Tout, inside=inside, Tc=Tc, Tm=Tm, Tb=Tb), lines
# the Estonian islands and Ruhnu: held by neither army in 1812 or 1915
ISLES = [(20.5, 57.86), (22.0, 57.835), (22.7, 57.87), (22.95, 57.70), (23.55, 57.72), (23.5, 58.2), (23.44, 58.58), (23.42, 58.9), (23.3, 59.6), (20.5, 59.6)]
def held1812(Z, t):
    """how far inside the land held at a time (days; above 0: held)"""
    if 'on' in Z: return np.minimum(gf(np.clip(smin(smin(t - Z['on'], Z['off'] - t, .5), np.clip(Z['ever'] / 6, -40, 40), .5), -6, 6), 5 / ST), np.clip(Z['isles'] / 3, -6, 6))
    big = lambda T, v: np.where(np.isfinite(T), T, v); lim = np.clip(Z['inside'] / 6, -40, 40); a = smax(t - Z['Tin'] - 1.3, np.clip(t - big(Z['Tc'], 1e6), -60, 60), .5)
    a = smin(a, lim, .6); a = smin(a, Z['Tout'] - t, .6); m = np.clip(t - big(Z['Tm'], 1e6), -60, 60); m = smin(m, np.clip(big(Z['Tb'], -1e6) - t, -60, 60), .5); return np.minimum(gf(np.clip(smax(a, m, .8), -6, 6), 7 / ST), np.clip(Z['isles'] / 3, -6, 6))

def one1812(Z, a, b, RU, v=30.):
    """the whole of it as one advance and one going back, out of the border and into it again, never faster than v km a day: the head of a column, once it had its town, opened out ahead of the line (the jump to Moscow, note 199)"""
    H, W = Z['Tin'].shape; on = np.full((H, W), np.inf); off = np.full((H, W), -np.inf)
    for q in np.arange(a, b, .25): m = held1812(Z, q) > 0; on[m & ~np.isfinite(on)] = q; off[m] = q
    e = np.isfinite(on); n, l, st, _ = cv2.connectedComponentsWithStats(e.astype(np.uint8)); e = l == 1 + np.argmax(st[1:, 4]); on = march(np.where(e, on, np.inf), e & (~RU | (on <= on[e].min() + .3)), v); x = -np.where(e, off, -np.inf); off = -march(x, e & (off >= off[e].max() - .3), v)
    return dict(on=gf(spread(on), 5 / ST), off=gf(spread(np.where(np.isfinite(off), off, np.inf)), 5 / ST), ever=gf(sd(e), 5 / ST), isles=Z['isles'])
def rings(phi, G, up=2):
    """the land where phi > 0, as smooth outlines in the map's km"""
    from skimage.measure import find_contours
    q = np.pad(phi, 1, constant_values=-9.); return [np.stack([(c[:, 1] - 1) * ST + G.x0, (c[:, 0] - 1) * ST + G.y0], 1) for c in find_contours(q, 0.0) if len(c) > 12 and abs(np.dot(c[:-1, 0], c[1:, 1]) - np.dot(c[:-1, 1], c[1:, 0])) / 2 * ST * ST > 350]   # (no pinholes)
def zone(G, name, frame):
    """the owner film's day-by-day maps (zones*.bin, made for the old map) on this grid: who holds each spot on the first day, who after, and the day it changes"""
    D = at.D + '/../jw/design/'; from pyproj import Transformer; S = {s['name']: s for s in json.load(open(D + 'frames.json'))}[frame]; z = json.load(open(D + f'out/{name}.json')); b = open(D + f'out/{name}.bin', 'rb').read(); W, H, R, last = np.frombuffer(b, np.int32, 4); n = int(W) * int(H); R = R / 1000
    s0 = np.frombuffer(b, np.uint8, n, 16).reshape(H, W); t = np.frombuffer(b, np.uint16, 3 * n, 16 + n).reshape(3, H, W); v = np.frombuffer(b, np.uint8, 3 * n, 16 + 7 * n).reshape(3, H, W)
    xx, yy = np.meshgrid(np.arange(G.W) * ST + G.x0, np.arange(G.H) * ST + G.y0); lo, la = pc.tr(G.area)[1].transform(xx * 1000, -yy * 1000); T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000; x, y = T.transform(lo, la); off = z.get('off', [0, 0])
    X = np.round((S['W'] / 2 + (x - xc) * k - off[0]) * R).astype(int); Y = np.round((S['H'] / 2 - (y - yc) * k - off[1]) * R).astype(int); ok = (X >= 0) & (X < W) & (Y >= 0) & (Y < H); X, Y = X.clip(0, W - 1), Y.clip(0, H - 1); d0 = day(z['day0']) - .5
    g = lambda a, o: np.where(ok, a[Y, X], o); return g(s0, 255), [(np.where(g(t[i], 0) > 0, d0 + g(t[i], 0) / 100., np.inf), g(v[i], 255)) for i in range(3)], ok
def land(G, day_, *names):
    names = [q for n in names for q in ((n,) if isinstance(n, str) else n)]                                              # countries of a day as a mask
    import pickle; D = f'{at.D}/{G.area}/states/'; n = next(k for a, b, k in json.load(open(D + 'states.json')) if a <= day_ < b); o = pickle.load(open(D + n + '.pkl', 'rb'))['fills'][{'east': 2.6, 'west': 3.2}[G.area]]; m = np.zeros((G.H, G.W), np.uint8)
    for k, g in o:
        if k in names:
            for p in g:
                for r in ([p] if not isinstance(p[0][0], (list, tuple, np.ndarray)) else p[:1]): cv2.fillPoly(m, [np.round((np.asarray(r, float)[:, :2] - (G.x0, G.y0)) / ST * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
    return m > 0
def smooth(T, r, M=None):                                              # a field of days, evened out over r km; never-taken land pushes its edge the way a wall does
    return gf(spread(T), r / ST)
def whole(m, r):                                                       # a held area without its slivers and stray bits (thinner than 2r km)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r / ST) + 1,) * 2); q = cv2.morphologyEx(np.pad(m.astype(np.uint8), 40, 'edge'), cv2.MORPH_OPEN, k)[40:-40, 40:-40]; _, l, st, _ = cv2.connectedComponentsWithStats(q); big = np.r_[False, st[1:, 4] * ST * ST > 6000]; l = big[l]; return m & (edt(~l) * ST < 1.2 * r)
EMPIRE = ('Russian Empire', 'Kingdom of Poland')
def years1915():
    G = Grid(17, 46.5, 30.5, 58.8, 'east'); TR = {f['properties']['date']: f['geometry'] for f in json.load(open(at.D + '/../jw/film/front_1915_days.geojson'))['features']}
    def trace(d):
        g = TR[min(TR, key=lambda k: abs(day(k) - day(d)))]; m = np.zeros((G.H, G.W), np.uint8)
        for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]): cv2.fillPoly(m, [np.round(G.px(r) * 16).astype(np.int32) for r in p], 1, cv2.LINE_8, 4)
        return gf(m.astype(float), 8 / ST) > .5
    RU, AH, DE = (land(G, '1914-08-01', n) for n in (EMPIRE, 'Austria', 'Germany')); s0, ch, ok = zone(G, 'zones1915', 'w1915'); T1, v1 = ch[0]; tip = G.fill([(21, 57.3), (21, 57.95), (22.9, 57.9), (23.25, 57.2)]) & RU & ~((s0 == 1) | (s0 == 2)) & ~(np.isfinite(T1)); v1 = np.where(tip, 1, v1); T1 = np.where(tip, day('1915-07-19'), T1); own = np.where(np.isfinite(T1), v1, s0); FIN = (own == 1) | (own == 2)
    out = ~RU & ~AH & ~DE; W0 = whole(trace('1915-04-26') & RU, 14);  H0 = (s0 == 1) | (s0 == 2); T1 = np.where(H0, day('1915-07-10'), T1); H0 = whole(H0, 12); near = edt(~(DE | AH)) * ST
    E = DE | AH; NO = np.arange(G.H)[:, None] < G.px([(22.5, 55.2)])[0, 1]; T = between([(day('1914-08-03'), E), (day('1914-12-18'), E | W0), (day('1915-04-28'), E | W0), (day('1915-05-14'), E | W0 | (H0 & NO)), (day('1915-07-09'), E | W0 | H0)]); T = np.where(np.isfinite(T), T, np.where(FIN, T1, np.inf)); T = np.where((FIN | W0) & RU, T, np.inf)
    lim = np.where(FIN | W0, 1, np.where(RU & (own == 0), -1, 0)); a, b = edt(lim != 1), edt(lim != -1); inside = gf((b - a) * ST, 7 / ST)               # (past the borders the front runs on, so it always meets them)
    A = own == 2; B = own == 1; part = gf((edt(~B) - edt(~A)) * ST, 7 / ST)                                                          # above 0: Austria's part
    # Galicia: the Russians in it from August 1914, pushed out from May 1915
    G0 = AH & ~trace('1915-04-26'); G0 = (gf(G0.astype(float), 6 / ST) > .5).astype(np.uint8); _, q, st, _ = cv2.connectedComponentsWithStats(G0); G0 = q == 1 + np.argmax(st[1:, 4]); dr = edt(~RU) * ST; Ri = between([(day('1914-08-20'), G0 & (dr < 4)), (day('1914-09-05'), G0 & (dr < 115)), (day('1914-11-28'), G0)], RU)
    K = [(day(d), AH & ~trace(d)) for d in ('1915-05-01', '1915-05-12', '1915-05-22', '1915-06-04', '1915-06-14', '1915-06-22', '1915-07-01', '1915-08-26', '1915-09-10', '1915-10-06')]
    for i in range(len(K) - 2, -1, -1): K[i] = (K[i][0], K[i][1] | K[i + 1][1])
    Ro = -between([(-t, m) for t, m in K[::-1]], RU); Ro = np.where(K[-1][1], day('1918-02-19'), Ro); q = np.where(G0 & np.isfinite(Ro), np.minimum(Ro, day('1915-10-02')), np.inf); T = np.where((edt(~G0) * ST < 34) & np.isfinite(T), np.maximum(T, gf(spread(q), 6 / ST) + 1.5), T); ing = gf(np.where(G0, 1, np.where(AH, -1, 0)).astype(float), 8 / ST); a, b = edt(~G0), edt(~(AH & ~G0)); ing = gf((b - a) * ST, 8 / ST)
    T = march(np.where(np.isfinite(T), T, 1e9), DE | AH, 38.); T = np.where(T > 1e8, np.inf, T)      # (one line, never a patch or a strip at once: by Riga it went 17 px in a frame)
    return G, dict(Tin=smooth(T, 9), inside=inside, part=part, Rin=smooth(Ri, 9), Rout=smooth(np.where(np.isfinite(Ro), Ro, np.inf), 9), ing=ing), []
def held1915(Z, t):
    lim = np.clip(Z['inside'] / 5, -60, 60); c = np.minimum(gf(np.clip(smin(t - Z['Tin'], lim, .8), -8, 8), 5 / ST), np.clip(Z['isles'] / 3, -8, 8)); r = gf(np.clip(smin(smin(t - Z['Rin'], Z['Rout'] - t, .8), np.clip(Z['ing'] / 5, -60, 60), .8), -8, 8), 5 / ST)
    return [(c, 'Germany', EMPIRE), (r, 'Russia', 'Austria')]          # (what Germany's army and Austria's held of Russia: one land; the owner, notes 216, 217)
def sd(m): return (edt(m) - edt(~m)) * ST                              # km inside (above 0) or outside a shape
def line1939(PL, SU, OLD):
    """how far inside the Soviets' part of Poland; over the old border it runs on (it turned round on it, and bits of that edge stood there as a broken line when the border itself was gone)"""
    d = sd((SU & PL) | OLD); i = edt(~(PL | OLD), return_distances=False, return_indices=True); return d[tuple(i)]
VARM = float(os.environ.get('VARM', 70))
def years1939():
    G = Grid(13.8, 47.6, 29.2, 56.2, 'west'); PL = land(G, '1939-08-30', 'Poland'); SU = land(G, '1939-10-07', 'Soviet') | (PL & land(G, '1939-10-07', 'Lithuania'));   # (Vilna and the land round it: taken by the Soviets on 18-19 September, given to Lithuania in October)
    s0, ch, ok = zone(G, 'zones1939_d', 'w1939pl'); end = day('1939-10-05T12:00'); g = lambda v: np.isin(v, (1, 3, 6)); r = lambda v: np.isin(v, (2, 4, 5))
    T = np.full(PL.shape, np.inf); Si = T.copy(); So = T.copy(); cur = s0
    for t, v in ch:
        t = np.where(np.isfinite(t), np.minimum(t, end - .3), np.inf); f = np.isfinite(t) & (v != 255) & (v != cur); T = np.where(f & (g(v) | r(v)), np.minimum(T, t), T); Si = np.where(f & r(v), np.minimum(Si, t), Si); So = np.where(f & r(cur) & ~r(v), t, np.where(f & r(v), np.inf, So)); cur = np.where(f, v, cur)
    i = edt(~(PL & np.isfinite(T)), return_distances=False, return_indices=True); i = tuple(np.where(np.isfinite(T), np.indices(T.shape)[k], i[k]) for k in (0, 1)); T, Si, So = T[i], Si[i], So[i]   # (spots the old map did not cover: as the nearest that it did)
    miss = PL & SU & ~np.isfinite(Si) & (edt(~(np.isfinite(Si) & SU & PL)) * ST < 60) & (edt(~(PL & ~SU)) * ST > 25); j = edt(~(PL & np.isfinite(Si)), return_distances=False, return_indices=True); Si = np.where(miss, Si[tuple(j)], Si); T = np.where(miss, np.minimum(T, Si), T)
    w = day('1939-09-22'); T = np.where(~SU & np.isfinite(T) & (T > w), w + (T - w) * .42, T)          # (the last pocket, by Kotsk until 5 October, was a hole in the picture for days: it closes with the rest)
    sv = G.fill([(22.3, 53.72), (22.3, 54.6), (23.9, 54.6), (23.9, 53.72)]) & np.isfinite(Si); T = np.where(sv, np.maximum(T, Si - .2), T)      # (the corner by Suvalk: one change, not two in two days)
    # the Soviet side comes in from its border as one line (it came up as a whole strip along it at once; note 150): 100 km a day from the morning of 17 September
    OLD = land(G, '1939-08-30', 'Soviet'); w = day('1939-09-17T03:00'); db = edt(~OLD) * ST; q = np.maximum(Si, w + db / 100); T = np.where(np.isfinite(Si) & (np.abs(T - Si) < 1e-6), q, T); Si = q
    T = np.where(PL, T, np.inf); Si = np.where(PL, Si, np.inf); q = w - edt(OLD) * ST / 100; T, Si = np.where(OLD, q, T), np.where(OLD, q, Si); never = PL & ~np.isfinite(Si); d = sd(SU & PL)
    # each side comes on as one line from its own border, and what is left shrinks evenly to where it ended: Warsaw with Modlin, one round spot until 28 September, and the country by Kotsk, the last (the owner, notes 244, 245: pockets with corners, holes, small bits).
    # The Soviets go straight to the line agreed on 28 September (they were past it for ten days, and went back: two moves where one is understood)
    yy, xx = np.mgrid[:G.H, :G.W]; km = lambda lo, la: np.hypot(xx - G.px([(lo, la)])[0, 0], yy - G.px([(lo, la)])[0, 1]) * ST; D = PL & SU; edge = lambda m, n: m & (edt(~n) < 1.6); ww = km(20.95, 52.27); kk = km(22.45, 51.64); fall = day('1939-09-28T06:00')
    GER = edge(PL, ~PL & ~land(G, '1939-08-30', 'Lithuania', 'Latvia', 'Romania', 'Hungary'))      # (the Germans come over their own border and Slovakia's: by Suvalk they came in out of Lithuania, a spot by itself)
    S = march(np.where(D, Si, np.inf), edge(D, OLD), 190.); S = np.where(D & np.isfinite(S), S, np.inf); S = np.where(D, close(S, edge(D, ~D & ~OLD), 300.), np.inf); sov = D & (S <= T + .3)      # (sov: where the Soviets came first)
    T = np.where(D, np.minimum(T, S), T); T = np.where((ww < 100) & PL, np.minimum(T, day('1939-09-19T12:00')), T); T = np.where(PL, T, np.inf); far = kk < 5; T = np.where(far, fall - .3, T); T = np.where(PL, spread(T), np.inf)
    e = PL & (kk < 260) & (T > day('1939-09-19T18:00')) & (ww > 40); T = np.where(e, .4 * T + .6 * (fall - .3 - (kk / 230) ** .9 * 8), T)      # (the last pocket: round)
    T = np.where(PL, close(march(T, GER, 190.), far, 300.), np.inf)
    T = np.where(PL, close(march(np.where(PL, gf(spread(T), 13 / ST), np.inf), GER, 400.), far, 400.), np.inf)
    west = np.clip((G.px([(20.9, 52.27)])[0, 0] - xx) * ST / 40, 0, 1) * np.clip((190 - np.abs(yy - G.px([(20.9, 52.27)])[0, 1]) * ST) / 60, 0, 1); T = np.where(PL & (west > 0), np.minimum(T, close(np.where(PL, T, np.inf), PL & (ww < 34), 400. * (1 - west) + VARM * west)), T)      # (the arm that is left west of Warsaw draws in evenly, VARM km a day: its last 130 km went in a third of a second; the owner, note 244)
    T = np.where(PL & (west > 0), T * (1 - west) + gf(spread(np.where(PL, T, np.inf)), 11 / ST) * west, T)      # (and its end stays round)
    T = np.where(ww < 34, np.maximum(T, fall - np.maximum(ww - 21, 0) ** 1.5 * .35 - .9 * np.minimum(ww / 21, 1) ** 2), T)      # (Warsaw and Modlin: round, and at once)
    T = np.where(PL, march(np.where(PL, T, np.inf), GER, 400.), np.inf)
    sov = whole(sov, 24); S = np.where(sov, T, np.maximum(S, T)); S = np.where(D, march(np.where(D, S, np.inf), edge(D, OLD), 400.), np.inf); T, S = np.where(OLD, q, T), np.where(OLD, q, S)
    return G, dict(Tin=smooth(T, 5), Sin=smooth(S, 7), line=line1939(PL, SU, OLD)), []
def held1939(Z, t):
    any_ = gf(np.clip(t - Z['Tin'], -8, 8), 5 / ST); s = Z['Sin'] - 2.5 * np.clip(.45 - (Z['Sin'] - Z['Tin']), 0, .2); r = gf(np.clip(smin(t - s, np.clip(Z['line'] / 4, -60, 60), .6), -8, 8), 5 / ST)
    return [(any_, 'Germany', 'Poland'), (np.minimum(any_ + .5, r), 'Soviet Union', 'Poland')]      # (s: where the Soviets come first the land is theirs at once; for some hours a small spot of the Germans' color stood by the Latvian border)
def years1940():
    from shapely.geometry import shape as shp; from shapely.ops import linemerge
    G = Grid(-5.6, 42.0, 8.6, 54.0, 'west'); on = '1940-05-09'; FR = land(G, on, 'France'); L = FR | land(G, on, 'Belgium', 'Netherlands', 'Luxembourg'); s0, ch, ok = zone(G, 'zones1940_d', 'w1940fr'); end = day('1940-07-08'); g = lambda v: np.isin(v, (1, 3, 4))
    T = np.full(L.shape, np.inf); To = T.copy(); cur = np.where(s0 == 255, 0, s0)
    for t, v in ch: f = np.isfinite(t) & (v != 255) & (v != cur); T = np.where(f & g(v), np.minimum(T, t), T); To = np.where(f & g(cur) & ~g(v), t, np.where(f & g(v), np.inf, To)); cur = np.where(f, v, cur)
    known = L & ok & (s0 != 255); fin = g(cur) & known; i = tuple(edt(~known, return_distances=False, return_indices=True)); T, To, fin = T[i], To[i], fin[i]
    # the line drawn by the armistice, from its own survey
    ln = shp(json.load(open(at.D + '/../jw/film/demarcation_1940.geojson'))['features'][0]['geometry']); ln = linemerge(ln) if ln.geom_type != 'LineString' else ln; q = G.px(np.array(ln.coords)[:, :2]); w = np.zeros((G.H, G.W), np.uint8)
    q = q if np.hypot(*(q[0] - G.px([(-1.3113, 43.06996)])[0])) < 20 else q[::-1]; q = np.vstack([G.px([(-1.6, 41.9), (-1.45, 42.6)]), q, G.px([(6.15, 46.3), (6.5, 46.47), (6.9, 46.5), (7.6, 46.9), (8.4, 47.2)])]); cv2.polylines(w, [np.round(q * 16).astype(np.int32)], False, 1, 1, cv2.LINE_8, 4)
    _, lab = cv2.connectedComponents(((w == 0) & (FR | (edt(~FR) < 12))).astype(np.uint8), connectivity=4); OC = np.zeros_like(FR)
    for a, b in ((2.352, 48.857), (-0.579, 44.838), (-1.4, 43.6), (7.6, 48.4), (3.0, 50.6), (-4.2, 48.3)): x, y = G.px([(a, b)])[0].astype(int); OC |= lab == lab[y, x]
    free = [lab[tuple(G.px([p])[0].astype(int)[::-1])] for p in ((4.835, 45.76), (1.444, 43.6), (3.426, 46.128))]; print('occupied', round(OC[FR].mean(), 3), 'free parts apart', not any(OC[tuple(G.px([p])[0].astype(int)[::-1])] for p in ((4.835, 45.76), (1.444, 43.6), (3.426, 46.128)))); OC = OC | w.astype(bool) & (edt(~OC) < 3) | (L & ~FR)
    d = sd(np.where(L, OC, edt(~(L & OC)) < edt(~(L & ~OC)))); reach = np.isfinite(T); lim = gf(np.minimum(sd(reach | (d > 0)), 80), 7 / ST); To = np.where(reach & (d <= 0) & ~np.isfinite(To), end - 2, To); To = np.where(d > 0, np.inf, To); Q = smooth(np.minimum(To, end - .5) + np.where(np.isfinite(To), 0, np.inf), 10)
    late = (d > 0) & ~reach; T = np.where(late, day('1940-06-26'), T); db = edt(~land(G, on, 'Germany')) * ST; T = np.where(L & ~FR & (db < 40), np.minimum(T, day('1940-05-10T02:00') + db / 45), T)      # (in from the German border as one line, not as spots behind it)
    # Lorraine and Alsace go in one sweep from the west to the Rhine (the pocket in the Vosges was a round hole in the picture, and the forts on the border a loose thread along it)
    (xa, _), (xb, ya) = G.px([(5.7, 48.5), (7.9, 47.35)]); yy, xx = np.mgrid[:G.H, :G.W]; e = FR & (xx > xa) & (yy < ya); w = day('1940-06-15T18:00'); h = FR & (T < w) & (xx < xa + 30 / ST); u = edt(~h); u = u / u[e].max(); T = np.where(e & ~h, w + 3.2 * u, np.where(FR & (yy < ya) & (xx > xa - 130 / ST) & ~h, np.minimum(T, w + 3.2 * u), T))
    T[tuple(np.nonzero(~L))] = np.nan; i = tuple(edt(np.isnan(T), return_distances=False, return_indices=True)); T = T[i]             # (past the border: as at the border, so the line begins on it)
    # one advance out of the German border; the finger to the sea of 18 to 21 May as broad as an army; the pocket behind it closes evenly on Dunkirk, which fell on 4 June (the owner, notes 252, 255)
    km = lambda lo, la: np.hypot(xx - G.px([(lo, la)])[0, 0], yy - G.px([(lo, la)])[0, 1]) * ST; dk = km(2.38, 51.03); bd = L & (edt(~land(G, on, 'Germany')) < 2.5); w0, w1, w2 = day('1940-05-16'), day('1940-05-25'), day('1940-06-04T08:00')
    n = 2 * int(17 / ST) + 1; k_ = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); e = cv2.erode(np.float32(T - w0), k_).astype(float) + w0; box = (km(3.0, 49.9) < 190); T = np.where(box & (e > w0) & (e < w1), np.minimum(T, e + .35), T)
    P = [(4.95, 49.72, '1940-05-14T12:00'), (4.05, 49.85, '1940-05-17'), (3.3, 49.87, '1940-05-18T08:00'), (2.5, 49.95, '1940-05-19T14:00'), (1.85, 50.1, '1940-05-20T20:00'), (1.3, 50.25, '1940-05-21T22:00')]; T = np.minimum(T, column(G, G.px([q[:2] for q in P]), np.array([day(q[2]) for q in P]), np.array([70.] * 6), .9))
    pk = L & (T >= day('1940-05-21T12:00')) & (dk < 190) & (yy < G.px([(2, 49.95)])[0, 1]); T = np.where(pk, np.minimum(T, w2) * .35 + .65 * (w2 - (dk / 130) ** .8 * 12.5), T); T = np.where(L & (dk < 6), w2, T)
    T = np.where(L, march(np.where(L, T, np.inf), bd, 200.), np.inf); fin_ = L & ((d < -4) | (T > day('1940-06-25T12:00')) | ~np.isfinite(T)); T = np.where(L & ~np.isfinite(T), day('1940-06-27'), T); T = np.where(L, close(T, fin_ | L & (dk < 6), 300.), np.nan)
    T = T[tuple(edt(np.isnan(T), return_distances=False, return_indices=True))]
    vx, vy = G.px([(3.426, 46.128)])[0]; v = np.exp(-(((xx - vx) ** 2 + (yy - vy) ** 2) * ST * ST) / 95. ** 2)     # Vichy: the Germans held it 19 to 25 June (CIERV, "19 juin 1940 : la premiere occupation de Vichy")
    return G, dict(Tin=smooth(T, 11) - .4 * v, Tout=np.where(d > 0, np.maximum(Q, end + d * .1), np.minimum(Q, end + d * .1)) - 3.2 * v * (d < 0), reach=lim, line=d), []
def held1940(Z, t):
    end = day('1940-07-08'); k = np.clip((end - t) / 8., 0, 1); a = gf(np.clip(smin(smin(t - Z['Tin'], np.clip(Z['Tout'] - t, -60, 60), .5), np.clip(Z['reach'] / 6, -60, 60), .5), -8, 8), 5 / ST)
    if k < 1: a = np.where(t - Z['Tin'] > 0, a * k + np.clip(Z['line'] / 4, -8, 8) * (1 - k), a)
    return [(a, 'Germany', ('France', 'Belgium', 'Netherlands', 'Luxembourg'))]
class Front:
    """one front in a clip: its outlines on every frame, and an even pace (the ground changing hands a frame changes gently, the front's own clock running a little before or behind the date)"""
    TINT = {'France': '#9fb4ea', 'Germany': co.OCCUPIED, 'Russia': '#b9d2ac', 'Soviet Union': '#e0a9a4'}
    WARS = {'1812': dict(make=years1812, held=lambda Z, t: [(held1812(Z, t), 'France', 'Russian Empire')], on='1812-07-05', ends=('1812-06-23T21:00', '1812-12-28')),
            '1939': dict(make=years1939, held=held1939, on='1939-08-30', ends=('1939-08-31T20:00', '1939-10-05T12:00'), dark=.45, tint={'Germany': co.HELD_NAZI, 'Soviet Union': co.COL['Soviet']}),
            '1940': dict(make=years1940, held=held1940, on='1940-05-09', ends=('1940-05-10T03:00', '1940-07-08'), dark=.45, tint={'Germany': co.HELD_NAZI}),
            '1915': dict(make=years1915, held=held1915, on='1914-08-01', ends=('1914-08-01', '1915-10-20'), stay=True)}
    def __init__(s, name, dates):
        z = np.load(f'{OUT}/{name}.npz'); s.Z = {k: z[k].astype(np.float64) for k in z.files if k not in ('grid', 'area')}; s.w = w = s.WARS[name]; x0, y0, _ = z['grid']; H, W = next(iter(s.Z.values())).shape; s.on = w['on']
        class g: pass
        s.G = g; g.x0, g.y0, g.W, g.H, g.area = x0, y0, W, H, str(z['area'])
        t = dates / 86400000.; s.a, s.b = a, b = day(w['ends'][0]), day(w['ends'][1]); n = int((b - a) / max(.25, (b - a) / 700)); h = np.linspace(a, b, n); L = {}
        def shape(q): return [np.where(L.setdefault(c, land(g, w['on'], c)), p > 0, False) for p, _, c in w['held'](s.Z, q)]
        P, last = [0.], shape(h[0])
        for q in h[1:]: m = shape(q); P.append(P[-1] + sum(int((u ^ v).sum()) for u, v in zip(m, last))); last = m
        P = np.array(P); P = P + (h - a) / (b - a) * P[-1] * 2e-3; s.t = t.copy(); i = np.nonzero((t > a - 1) & (t < b + 1))[0]
        if len(i):
            from scipy.ndimage import gaussian_filter1d as g1
            lo, hi = max(0, i[0] - 120), min(len(t), i[-1] + 120); sm = g1(np.interp(t[lo:hi], h, P), 26, mode='nearest'); s.t[lo:hi] = np.where(sm <= P[-1] * 1e-6, t[lo:hi], np.where(sm >= P[-1] * (1 - 1e-6), np.maximum(t[lo:hi], b), np.interp(sm, P, h)))
        s.h, s.P = h, P; s.last = int(np.searchsorted(s.t, b))              # (the frame it is all over; then it gives way to the borders drawn on the map)
        s.first = -999
        if name == '1812':                                              # (the French come over the river in one place: the first patch comes up softly, not from one picture to the next)
            f = int(np.searchsorted(s.t, a))
            def seen(q):                                                # (an outline that is really drawn on Russian land)
                for phi, _, c in w['held'](s.Z, q):
                    e = np.zeros((H, W), np.uint8); [cv2.fillPoly(e, [np.round((r - (g.x0, g.y0)) / ST * 16).astype(np.int32)], 1, cv2.LINE_8, 4) for r in rings(phi, g)]
                    if (e.astype(bool) & L.setdefault(c, land(g, w['on'], c))).any(): return True
                return False
            while f < len(s.t) - 1 and not seen(s.t[f]): f += 1
            s.first = f
    def at(s, f):
        t = s.t[f]
        if t < s.a - .5 or (t > s.b and not s.w.get('stay') and f > s.last + 80): return []
        import skia; o = []; a = 1 if s.w.get('stay') else min(1, max(0, (s.last + 80 - f) / 40)) * min(1, max(0, (f - s.first + 1) / 40))      # (it stays until the map under it has changed)
        for phi, who, over in s.w['held'](s.Z, min(t, s.b)):
            p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
            for r in rings(phi, s.G): p.addPoly([skia.Point(float(x), float(y)) for x, y in r], True)
            o.append((s.w.get('tint', s.TINT)[who], p, over, s.w.get('dark', .62), a))
        return o
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); n = sys.argv[1]; w = Front.WARS[n]; G, Z, L = w['make'](); Z.update(isles=sd(~G.fill(ISLES))) if n in ('1812', '1915') else None; Z = one1812(Z, day(w['ends'][0]), day(w['ends'][1]), land(G, w['on'], 'Russian Empire')) if n == '1812' else Z; np.savez_compressed(f'{OUT}/{n}.npz', grid=np.array([G.x0, G.y0, ST]), area=G.area, **{k: v.astype(np.float32) for k, v in Z.items()}); I = []; a, b = day(w['ends'][0]), day(w['ends'][1]); lm = {}
    for q in [day(d) for d in sys.argv[2:]] or np.linspace(a, b, 24):
        m = np.full((G.H, G.W, 3), 255, np.uint8)
        for phi, who, over in w['held'](Z, q):
            c = lm.setdefault(over, land(G, w['on'], over)); h = w.get('tint', Front.TINT)[who]; m[(phi > 0) & c] = [int(h[i:i + 2], 16) for i in (5, 3, 1)]; e = np.zeros((G.H, G.W), np.uint8)
            for r in rings(phi, G): cv2.polylines(e, [np.round((r - (G.x0, G.y0)) / ST * 16).astype(np.int32)], True, 255, 1, cv2.LINE_AA, 4)
            m = (m * (1 - (e * c / 255.)[..., None])).astype(np.uint8)
        for c in lm.values(): m[cv2.morphologyEx(c.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((2, 2), np.uint8)) > 0] = (90, 90, 200)
        for P in L: cv2.polylines(m, [np.round(G.px(P) * 16).astype(np.int32)], False, (60, 60, 200), 1, cv2.LINE_AA, 4)
        cv2.putText(m, str(np.datetime64(int(q * 864e5), 'ms'))[:10], (8, 30), 0, 1, (0, 0, 0), 2); I.append(m)
    k = 6; I += [np.full_like(I[0], 255)] * (-len(I) % k); cv2.imwrite(at.D + f'/../names/f{n}.jpg', cv2.resize(np.vstack([np.hstack(I[i:i + k]) for i in range(0, len(I), k)]), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA)); print('DONE', G.W, G.H)
