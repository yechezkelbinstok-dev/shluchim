# Where each country's name stands, look by look. It stands ON THE LAND, as a town's name does (the owner, note 283: "the weird tchum shift ... When the fuck was that allowed"): one place on the map for as long as that place is a good one, well inside its own borders,
# near the middle of what one sees of the land in the views that stand still (274, 275), not over a lake, the sea, a town's name, a caption or his way. When the camera goes on, the name goes out at the picture's edge with its land, and stands at another place of the same land that comes in at the other edge.
# It slides over the map only where neither can be had: seldom, and slowly. (Before this it always went to the middle of what one saw, at every move of the camera: more than 400 slides in Parts 1 and 2; and before that it had one single place for all views and stood at the side in most of them.)
#   python3 landways.py PART        -> names_plan/ways{PART}.npz, read by film.py (moving()) and names_plan.py; it goes round the towns' names of the present plan: run it, then names_plan.py, and once more
#   python3 landways.py PART check  : measures every country's name at every look, as it stands in the finished plan
# In a still picture it stands still. Where its land has no room for it, it is off.
import os, sys, json, pickle, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import countries as co, prep_common as pc
from numba import njit
from scipy.ndimage import uniform_filter1d, grey_closing
HERE = os.path.dirname(os.path.abspath(__file__)); EACH = 3; Q = 4; CELL = 16; NX, NY = 1920 // CELL, 1080 // CELL + 1; REACH = 6                # looks (a tenth of a second) between two steps; the masks are a quarter of the picture; px between two places tried; places a step
PULL, STILL, DRIFT = 400., 400., 50.                                        # what a px costs that the name goes over the map: while the camera moves, while it stands, and while it stands but the land itself is changing (a front)
WAR = {'WHITE': 'White', 'UKRAI': 'Ukraine'}                              # (these drift with their armies: warnames.py)
HELD = {'POLAND': 'Poland', 'ESTONIA': 'Estonia', 'LATVIA': 'Latvia', 'LITHUANIA': 'Lithuania', 'ROMANIA': 'Romania', 'FINLAND': 'Finland'}
FILE = lambda part: f'{HERE}/names_plan/ways{part}.npz'
def moving(F):
    """country number -> its place (km) at every frame of the clip"""
    import film
    part = 1 if F.clip in film.PARTS[:6] else 2
    if not os.path.exists(FILE(part)) or os.environ.get('NOWAYS'): return {}
    z = np.load(FILE(part), allow_pickle=False); clips = [str(c) for c in z['clips']]; k = clips.index(F.clip); a, n = int(z['n0'][k]), int(z['n0'][k + 1] - z['n0'][k]); o = {}
    if n != len(F.date): print(F.clip, 'the ways of the names were made for another timing: python3 landways.py', part, flush=True); return {}
    fr = z['fr']; f = np.arange(a, a + n)
    for i, q in enumerate(co.NAMES):
        w = f'w{q[2]}|{q[0]}'.replace('\n', '~')
        if w in z.files:
            W = z[w].copy(); U = z['u' + w[1:]].astype(bool); d = np.diff(np.r_[0, U.astype(int), 0]); S = list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))
            for x, (p, r) in enumerate(S):                             # (a name that begins or ends stays where it stands for the frames in which it fades, before its first look and after its last)
                g = S[x + 1][0] - r if x + 1 < len(S) else 40; e = r + min(20, (g + 1) // 2); W[r:e] = W[r - 1]; g = p - S[x - 1][1] if x else 40; e = p - min(20, g // 2); W[max(0, e):p] = W[p]
            o[i] = np.stack([np.interp(f, fr, W[:, j]) for j in (0, 1)], 1); far = np.nonzero((np.hypot(*np.diff(W, axis=0).T) * F.sc[np.clip(fr[:-1] - a, 0, n - 1)] > np.where(U[1:] & U[:-1], 24, .5)))[0]
            for m in far: b = (f > fr[m]) & (f < fr[m + 1]); o[i][b] = W[m] if U[m] and not U[m + 1] else W[m + 1] if U[m + 1] and not U[m] else np.where((f[b] - fr[m] < 3)[:, None], W[m], W[m + 1])      # (another place on its land: there at once, never on the way between the two; it shot across the picture in five frames where the plan held it up through the change, Oct 1800, July 1801, June 1843, Aug 1914)
    return o
def whose(n, day): return n if day > '1918-10-30' and n in co.HABS else co.GROUP.get(n, n)      # (Austria-Hungary is one land only until it falls apart: HUNGARY stood in Austria, 1930 and 1933)
class Land:
    """what is whose on the picture, as masks a quarter of its size"""
    def __init__(s, S):
        import atlas as at; s.S, s.at, s.area = S, at, S.F[0].area; D = f'{at.D}/{s.area}'; s.J = json.load(open(f'{D}/states/states.json')); s.D = D; s.mem, s.far = {}, {}; ks = [k for k in pc.LOD[s.area] if not isinstance(pc.LOD[s.area][k], tuple)]; s.ks = sorted(ks); s.g = {}
        for n in ('land', 'lakes'):
            z = pickle.load(open(f'{D}/{n}.pkl', 'rb')); s.g[n] = {}
            for k in s.ks:
                R = [[np.asarray(r, np.float32) for r in q] for q in z[k]]; b = np.array([[*r[0].min(0), *r[0].max(0)] for r in R]); ar = np.array([sum(abs(cv2.contourArea(v)) * (1 if j == 0 else -1) for j, v in enumerate(r)) for r in R]); s.g[n][k] = R, b, ar
        s.wp = {}
    def lod(s, sc): return next((k for k in s.ks if k >= sc * .6), s.ks[-1])
    def mat(s, m): f = s.S.fr[m]; sc = s.S.sc[f] / Q; c, n = np.cos(s.S.rot[f]) * sc, np.sin(s.S.rot[f]) * sc; x, y = s.S.ck[f]; return np.array([[c, -n, 960 / Q - c * x + n * y], [n, c, 540 / Q - n * x - c * y]])
    def fill(s, polys, M):
        o = np.zeros((1080 // Q, 1920 // Q), np.uint8)
        for r in polys: cv2.fillPoly(o, [np.round((np.asarray(v, float) @ M[:, :2].T + M[:, 2]).clip(-3000, 3000) * 16).astype(np.int32) for v in r], 1, cv2.LINE_8, 4)
        return o
    def near(s, n, m, least=0.):
        f = s.S.fr[m]; sc = s.S.sc[f]; R, b, ar = s.g[n][s.lod(sc)]; x, y = s.S.ck[f]; r = 1110 / sc; k = (b[:, 0] < x + r) & (b[:, 2] > x - r) & (b[:, 1] < y + r) & (b[:, 3] > y - r) & (ar * sc * sc > least); return [R[j] for j in np.nonzero(k)[0]]
    def states(s, day, k):
        key = next((q for a, b, q in s.J if a <= day < b), None)
        if key is None: return None
        if key not in s.mem:
            if len(s.mem) > 6: s.mem.clear(); s.far.clear()
            s.mem[key] = pickle.load(open(f'{s.D}/states/{key}.pkl', 'rb'))['fills']
        return s.mem[key][k]
    def who(s, i):
        """which of the map's states a name of the list is the name of: the one its place in countries.py lies in, with all that goes by the same colour"""
        a, b, t, lo, la = co.NAMES[i][:5]; days = sorted({max(a, s.J[0][0]), min(b, s.J[-1][1])}); X, Y = (float(v) for v in np.ravel(pc.ll2(lo, la, s.area))); d0 = np.datetime64(days[0]); n = int((np.datetime64(days[-1]) - d0).astype(int))
        for u in (.5, .1, .9, .3, .7, .01, .99):
            d = str(d0 + int(n * u)); F = s.states(d, s.ks[0]) or []
            for who, g in F:
                for p in g:
                    if cv2.pointPolygonTest(np.asarray(p[0], np.float32).reshape(-1, 1, 2), (X, Y), False) >= 0: return whose(who, d)
        return None
    def home(s, p, i):
        """a piece of land that belongs to a country's own body, not one far over the sea (Greenland is not where DENMARK is written)"""
        k = (id(p), i)
        if k not in s.far: a, b = np.ravel(pc.ll2(*co.NAMES[i][3:5], s.area)).astype(float); r = np.asarray(p[0]); s.far[k] = bool(np.hypot(r[:, 0] - a, r[:, 1] - b).min() < 900)
        return s.far[k]
    def middle(s, i, who, day):
        """where the middle of the whole land is (km) and how far it reaches from there each way: note 287, a name stands in the middle of its land. Not for the lands so large that one never sees them whole here"""
        if not who or co.NAMES[i][2] in VAST: return None
        key = next((q for a, b, q in s.J if a <= day < b), None); k = (i, key); s.mid = getattr(s, 'mid', {})
        if k not in s.mid:
            S = s.S; X, Y = (float(v) for v in np.ravel(pc.ll2(*co.NAMES[i][3:5], s.area))); q = co.NAMES[i]; sc = S.sc[S.fr]; see = (S.day >= q[0]) & (S.day < q[1]) & (np.abs(S.ck[S.fr][:, 0] - X) * sc < 900) & (np.abs(S.ck[S.fr][:, 1] - Y) * sc < 500); sc = float(np.percentile(sc[see], 35)) if see.any() else 1.; w, h = s.box[i][:2] if getattr(s, 'box', None) else (0, 0)
            s.mid[k] = centre([p for n, g in s.states(day, s.ks[0]) or [] if whose(n, day) == who for p in g if s.home(p, i)], (w / sc, h / sc) if w else None)
            z = s.mid[k]; X, Y = (float(v) for v in np.ravel(pc.ll2(*co.NAMES[i][3:5], s.area)))
            if z and np.hypot((z[0] - X) / z[2], (z[1] - Y) / z[3]) > 1.6: s.mid[k] = None      # (DENMARK with Norway, PRUSSIA in two: the name goes by what one sees)
        return s.mid[k]
    def path(s, p, m):
        """a skia path as a mask"""
        import skia; M = s.mat(m); q = skia.Surface(1920 // Q, 1080 // Q); c = q.getCanvas(); c.clear(0); c.concat(skia.Matrix.MakeAll(*map(float, M[0]), *map(float, M[1]), 0, 0, 1)); c.drawPath(p, skia.Paint(Color=0xFFFFFFFF)); return (q.toarray()[..., 3] > 127).astype(np.uint8)
    def border(s, G, w, m):
        """the borders a side of the Civil War is drawn inside of (the camera hardly moves then: kept for the next look)"""
        f = s.S.fr[m]; k = (w, round(float(s.S.sc[f]), 3), *(round(float(v)) for v in s.S.ck[f])); s.bo = getattr(s, 'bo', {})
        if k not in s.bo:
            if len(s.bo) > 30: s.bo.clear()
            s.bo[k] = s.path(G.land(w), m)
        return s.bo[k]
    def look(s, m, names, who):
        """for one look: country number -> its own land that can be seen (1), and what of the rest is sea (2)"""
        S = s.S; f = int(S.fr[m]); ci = int(S.ci[m]); F = S.F[ci]; lf = f - int(S.n0[ci]); day = S.day[m]; k = s.lod(S.sc[f]); M = s.mat(m); L = s.fill(s.near('land', m), M); W = s.fill(s.near('lakes', m, 200.), M); dry = L & (1 - W); o = {}; s.part = {}; st = s.states(day, k) or []
        fr, war, red = [], None, None
        for Fr in FRONT.get(F.clip, []):
            for col, p, over, dark, a in Fr.at(lf): fr.append((s.path(p, m), over)); red = fr[-1][0] if col == '#ee8a8c' else red      # (1939: what the Soviets have taken is theirs as it is drawn, not from the day of the treaty)
        G = CIVIL.get(F.clip); t = G.t[lf] if G is not None and G.W is not None else 0; import civil
        if G is not None and G.W is not None and civil.A0 <= t < civil.Z0:
            war = np.zeros((1080 // Q, 1920 // Q), np.uint8); s.id = {'Red': 1}
            for _, p, w, *_ in G.at(lf):                               # (as it is drawn: each over the ones before it, inside its own true borders)
                war[(s.path(p, m) & s.border(G, w, m)) > 0] = s.id.setdefault(w.split()[0], len(s.id) + 1)
        T = None
        if F.tch:
            q = int(np.searchsorted([a for a, _ in F.tch], S.date[f], 'right')) - 1
            if q >= 0 and F.tch[q][1] is not None: T = s.path(F.tch[q][1][min(F.tch[q][1], key=lambda l: abs(np.log(l / S.sc[f])))], m)
        for i in names:
            t_ = co.NAMES[i][2]
            if t_.startswith('T’CHUM'):
                own = T & dry if T is not None else np.zeros_like(dry)
                for q, _ in fr: own = own & (1 - (cv2.dilate(q, np.ones((5, 5), np.uint8)) & (1 - cv2.erode(q, np.ones((5, 5), np.uint8)))))      # (not across the front, 1812)
            elif t_.startswith('GERMAN AND'):
                own = np.zeros_like(dry)
                for q, over in fr: own |= q if over == 'Russian Empire' else 0
                if war is not None: own = np.uint8(war == s.id.get('Germany', 99))
                own &= dry
            else:
                own = own0 = s.fill([p for n, g in st if (whose(n, day) == who[i] or t_ == 'RUSSIA' and whose(n, day) == 'Soviet' if who[i] else 'Germany' in n) for p in g if s.home(p, i)], M) & dry      # (Germany in its zones, 1945 to 1947)
                if red is not None and who[i] == 'Soviet': own = own | red & dry
                if war is not None:
                    me = HELD.get(t_); a = np.isin(war, [0, 1] if who[i] == 'Soviet' else [0, s.id.get('Old', 0), s.id.get('Galicia', 0)] if who[i] == 'Russian Empire' else [0]); own = np.uint8(war == s.id[me]) & dry if me in s.id else own & np.uint8(a)
                else:
                    for q, over in fr:
                        if over == who[i] or (isinstance(over, tuple) and who[i] == 'France' and who[i] in over) or (not isinstance(over, tuple) and co.GROUP.get(over, over) == who[i]): own = own & (1 - q)      # (1940: the front is over four countries at once; FRANCE stands on what is still free, the small ones keep their names where they are)
                if t_ == 'UNITED STATES': own = own & (1 - s.fill([[np.stack(pc.ll2(*np.array(NEWENG).T, s.area), 1)]], M))      # (it is not written over New England: notes 263 and before)
                if t_.startswith('RUSSIAN') and T is not None: own = own & (1 - cv2.dilate(T, np.ones((3, 3), np.uint8)))      # (the T'chum has its own name)
            o[i] = own; s.part[i] = t_.startswith(('T’CHUM', 'GERMAN AND')) or own.sum() < .94 * own0.sum()
        return o, 1 - L
FRONT, CIVIL, REG = {}, {}, {}
VAST = ('RUSSIAN EMPIRE', 'RUSSIA', 'RED ARMY', 'WHITE ARMY', 'SOVIET UNION', 'UNITED STATES', 'CANADA', 'OTTOMAN EMPIRE', 'OTTOMAN\nEMPIRE')
def centre(polys, box=None):
    """the middle of a land as one sees it: the middle of its main body, a little toward where it is broadest, and where the name lies on it (box: how wide and high it is, km: UNITED KINGDOM has no room at the waist of Britain); and its spread from there, both ways (km)"""
    if not polys: return None
    b = np.array([[*np.min(p[0], 0), *np.max(p[0], 0)] for p in polys]); x0, y0, x1, y1 = b[:, 0].min(), b[:, 1].min(), b[:, 2].max(), b[:, 3].max(); k = 360. / max(x1 - x0, y1 - y0, 1.); o = np.zeros((int((y1 - y0) * k) + 5, int((x1 - x0) * k) + 5), np.uint8)
    for p in polys: cv2.fillPoly(o, [np.round(((np.asarray(v, float) - (x0, y0)) * k + 2) * 16).astype(np.int32) for v in p], 1, cv2.LINE_8, 4)
    o = cv2.morphologyEx(o, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); _, lab, st, ce = cv2.connectedComponentsWithStats(o); j = 1 + int(st[1:, 4].argmax()); m = np.uint8(lab == j); yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]; sx = np.sqrt((m * (xx - ce[j][0]) ** 2).sum() / m.sum()) + .5; sy = np.sqrt((m * (yy - ce[j][1]) ** 2).sum() / m.sum()) + .5
    D = cv2.distanceTransform(np.pad(m, 1), cv2.DIST_L2, 5)[1:-1, 1:-1]; c = 2. * np.hypot((xx - ce[j][0]) / sx, (yy - ce[j][1]) / sy) + 1. * (1 - D / D.max()) + 9. * (m == 0)
    if box is not None: c += 14. * np.clip(cv2.boxFilter(1. - m, -1, tuple(max(1, int(round(v * k * 1.12))) | 1 for v in box), borderType=cv2.BORDER_CONSTANT) - .02, 0, 1)
    y, x = np.unravel_index(c.argmin(), c.shape); return (x - 2) / k + x0, (y - 2) / k + y0, sx / k, sy / k, m.sum() / k / k
NEWENG = [(-73.66, 41.0), (-73.49, 42.05), (-73.26, 42.75), (-73.25, 43.6), (-73.4, 44.0), (-73.34, 45.05), (-71.5, 45.1), (-70.3, 46.2), (-70., 47.6), (-66., 47.6), (-66., 41.), (-70., 40.9), (-71.9, 41.2)]
def costs(own, sea, w, h, x0, big_=False, mid=None):                  # (mid: anything: how near the middle it is comes in with middling())
    """(big_: a large country's name never lies on its border, a small one's may a little where there is no room else) for a name w px wide and h high: what each place on the picture costs, by its own land alone. x0: from its place to its left end"""
    H_, W_ = own.shape; n = int(own.sum())
    if n * Q * Q < w * h * .5: return None                              # (so much of it lies in the picture when the name is just coming in with its land at the edge; how much there must be for it to be missed when it is not there: ROOM)
    bw, bh = max(3, int(round((w + 14) / Q))) | 1, max(3, int(round((h + 8) / Q))) | 1; big = lambda a: cv2.boxFilter(a.astype(np.float32), -1, (bw, bh), borderType=cv2.BORDER_CONSTANT); out = big(1 - own); wet = big(sea & (1 - own)); hard = out - wet
    _, lab, st, ce = cv2.connectedComponentsWithStats(own); j = 1 + int(st[1:, 4].argmax()); asp = float(np.clip(w / h * .35, 1., 2.)); m = np.uint8(lab == j) if st[j, 4] * Q * Q > w * h * 1.6 else own; s = cv2.resize(m, (max(8, int(W_ / asp)), H_), interpolation=cv2.INTER_AREA); D = cv2.distanceTransform(np.pad(s, 1), cv2.DIST_L2, 5)[1:-1, 1:-1]; top = float(D.max()); D = cv2.resize(D, (W_, H_), interpolation=cv2.INTER_LINEAR) / max(top, 1e-6)
    yy, xx = np.mgrid[0:H_, 0:W_]; sx = np.sqrt((m * (xx - ce[j][0]) ** 2).sum() / m.sum()) + 1; sy = np.sqrt((m * (yy - ce[j][1]) ** 2).sum() / m.sum()) + 1; e = np.hypot((xx - ce[j][0]) / sx, (yy - ce[j][1]) / sy)
    c_ = 1.8 * (1 - np.clip(D, 0, 1)) + 2.2 * np.minimum(e, 2.5) if mid is None else 1. * (1 - np.clip(D, 0, 1))
    C = c_ + 30 * np.clip(hard - .015, 0, 1) + (5. if big_ else 1.) * np.clip((hard - .015) / .025, 0, 1) + 9 * np.clip(wet - .03, 0, 1) + (own == 0) * .6
    gx = np.clip(((np.arange(NX) + .5) * CELL + x0 + w / 2) / Q, 0, W_ - 1); gy = np.clip(((np.arange(NY) + .5) * CELL) / Q, 0, H_ - 1); o = cv2.remap(C.astype(np.float32), *[a.astype(np.float32) for a in np.meshgrid(gx, gy)], cv2.INTER_LINEAR)
    return o
def middling(own, mids, dx, w, h):
    """note 287: how far from the middle of its land each place is, at each look, and at which looks the name is wanted at all. The middle of the whole land, whenever that comes well into the picture within 15 seconds of now (as on a printed map: it goes out at the picture's edge with it, and does not move to the corner that is left); only where it never does, the middle of what one sees of it. mids[k]: that middle and how far the land reaches from it, in px (None: a land too large, or cut by a front)"""
    from scipy.ndimage import maximum_filter1d
    n = len(own); w, h, dx = (np.broadcast_to(np.asarray(v, float), n) for v in (w, h, dx)); g = np.array([0. if q is None else np.clip((min(q[0] - a / 2, 1920 - q[0] - a / 2, q[1] - b / 2, 1080 - q[1] - b / 2) - 50.) / 120., 0, 1) for q, a, b in zip(mids, w, h)]); G = maximum_filter1d(g, 101, mode='constant'); gx = (np.arange(NX) + .5) * CELL; gy = (np.arange(NY) + .5) * CELL; o = np.zeros((n, NY, NX), np.float32); yy, xx = np.mgrid[0:54, 0:96]
    for k, q in enumerate(mids):
        if q is None: continue
        X, Y = np.meshgrid(gx + dx[k], gy); d = np.hypot((X - q[0]) / q[2], (Y - q[1]) / q[3]); e = d
        if G[k] < 1 or g[k] > 0:
            m = np.uint8(own[k] > 100)
            if m.any(): _, lab, st, ce = cv2.connectedComponentsWithStats(m); j = 1 + int(st[1:, 4].argmax()); v = lab == j; sx = 20 * xx[v].std() + 12; sy = 20 * yy[v].std() + 12; e = np.hypot((X - 20 * ce[j][0] - 10) / sx, (Y - 20 * ce[j][1] - 10) / sy)
        z = .4 * g[k] * G[k] + 1 - G[k]; o[k] = 3. * np.minimum((1 - z) * d + z * e, 2.5)      # (where the picture cuts off a side of it, a little toward the middle of what is left: POLAND round Warsaw)
    a = own.sum((1, 2)) / 255. / 5184.; f = np.array([1. if q is None else a[k] * 1920 * 1080 / q[4] for k, q in enumerate(mids)])      # (of a land whose middle never comes in only a strip may show: SPAIN under Vichy France in 1940. It needs no name, and does not draw it there)
    return o, np.where([q is None for q in mids], 1., np.maximum(g, (1 - G) * np.clip(np.maximum((f - .2) / .2, (a - .1) / .08), 0, 1))), g * np.clip((a - .006) / .012, 0, 1)
def edge(w, h, x0, share=None):
    """the places where the picture's edge would cut the name, or nearly: bad while the camera stands, natural while the map goes by"""
    X = (np.arange(NX) + .5) * CELL + x0 + w / 2; Y = (np.arange(NY) + .5) * CELL; cut = lambda a, b: ((X < w / 2 + a) | (X > 1920 - w / 2 - a))[None] | ((Y < h / 2 + b) | (Y > 1080 - h / 2 - b))[:, None]; near = cut(110, 80); return np.maximum(cut(26, 16) * 1., near * RIM).astype(np.float32) if share is None else np.maximum(cut(26, 16)[None] * 1., near[None] * (RIM + RIMS * np.clip((share - .15) / .3, 0, 1))[:, None, None]).astype(np.float32)      # (and close to the edge is no good place either in a picture that stands)
ROOM = 1.6
CUT = 240.                                                                 # what it costs at each look that the picture's edge cuts a name while the camera stands (FRANCE was RANCE for 16 s in 1927): sooner no name there at all
RIMS = .12                                                                 # ... and so much more for a land that fills much of the picture: it has room enough elsewhere (RUSSIAN EMPIRE, at the very top all the while he is in Peterburg, 1801 and 1843)
RIM = .02                                                                  # how bad it is, for a camera that stands, to be close to the picture's edge (NAZI GERMANY stood at the very top in March 1933)
EASE = False                                                               # (clear() is a slide too: it took LITHUANIA 180 px over the map in 1927, note 285)
AWAY = 20.                                                                 # how much it matters that a land goes without its name though there is room for it (note 177)
SOFT = 14.                                                                # over how much of the camera's way a slide is spread (tenths of a look at 240 px/s)
NEVER = 20000.                                                             # what it costs to fade out or in in the middle of the picture (note 285: “you fade the Russian Empire out as it's zooming in”): a name leaves at the picture's edge, with its land, or not at all
BORN = 60.                                                                 # ... but for a land that is new that very day, or goes to another, while the camera stands
SAME = 800.                                                                # what it costs that a land's new name does not stand where the old one stood (RUSSIAN EMPIRE, RUSSIA, March 1917)
FRONT_ = 4000.                                                             # ... and where a war's front takes the land from under the name
ZOOM = 400.                                                                # what a px over the land costs in a zoom: where no one place is good for the wide view and the near one the name is carried along with the picture, and does not vanish (190)
BUMP = 4.                                                                  # how much more it costs to lie over a caption, the date, a big town or his way, whether the camera moves or not
SEEN = .3                                                                  # places no worse than this beside the best one look just as much in the middle: so the moments where a place looks wrong decide, not the length of those where it is a hair better (NAZI GERMANY against the Czech border for two seconds in 1938, note 286)
NEAR = 4.                                                                  # how much every step nearer the middle of its land counts, among places that are all good: over the whole stretch, wide view and near view together
MILD = 1.5, 1.                                                                 # how much it matters that a place is less near the middle than a good one
OKAY = 2.1, 2.8                                                            # a place that costs no more than this is a good one (camera standing, camera moving)
def need(own, sc):
    """how much a land wants its name at each look, 0 to 1: all of it when it fills much of the picture, or when it is never seen better than now within 15 seconds; none when only a corner of it shows and more of it is seen just before or after (FRANCE stood in its northeast corner in March 1933, because only that corner was in the picture afterwards; note 286)"""
    from scipy.ndimage import maximum_filter1d
    a = own.sum((1, 2)) / 255. / 5184.; b = maximum_filter1d(a, 101, mode='constant'); return np.maximum(np.clip((a - .18) / .12, 0, 1), np.clip((a / np.maximum(b, 1e-9) - .35) / .35, 0, 1) * np.clip((a - .012) / .02, 0, 1))
def whole(own, mids):
    """at which looks one sees the whole of a land, or nearly: then every step its name is off the middle shows, however small the land (note 289: ESTONIA, LATVIA, LITHUANIA)"""
    a = own.sum((1, 2)) / 255. / 5184. * 1920 * 1080; return np.array([0. if q is None else np.clip((a[k] / q[4] - .6) / .25, 0, 1) for k, q in enumerate(mids)])
WHOLE = 3., .3                                                             # ... how many times more the middle counts then, and how near it is near enough
def calm(C, E, vel, nd=None, wh=None):
    """what the places cost when it is asked whether the name shall stay: any good place is as good as another, or nearly. C[k, y, x]: what each costs, E: edge(), vel[k]: how fast the camera goes"""
    v = np.clip((vel - 10) / 80, 0, 1)[:, None, None].astype(np.float32); ok = OKAY[0] + (OKAY[1] - OKAY[0]) * v; best = np.minimum(C.min((1, 2), keepdims=True), 6.); nd = 1. if nd is None else (.2 + .8 * nd)[:, None, None].astype(np.float32); w_ = 0. if wh is None else np.asarray(wh, np.float32)[:, None, None]; return (nd * NEAR * (1 + (WHOLE[0] - 1) * w_) * (.04 * np.minimum(C, 6.) + np.clip(C - best - SEEN + (SEEN - WHOLE[1]) * w_, 0, 5.) ** 1.5) + (1 - .5 * v) * ((MILD[0] + (MILD[1] - MILD[0]) * v) * np.clip(C - ok, 0, 5.6 - ok) + np.maximum(0, C - 5.6)) + (CUT - (CUT - 4.) * v) * (E if np.ndim(E) == 3 else E[None]) + BUMP * np.clip(C - 7., 0, 30.)).astype(np.float32)
WETS = 60.                                                                 # what it costs at each look that more of a name lies off its own land than must be, whether the camera moves or not
def offland(own, w, h, x0, sc):
    """how much of a name (of what one sees of it) lies off its own land at each place, beyond what can't be helped: UNITED STATES came in over Maine and Nova Scotia, and once in the open sea (notes 263, 274). own[k]: its land on the picture, 96 x 54. What can't be helped: where the whole of a small land is in the picture and its name is wider (PORTUGAL), so much of it is let hang over at that scale"""
    one = np.ones(own.shape[1:], np.float32); o = np.zeros((len(own), NY, NX), np.float32); base = np.zeros(len(own)); whole = np.zeros(len(own), bool)
    for k, m in enumerate(own):
        if not m.any(): continue
        w_, h_, x_ = (float(np.ravel(q)[k if np.ndim(q) else 0]) for q in (w, h, x0))      # (in Part 3 a name grows and shrinks with its land)
        n = max(1, int((w_ - 8) / 20)) | 1, max(1, int((h_ - 8) / 20)) | 1; den = cv2.boxFilter(one, -1, n, normalize=False, borderType=cv2.BORDER_CONSTANT); gx, gy = np.meshgrid(np.clip(((np.arange(NX) + .5) * CELL + x_ + w_ / 2) / 20 - .5, 0, 95).astype(np.float32), np.clip((np.arange(NY) + .5) * CELL / 20 - .5, 0, 53).astype(np.float32))
        f = 1 - cv2.boxFilter(m.astype(np.float32) / 255, -1, n, normalize=False, borderType=cv2.BORDER_CONSTANT) / den; o[k] = cv2.remap(f, gx, gy, cv2.INTER_LINEAR); base[k] = f.min(); whole[k] = max(m[0].max(), m[-1].max(), m[:, 0].max(), m[:, -1].max()) < 60
    if whole.any(): i = np.argsort(sc[whole]); s_, b_ = np.log(sc[whole][i]), base[whole][i]; b = np.interp(np.log(sc), s_, b_); b[np.log(sc) > s_[-1] + .2] = 0
    else: b = np.zeros(len(own))
    return np.clip((o - .1 - b[:, None, None]) / .2, 0, 1).astype(np.float32)
def block(o, x0, y0, x1, y1, w, h, dx, add):
    """a box on the picture that the name must keep off (dx: from its place to its middle)"""
    X = (np.arange(NX) + .5) * CELL + dx; Y = (np.arange(NY) + .5) * CELL; a = (X > x0 - w / 2) & (X < x1 + w / 2); b = (Y > y0 - h / 2) & (Y < y1 + h / 2); o[np.ix_(b, a)] += add
PX, PY = 18, 4                                                             # places outside the picture too, so many on each side: a name is followed until the last of it has gone out (note 285: it had been let go when half of it was out, and faded)
def round_(C): return np.pad(C, ((0, 0), (PY, PY), (PX, PX)), 'edge')
def inside(p): return np.clip(p // (NX + 2 * PX) - PY, 0, NY - 1), np.clip(p % (NX + 2 * PX) - PX, 0, NX - 1)      # (the place in the picture nearest to it)
@njit(cache=True)
def way(C, A, still, has, start, bx, away, F, Z):
    """the way of one name: C[k, y, x] what a place costs (calm()), A[k] the camera (a, b, x, y: picture = R(p - c) + middle), still[k] what a px of going over the map costs, bx: the name's box round its place (left, up, right, down). The place is kept in km, so that standing still is truly still.
    It goes out of the picture and comes in at its edge with the map for next to nothing; to fade out or in in the middle of the picture costs much (what the owner minds most, note 190), and so does every px over the map (283).
    F[k]: what it costs at that look to go, to come the first time and to come again in the middle of the picture; Z[k]: in a zoom, where a name may be carried along with the picture (its reach is longer and it costs evenly).
    Not there: -1 = it was not up yet, -2 = it was up and is gone; away[k]: what each look without it costs"""
    K, H, W = C.shape; INF = np.float32(1e9); N = H * W; S = np.full(N, INF); G = np.zeros((N, 2)); ox, oy = 960. + 16 * PX, 540. + 16 * PY; new = 0. ; gone = 1e9; frm = np.full((K, N), -9, np.int32); off = np.full((3, K), -9, np.int32); just = 1e9; P = np.zeros((K, N, 2), np.float32)
    for k in range(K):
        a, b, cx, cy = A[k]; q = a * a + b * b; S2 = np.full(N, INF); G2 = np.zeros((N, 2)); best = INF; bi = -1; out = INF; oi = -1; go, turn, again = F[k, 0], F[k, 1], F[k, 2]; rc = 6 if Z[k] else 3; far = 98. if Z[k] else 56.
        if not has[k]:
            for i in range(N):
                if S[i] < best: best = S[i]; bi = i
            v = new; off[0, k] = -1
            if gone < v: v = gone; off[0, k] = -2
            if just < v: v = just; off[0, k] = -3
            if best + .4 < v: v = best + .4; off[0, k] = bi
            new = v; gone = just = 1e9; off[1, k] = -2; off[2, k] = -3; S[:] = INF; continue
        for i in range(N):
            if S[i] >= INF: continue
            if S[i] < best: best = S[i]; bi = i
            dx, dy = G[i, 0] - cx, G[i, 1] - cy; x = ox + a * dx - b * dy; y = oy + b * dx + a * dy; ix, iy = int(np.floor(x / 16)), int(np.floor(y / 16))
            if (x + bx[2] < 16 * PX or x + bx[0] > 1920 + 16 * PX or y + bx[3] < 16 * PY or y + bx[1] > 1080 + 16 * PY) and S[i] < out: out = S[i]; oi = i      # (all of it is out of the picture: it has gone out with its land)
            if 0 <= ix < W and 0 <= iy < H:
                j = iy * W + ix; v = S[i] + C[k, iy, ix]
                if v < S2[j]: S2[j] = v; G2[j, 0] = G[i, 0]; G2[j, 1] = G[i, 1]; frm[k, j] = i
            for u in range(max(0, iy - rc), min(H, iy + rc + 1)):
                for w in range(max(0, ix - rc), min(W, ix + rc + 1)):
                    d = np.sqrt((w * 16 + 8 - x) ** 2 + (u * 16 + 8 - y) ** 2)
                    if d > far: continue
                    v = S[i] + C[k, u, w] + .25 + d * still[k] * (1. if Z[k] else 1. + max(0., d - 18.) / 18.); j = u * W + w
                    if v < S2[j]: S2[j] = v; ddx, ddy = w * 16 + 8. - ox, u * 16 + 8. - oy; G2[j, 0] = cx + (a * ddx + b * ddy) / q; G2[j, 1] = cy + (-b * ddx + a * ddy) / q; frm[k, j] = i
        c0 = new + (0. if k == 0 else turn); c1 = gone + again; f0 = -1 if c0 <= c1 else -2; c0 = min(c0, c1); e0 = new + .5; e1 = gone + 1.5; g0 = -1 if e0 <= e1 else -2; e0 = min(e0, e1)
        if k: pa, pb, px, py = A[k - 1]
        for u in range(H):
            for w in range(W):
                j = u * W + w; ddx, ddy = w * 16 + 8. - ox, u * 16 + 8. - oy; gx = cx + (a * ddx + b * ddy) / q; gy = cy + (-b * ddx + a * ddy) / q; v = c0 + C[k, u, w]; f_ = f0
                if k == 0 and start[0] > -1e8: v = C[k, u, w] + start[2] * min(start[3], 8. * max(0., np.sqrt(((gx - start[0]) * a) ** 2 + ((gy - start[1]) * a) ** 2) - 11.4))
                elif k:
                    x = 960 + pa * (gx - px) - pb * (gy - py); y = 540 + pb * (gx - px) + pa * (gy - py)
                    if (x + bx[2] < 0 or x + bx[0] > 1920 or y + bx[3] < 0 or y + bx[1] > 1080) and e0 + C[k, u, w] < v: v = e0 + C[k, u, w]; f_ = g0      # (it comes in at the edge with its land)
                if v < S2[j]: S2[j] = v; G2[j, 0] = gx; G2[j, 1] = gy; frm[k, j] = f_
        off[0, k] = -1; new += away[k] + (start[3] if k == 0 and start[0] > -1e8 else 0.); v = gone + away[k]; off[1, k] = -2
        if just + away[k] < v: v = just + away[k]; off[1, k] = -3
        gone = v; just = best + go + away[k]; off[2, k] = bi               # (once gone it is away for two steps at least: till the last of it is out of the picture, and then the first of it comes in elsewhere)
        if out + 1. + away[k] < just: just = out + 1. + away[k]; off[2, k] = oi
        S[:] = S2; G[:] = G2; P[k] = G2.astype(np.float32)
    o = np.full(K, -1, np.int32); m = INF; i = -1
    for j in range(N):
        if S[j] < m: m = S[j]; i = j
    for v, j in ((new, -1), (gone, -2), (just, -3)):
        if v <= m: m = v; i = j
    for k in range(K - 1, -1, -1):
        o[k] = i
        i = off[-i - 1, k] if i < 0 else frm[k, i]
    return o, P, m
SIDE = [('france', 1180, 2502, 'FRANCE', 1080, 904, 1530, 610), ('poland', 2185, 2185, 'NAZI GERMANY', 0, 0, 2236, 640), ('rashab', 2560, 3060, 'RUSSIAN EMPIRE', 1080, 1560, 2560, 1080)]                     # (1940: left of this line above this height, so that it goes down past “Vichy” and not over it; until the last frame given no lower than the last height)
BAND = [('france', 1300, 2480, 'SPAIN', 1080, 1080, 0, 1920), ('france', 4600, 4900, 'SPAIN', 690, 860, 0, 1920), ('chicago', 860, 2300, 'UNITED STATES', 600, 820, 560, 1000), ('mitteler_rebbe', 3850, 4790, 'RUSSIAN EMPIRE', 580, 770, 0, 1920), ('frierdiker_rebbe', 1230, 2090, 'POLAND', 300, 620, 0, 352), ('rr1930', 8500, 8850, 'UNITED STATES', 1080, 1080, 0, 1920), ('tzemach_tzedek', 2030, 3370, 'RUSSIAN EMPIRE', 145, 540, 0, 1920), ('tzemach_tzedek', 450, 1150, 'RUSSIAN EMPIRE', 260, 450, 0, 1920), ('alter_rebbe', 8690, 9030, 'POLAND–LITHUANIA', 700, 800, 430, 800), ('frierdiker_rebbe', 4830, 5290, 'SOVIET UNION', 430, 560, 780, 980), ('frierdiker_rebbe', 3110, 4470, 'SOVIET UNION', 600, 800, 1150, 1560), ('alter_rebbe', 12770, 14460, 'RUSSIAN EMPIRE', 260, 540, 0, 1920), ('alter_rebbe', 15840, 16730, 'RUSSIAN EMPIRE', 260, 540, 0, 1920), ('frierdiker_rebbe', 2346, 2635, 'SOVIET UNION', 112, 320, 1200, 1560), ('alter_rebbe', 7440, 8040, 'RUSSIAN EMPIRE', 220, 420, 1200, 1700), ('alter_rebbe', 7440, 8040, 'POLAND–LITHUANIA', 290, 450, 640, 1050), ('frierdiker_rebbe', 7540, 8090, 'SOVIET UNION', 500, 720, 1300, 1560), ('alter_rebbe', 11290, 11910, 'RUSSIAN EMPIRE', 560, 790, 0, 1920), ('alter_rebbe', 9300, 10020, 'RUSSIAN EMPIRE', 480, 660, 1330, 1660), ('rr1930', 10560, 11300, 'UNITED STATES', 690, 840, 960, 1104), ('maharash', 10, 1790, 'T’CHUM HAMOSHAV', 480, 760, 416, 660), ('alter_rebbe', 10510, 10660, 'POLAND–LITHUANIA', 0, 1088, 860, 1024), ('rr1930', 0, 60, 'LATVIA', 352, 400, 1376, 1440), ('chicago', 0, 490, 'UNITED STATES', 688, 768, 416, 560), ('rr1930', 0, 60, 'LITHUANIA', 960, 1008, 976, 1040), ('frierdiker_rebbe', 10440, 10613, 'LITHUANIA', 960, 1008, 976, 1040)]                     # (clip, from, to, name, height, height, side, side: by hand: in these frames the middle of the name between them)
WAIT = []                                                                  # (clip, from, to, name, height, height)
def clear(S, e, C, A, k_, vel):
    """the way made even can be drawn back over a town it had gone round (SOVIET UNION over “Niezhin”, 1928): there it is eased off again, softly, and only while the camera moves"""
    from scipy.ndimage import map_coordinates
    o, up = e; o = o.copy(); m_ = np.arange(len(S.fr)); go = np.clip((vel - 4) / 14, 0, 1); near = np.stack(np.meshgrid(np.arange(-5, 6), np.arange(-5, 6)), -1).reshape(-1, 2)
    d_ = np.r_[0, np.hypot(*np.diff(o, axis=0).T)] * np.hypot(*A[np.minimum(np.searchsorted(k_, m_), len(k_) - 1), :2].T); glide = (np.convolve((d_ > .3) & (d_ < 40), np.ones(7), 'same') > 3) & (np.convolve(d_ > 40, np.ones(41), 'same') == 0)      # (only where it is on its way over the map: a name that stands on the land stays put)
    for _ in range(5):
        num = np.zeros_like(o); den = np.zeros(len(o)); hit = 0
        for k, m in enumerate(k_):
            if not up[m] or go[m] < .3 or not glide[m]: continue
            a, b, cx, cy = A[k]; q = a * a + b * b; dx, dy = o[m] - (cx, cy); X, Y = 960 + a * dx - b * dy, 540 + b * dx + a * dy
            if not (0 <= X < 1920 and 0 <= Y < 1080): continue
            f = lambda x, y: map_coordinates(C[k].astype(np.float32), [np.clip(np.asarray(y) / 16 - .5, 0, C.shape[1] - 1), np.clip(np.asarray(x) / 16 - .5, 0, C.shape[2] - 1)], order=1)
            c = float(f([X], [Y])[0])
            if c < 4.5: continue
            x, y = X + near[:, 0] * 12, Y + near[:, 1] * 12; v = f(x, y) + .06 * np.hypot(x - X, y - Y); j = int(v.argmin())
            if c - v[j] < 2.5: continue
            ddx, ddy = x[j] - X, y[j] - Y; w = np.exp(-.5 * ((m_ - m) / 5.) ** 2); num += w[:, None] * ((a * ddx + b * ddy) / q, (-b * ddx + a * ddy) / q); den += w; hit += 1
        if not hit: break
        o += (num / np.maximum(den, 1.)[:, None]) * (go * .7)[:, None]
    return o, up
def prices(S, K, v, u):
    """what a px over the land costs at each look, and where a zoom is under way"""
    z = np.abs(S.zoom) * 500; z = np.array([z[max(0, m - EACH):m + 1].max() for m in K]); q = np.clip((z - 25) / 50, 0, 1) * np.clip((z / (v + 1) - .3) / .25, 0, 1); p = PULL + (STILL - PULL) * (1 - u); return p + (ZOOM - p) * q, q > .5
def fades(own, has, v, room, ch):
    """what it costs at each look to go, to come and to come again in the middle of the picture: more than anything else, but for where the land itself is new or goes to another while the camera stands"""
    a = own.sum((1, 2)).astype(float); d = np.r_[0, np.diff(a)] / np.maximum(np.maximum(a, np.r_[1, a[:-1]]), 1); near = lambda b: np.convolve(b, np.ones(5), 'same')[:len(a)] > 0 if len(a) > 5 else np.zeros(len(a), bool); s = v < 4; go = np.where(near((d < -.5) & s), BORN, np.where(near(ch > .12), FRONT_, NEVER)); come = np.where(near((d > .5) & s), BORN, np.where(near(ch > .12), FRONT_, NEVER)); return np.stack([go, come, come], 1)      # (a land that only grows keeps its name where it is: AUSTRIA in 1772)
def even(S, k_, g, on, vel, V, bx):
    """the way made smooth: spread over the camera's own movement, so that it stands still whenever the camera does. V: the camera at every look, bx: the name's box: it is up for as long as the picture's edge still cuts through it on its way out or in"""
    from scipy.ndimage import gaussian_filter1d as g1
    fr = S.fr; M = len(fr); u = np.r_[0, np.cumsum(np.minimum(vel, 240.)[1:] / 10. + 1e-4)]; o = np.zeros((M, 2)); up = np.zeros(M, bool); d = np.diff(np.r_[0, on.astype(int), 0]); seg = list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))
    if not seg: return None
    B = [0] + [(k_[a[1] - 1] + k_[b[0]]) // 2 for a, b in zip(seg, seg[1:])] + [M]
    for (a, b), m0, m1 in zip(seg, B, B[1:]):
        x, y = k_[a:b], g[a:b]; m = np.arange(m0, m1); w = np.stack([np.interp(m, x, y[:, j]) for j in (0, 1)], 1); v = u[m0:m1]; n = max(2, int((v[-1] - v[0]) / 4) + 1); q = np.linspace(v[0], v[-1], n)
        if n > 4 and np.ptp(w, 0).max() > .01:
            w0 = w; w = np.stack([np.interp(v, q, g1(np.interp(q, v, w[:, j]), SOFT, mode='nearest')) for j in (0, 1)], 1); z = np.r_[0, (vel[m0:m1] < 4).astype(int), 0]; R = [(c, e) for c, e in zip(np.nonzero(np.diff(z) == 1)[0], np.nonzero(np.diff(z) == -1)[0]) if e - c >= 10]; pin = []
            for c, e in R: h = np.median(w0[c:e], 0); pin += [(v[c], *(h - w[c:e].mean(0))), (v[e - 1], *(h - w[c:e].mean(0)))]; w[c:e] = w[c:e].mean(0)      # (where the camera stands the name stands too, in just the place found for it: the evening out had left it a little short of it)
            if pin:
                pin = np.array(pin); t = np.searchsorted(pin[:, 0], v, 'right'); a_, b_ = np.clip(t - 1, 0, len(pin) - 1), np.clip(t, 0, len(pin) - 1); r = np.clip((v - pin[a_, 0]) / np.maximum(pin[b_, 0] - pin[a_, 0], 1e-9), 0, 1)[:, None]; r = r * r * (3 - 2 * r); w = w + pin[a_, 1:] * (1 - r) + pin[b_, 1:] * r
        o[m0:m1] = w; e0, e1 = x[0], min(M, x[-1] + EACH); a_, b_, cx, cy = V[m0:m1].T; dx, dy = w[:, 0] - cx, w[:, 1] - cy; X, Y = 960 + a_ * dx - b_ * dy, 540 + b_ * dx + a_ * dy; bx_ = bx; bx = bx if np.ndim(bx) == 1 else bx[:, m0:m1]; see = (X + bx[2] > 0) & (X + bx[0] < 1920) & (Y + bx[3] > 0) & (Y + bx[1] < 1080); part = see & ((X + bx[0] < 0) | (X + bx[2] > 1920) | (Y + bx[1] < 0) | (Y + bx[3] > 1080))
        out = ~see | part; t = e1
        while t < m1 and t < e1 + 15 and not out[t - m0]: t += 1            # (a second or so more and it is at the edge: it goes out there, or comes in there, and does not fade on its way)
        if t < m1 and out[t - m0]: e1 = t
        t = e0
        while t > m0 and t > e0 - 15 and not out[t - 1 - m0]: t -= 1
        if t > m0 and out[t - 1 - m0]: e0 = t
        while e1 < m1 and part[e1 - m0]: e1 += 1
        while e0 > m0 and part[e0 - 1 - m0]: e0 -= 1
        if e1 < m1 and not see[e1 - m0]: e1 = min(m1, e1 + 2)              # (a look or two past the edge, so that the last of it is gone)
        if e0 > m0 and not see[e0 - 1 - m0]: e0 = max(m0, e0 - 2)
        up[e0:e1] = True; bx = bx_
    return o, up
def report(S, K, N, R):
    vk = np.array([np.hypot(S.pan, np.abs(S.zoom) * 500)[m] for m in K]); far = sum(1 for k in range(len(K)) if vk[k] < 4 for i, q in R[k].items() if q[0] and q[1] > q[2] + 2.6); print('in pictures that stand: names far from a good place', round(far * EACH / 10), 's, not there though there is room', round(sum(1 for k in range(len(K)) if vk[k] < 4 for q in R[k].values() if not q[0] and q[2] < 1.) * EACH / 10), 's')
    def spans(b): d = np.diff(np.r_[0, b.astype(int), 0]); return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))
    def at(k): f = int(S.fr[K[k]]); c = int(S.ci[K[k]]); return f'{S.F[c].clip}:{f - int(S.n0[c])}'
    tot = bad_ = 0
    for i in N:
        V = np.array([R[k].get(i, (0, 99, 99, 0, 0, 0, 0)) for k in range(len(K))], float); on = V[:, 0] > 0; tot += on.sum(); n = co.NAMES[i][2].replace('\n', ' ')
        for what, b in (('off its land', on & (V[:, 3] - V[:, 4] > .04)), ('over the sea', on & (V[:, 4] > .12)), ('not in the best place', on & (V[:, 1] > V[:, 2] + 1.1)), ('not named though there is room', ~on & (V[:, 2] < 1.))):
            for a, e in spans(b):
                if e - a < (4 if what[:9] != 'not named' else 14): continue
                bad_ += (e - a) * (what[:9] != 'not named'); j = a + int(np.argmax((V[a:e, 1] - V[a:e, 2]) if 'best' in what else V[a:e, 3])); print(f'{n:28s} {what:30s} {at(a):>22s} {(e - a) * EACH / 10:5.1f} s  worst {at(j)}  out {V[j, 3]:.2f} sea {V[j, 4]:.2f} cost {V[j, 1]:.1f} best {V[j, 2]:.1f}')
    print('names on the picture', round(tot * EACH / 10), 's, at fault', round(bad_ * EACH / 10), 's')
NUDGE = []                                                                 # (clip, from, to, over so many frames after, name, right, down): by eye, in the finished video: from frame to frame this name stands so many pixels further right and down, and goes over to its own way after, while the camera moves
def nudge(o):
    import film
    for c, f0, f1, n_, n, dx, dy in NUDGE:
        if c not in list(o['clips']): continue
        F = film.Film(c); f = o['fr'] - int(o['n0'][list(o['clips']).index(c)]); m = np.nonzero((f >= f0) & (f < f1 + n_))[0]; u = np.clip((f[m] - f1) / n_, 0, 1); u = 1 - u * u * (3 - 2 * u)
        for k in [k for k in o if k[0] == 'w' and k[1:].startswith(n + '|')]:
            w = o[k].copy(); r, s = F.cam[f[m], 3], F.sc[f[m]]; w[m] += (np.stack([np.cos(r) * dx + np.sin(r) * dy, -np.sin(r) * dx + np.cos(r) * dy], 1) * (u / s)[:, None]).astype(np.float32); o[k] = w
def peeks(e, V, bx):
    """a name that would only look in at the picture's edge and go out again, never seen whole (half of RUSSIAN EMPIRE at the top, 1753), is left out"""
    if e is None: return e
    g, up = e; up = up.copy(); d = g - V[:, 2:]; X, Y = 960 + V[:, 0] * d[:, 0] - V[:, 1] * d[:, 1], 540 + V[:, 1] * d[:, 0] + V[:, 0] * d[:, 1]; f = np.clip(np.minimum(X + bx[2], 1920) - np.maximum(X + bx[0], 0), 0, None) * np.clip(np.minimum(Y + bx[3], 1080) - np.maximum(Y + bx[1], 0), 0, None) / ((bx[2] - bx[0]) * (bx[3] - bx[1])); q = up & (f > 0); z = np.diff(np.r_[0, q.astype(int), 0])
    for a, b in zip(np.nonzero(z == 1)[0], np.nonzero(z == -1)[0]):
        if f[a:b].max() < .85 and a > 0 and b < len(up): up[a:b] = False
    return g, up
def main(part, check=False):
    exec(os.environ.get('TRY', ''), globals())                          # (TRY='PULL = .4; FADES[0] = 90': other values, for trying out)
    import time, names_plan as NP, film, fronts as fr, civil; t0 = time.time(); fp, co.AGAIN_OFF = film.FRONTS, True; W0 = dict(film.FRONTS); os.environ['NOWAYS'] = '1'; S = NP.Part(part); L = Land(S); J = json.load(open(f'{HERE}/names_plan/part{part}.json'))
    for F in S.F:
        d = np.asarray(F.date, float); FRONT[F.clip] = [fr.Front(w, d) for w in W0.get(F.clip, [])]; CIVIL[F.clip] = civil.Front(d, F.clip) if F.area == 'east' else None
    K = np.arange(0, S.M, EACH); vel = np.hypot(S.pan, np.abs(S.zoom) * 500); N = [i for i, q in enumerate(co.NAMES) if q[2][:5] not in WAR and i < co.FIRST_AGAIN and ((S.day >= q[0]) & (S.day < q[1])).any()]; who = {i: L.who(i) for i in N}; F0 = S.F[0]; box = {}
    N = [i for i in N if who[i] or co.NAMES[i][2] == 'GERMANY' or co.NAMES[i][2].startswith(('T’CHUM', 'GERMAN AND'))]
    E = {}
    for i in N: q = F0.N[i]; t = co.lines(q[2]); w = max(F0.w(v, 'm', q[5], q[6]) for v in t); h = q[5] * 1.35 * len(t) - q[5] * .2; al = q[7] if len(q) > 7 else 'c'; box[i] = (w, h, -w / 2 if len(al) == 1 else F0.w(al, 'm', q[5], q[6]) / 2 - w); E[i] = edge(*box[i])
    L.box = box
    print('part', part, len(N), 'names', len(K), 'steps', round(time.time() - t0, 1), 's', {co.NAMES[i][2]: who[i] for i in N if who[i] is None}, flush=True)
    it = {q['name']: q for q in S.items if not q['land']}; T = []                    # the towns' names as they stand in the present plan
    for n, v in J['towns'].items():
        if n not in it: continue
        up = np.zeros(S.M, bool)
        for a, b, *_ in v['on']: up |= (S.fr >= a - 20) & (S.fr < b + 20)
        T.append((it[n], v['side'], up & it[n]['on']))
    war = [q for q in S.items if q['land'] and q['name'][:5] in WAR]
    put_ = {}
    if check:
        z = np.load(FILE(part), allow_pickle=False)
        for i in N:
            w = f'w{co.NAMES[i][2]}|{co.NAMES[i][0]}'.replace('\n', '~'); up = np.zeros(S.M, bool)
            for a, b, *_ in next((v['on'] for v in J['lands'].values() if v['name'] == co.NAMES[i][2] and v['d'][0] == co.NAMES[i][0]), []): up |= (S.fr >= a + 20) & (S.fr < b - 20)
            if w in z.files: put_[i] = z[w], up
    tw = S.title[:, 2].copy(); q_ = np.r_[0, (vel < 4).astype(int), 0]      # (the date beside it grows and shrinks: while the camera stands a name keeps off the longest of them, or it would come and go with the date)
    for c, e in zip(np.nonzero(np.diff(q_) == 1)[0], np.nonzero(np.diff(q_) == -1)[0]): tw[max(0, c - 10):e + 10] = np.maximum(tw[max(0, c - 10):e + 10], S.title[c:e, 2].max())
    global _one
    def _one(m):
        A = [i for i in N if co.NAMES[i][0] <= S.day[m] < co.NAMES[i][1]]; own, sea = L.look(m, A, who); o = {}; pts = S.P[S.o[m]:S.oi[m]] if len(S.P) else np.zeros((0, 2))
        for i in A:
            w, h, x0 = box[i]; mid = None if L.part[i] else L.middle(i, who[i], S.day[m])
            if mid is not None: f_ = S.fr[m]; a, b = np.cos(S.rot[f_]) * S.sc[f_], np.sin(S.rot[f_]) * S.sc[f_]; gx, gy = mid[0] - S.ck[f_][0], mid[1] - S.ck[f_][1]; mid = 960 + a * gx - b * gy, 540 + b * gx + a * gy, mid[2] * S.sc[f_], mid[3] * S.sc[f_], mid[4] * S.sc[f_] ** 2
            C = costs(own[i], sea, w, h, x0, F0.N[i][5] > 23, mid)
            if C is None: continue
            dx = x0 + w / 2; C += 30. * E[i] if check else 0
            for q, sd, up in T:
                if not up[m]: continue
                b = q['B'][q['bi'][m], sd]; X, Y, r = q['X'][m], q['Y'][m], q['r'][m] + 2; big = q['kd'][m] < 3 or q['here'][m]
                if X + b[2] < -20 or X + b[0] > 1940 or Y < -40 or Y > 1120: continue
                block(C, X + b[0], Y + b[1], X + b[2], Y + b[3], w + 26, h + 12, dx, 18. if big else 1.); block(C, X - r, Y - r, X + r, Y + r, w + 26, h + 12, dx, 18. if big else 2.5); block(C, X + b[0], Y + b[1], X + b[2], Y + b[3], w + (110 if big else 84), h + (84 if big else 44), dx, .5 if big else .1); block(C, X - r, Y - r, X + r, Y + r, w + (100 if big else 60), h + (84 if big else 40), dx, .3 if big else .1)
            for q in war:
                if q['ok'][m] and q['on'][m]: b = q['B'][0, 0]; block(C, q['X'][m] + b[0], q['Y'][m] + b[1], q['X'][m] + b[2], q['Y'][m] + b[3], w + 40, h + 20, dx, 9.)
            block(C, *S.title[m][:2], tw[m], S.title[m][3], w + 20, h + 20, dx, 12.); block(C, *S.title[m][:2], tw[m], S.title[m][3], w + 120, h + 70, dx, .8)
            if S.cap[m][0] > -1e5: block(C, *S.cap[m], w + 30, h + 20, dx, 12.); block(C, *S.cap[m], w + 90, h + 64, dx, .7)
            if len(pts):                                               # (his way: not through the name)
                g = np.zeros((1080 // Q, 1920 // Q), np.float32); p = np.round(pts / Q).astype(int); p = p[(p[:, 0] >= 0) & (p[:, 0] < g.shape[1]) & (p[:, 1] >= 0) & (p[:, 1] < g.shape[0])]; g[p[:, 1], p[:, 0]] = 1; z = cv2.dilate(g, np.ones((max(1, int((h + 12) / Q)) | 1, max(1, int((w + 18) / Q)) | 1), np.uint8)); X = np.clip(((np.arange(NX) + .5) * CELL + dx) / Q, 0, g.shape[1] - 1).astype(int); Y = np.clip((np.arange(NY) + .5) * CELL / Q, 0, g.shape[0] - 1).astype(int); z = z * 10. + .35 * cv2.dilate(g, np.ones((int((h + 50) / Q) | 1, int((w + 60) / Q) | 1), np.uint8)); C += z[np.ix_(Y, X)]
            if check:                                                  # (what is really on the picture, measured: the share of the name's box off its own land, over the sea, and what its place costs beside the best there is)
                if i not in put_: continue
                a, b, cx, cy = np.cos(S.rot[S.fr[m]]) * S.sc[S.fr[m]], np.sin(S.rot[S.fr[m]]) * S.sc[S.fr[m]], *S.ck[S.fr[m]]; gx, gy = put_[i][0][m] - (cx, cy); X, Y = 960 + a * gx - b * gy, 540 + b * gx + a * gy; x_, y_ = int(np.clip(X // CELL, 0, NX - 1)), int(np.clip(Y // CELL, 0, NY - 1)); q = [int(round(v / Q)) for v in (X + x0, Y - h / 2 + 3, X + x0 + w, Y + h / 2 - 3)]; q = max(0, q[0]), max(0, q[1]), max(0, q[2]), max(0, q[3]); z, s_ = own[i][q[1]:q[3] + 1, q[0]:q[2] + 1], sea[q[1]:q[3] + 1, q[0]:q[2] + 1]
                o[i] = bool(put_[i][1][m]), float(C[y_, x_]), float(C.min()), float((1 - z).mean()) if z.size else 1., float((s_ * (1 - z)).mean()) if z.size else 1., X, Y; continue
            o[i] = np.clip(C, 0, 60).astype(np.float16), cv2.resize(own[i] * 255, (96, 54), interpolation=cv2.INTER_AREA), mid, dx
        return o
    if os.environ.get('LOOKAT'):                                       # (LOOKAT=CLIP:FRAME=NAME: the costs of every place at one look, for finding out why a name stands where it stands)
        c, f, n = os.environ['LOOKAT'].replace('=', ':').split(':'); m = int(np.searchsorted(S.fr, int(S.n0[S.clips.index(c)]) + int(f))); r = _one(m)
        for i, v in r.items():
            if co.NAMES[i][2].startswith(n): print(co.NAMES[i][2], box[i], *(v if check else ())); np.save('/dev/shm/lookat.npy', v[0]) if not check else 0
        return
    import multiprocessing as mp
    keep = os.environ.get('LOOKS')                                     # (LOOKS=FILE: what was looked at is kept there and used again, for trying out way() alone)
    if keep and os.path.exists(keep) and not check: R = pickle.load(open(keep, 'rb'))
    else:
        with mp.get_context('fork').Pool(4) as ex: R = ex.map(_one, [int(m) for m in K], chunksize=40)
        if keep and not check: pickle.dump(R, open(keep, 'wb'), 4)
    print('looked at', round(time.time() - t0, 1), 's', flush=True)
    if check: report(S, K, N, R); return
    ck, sc, rot = S.ck[S.fr[K]], S.sc[S.fr[K]], S.rot[S.fr[K]]; A = np.stack([np.cos(rot) * sc, np.sin(rot) * sc, ck[:, 0], ck[:, 1]], 1); v = np.array([vel[max(0, m - EACH):m + 1].max() for m in K]); u = np.clip((v - 8) / 50, 0, 1); still, zoomed = prices(S, K, v, u); D = {}; E_ = {}; put = {}; V = np.stack([np.cos(S.rot[S.fr]) * S.sc[S.fr], np.sin(S.rot[S.fr]) * S.sc[S.fr], *S.ck[S.fr].T], 1); rep = []; drift = {}
    word = {i: next((j for j in N if co.NAMES[j][2] == F0.N[i][7] and co.NAMES[j][1] == co.NAMES[i][0]), None) for i in N if len(F0.N[i]) > 7}; word = {i: j for i, j in word.items() if j is not None}
    for i in sorted(N, key=lambda i: (-F0.N[i][5] * (1.3 if co.NAMES[i][2].startswith(('RUSS', 'SOV', 'RED')) else 1), co.NAMES[i][0])):
        if i in word.values(): continue
        if i in word:                                                  # (GERMANY and NAZI GERMANY are one name on one spot, note 241: that spot is found for both together, or NAZI GERMANY would lie where only GERMANY was good)
            for q in R:
                if word[i] in q: z_ = q.pop(word[i]); q.setdefault(i, z_)
        ks = [k for k in range(len(K)) if i in R[k]]
        while len(ks) > 6 and co.NAMES[i][2].startswith('GERMAN AND') and (R[ks[0]][i][0] + 30 * E[i]).min() > 2.2: ks = ks[1:]        # (it waits till there is room for it: GERMAN AND AUSTRIAN ARMIES stood across the front, August 1915)
        if len(ks) < 6: continue
        k0, k1 = ks[0], ks[-1] + 1; w, h, x0 = box[i]; C = np.full((k1 - k0, NY, NX), 60., np.float32); has = np.zeros(k1 - k0, bool)
        own = np.zeros((k1 - k0, 54, 96), np.uint8)
        mids = [None] * (k1 - k0); dxs = np.full(k1 - k0, x0 + w / 2)
        for k in ks: C[k - k0], own[k - k0], mids[k - k0], dxs[k - k0] = R[k].pop(i); has[k - k0] = True
        far, want, sure = middling(own, mids, dxs, w, h); C += far      # (sure: its middle is well in the picture: then it is wanted however near one sees it before or after)
        a_ = own.sum((1, 2)).astype(float); c_ = grey_closing(a_, 13) if len(a_) > 13 else a_; last_ = 0      # (a land that is gone for a moment and back again while the camera stands, ROMANIA in February 1918: its name waits where it is)
        for k in range(k1 - k0):
            if v[k0 + k] < 4 and a_[k] < .85 * c_[k] and k: C[k], own[k], has[k] = C[last_], own[last_], has[last_]
            else: last_ = k
        ch = np.r_[0, np.abs(np.diff(own.astype(np.int16), axis=0)).sum((1, 2)) / 255. / np.maximum(1, own[1:].sum((1, 2)) / 255.)] * has * np.r_[False, has[:-1]] * (v[k0:k1] < 3); ch = uniform_filter1d(np.minimum(ch, .02), 9, mode='constant') * 100 / EACH      # (how much of its land changes hands, percent a tenth of a second; what changes at one stroke is no front: the T'chum ends, and RUSSIAN EMPIRE waits for the camera)
        for k in ks:                                                   # (names set down before it)
            for b in put.get(k, ()): block(C[k - k0], *b, w + 44, h + 20, x0 + w / 2, 14.)
        for c_, f0, f1, n_, y0, y1 in WAIT:                            # (by hand, where the way found is not the best to look at: this name stays between these heights so long)
            if co.NAMES[i][2] == n_ and c_ in S.clips:
                fr_ = S.fr[K[k0:k1]] - int(S.n0[S.clips.index(c_)]); z = np.nonzero((fr_ >= f0) & (fr_ < f1))[0]; C[z, :y0 // CELL] += 30; C[z, y1 // CELL:] += 30
        for c_, f0, f1, n_, y0, y1, x_0, x_1 in BAND:
            if co.NAMES[i][2] == n_ and c_ in S.clips: fr_ = S.fr[K[k0:k1]] - int(S.n0[S.clips.index(c_)]); z = np.nonzero((fr_ >= f0) & (fr_ < f1))[0]; C[z, :y0 // CELL] += 30; C[z, y1 // CELL:] += 30; C[z, :, :x_0 // CELL] += 30; C[z, :, x_1 // CELL:] += 30
        for c_, f0, f1, n_, y_, x_, f2, z_ in SIDE:
            if co.NAMES[i][2] == n_ and c_ in S.clips: fr_ = S.fr[K[k0:k1]] - int(S.n0[S.clips.index(c_)]); C[np.nonzero((fr_ >= f0) & (fr_ < f1))[0], :y_ // CELL, x_ // CELL + 1:] += 30; C[np.nonzero((fr_ >= f0) & (fr_ < f2))[0], z_ // CELL + 1:] += 30
        st = still[k0:k1].copy()
        for c_, f0, f1, n_, y0, y1 in WAIT:
            if co.NAMES[i][2] == n_ and c_ in S.clips: fr_ = S.fr[K[k0:k1]] - int(S.n0[S.clips.index(c_)]); st[(fr_ >= f1) & (fr_ < f1 + 75)] = np.minimum(st[(fr_ >= f1) & (fr_ < f1 + 75)], .02)
        st = np.minimum(st, np.where((ch > .12) & (v[k0:k1] < 3) & (co.NAMES[i][2] != 'GERMANY'), DRIFT, 999.)); drift.setdefault(i, np.zeros(len(K)))[k0:k1] = np.clip(ch / .12, 0, 1) * 60; j0 = next((j for j in D if co.NAMES[j][1] == co.NAMES[i][0] and who[j] == who[i] and np.hypot(*(np.array(F0.N[j][3:5]) - np.array(F0.N[i][3:5]))) < 900 and D[j][1][max(0, k0 - 2)]), None); prev = D[j0] if j0 is not None else None; start = np.array((*prev[0][max(0, k0 - 1)], 60. if len(F0.N[i]) > 7 or co.NAMES[j0][2] == co.NAMES[i][2] else 1., SAME * (8 if co.NAMES[j0][2] == co.NAMES[i][2] else 1)) if prev else (-1e9, -1e9, 1., 0.), float); before = next((j for j in D if prev and D[j] is prev), None)      # (NAZI GERMANY is GERMANY with a word more: that word never moves, note 241)
        room = own.sum((1, 2)) / 255. * 400 / (w * h); bx = np.array((x0, -h / 2, x0 + w, h / 2)); C_ = C; WET_ = offland(own, w, h, x0, sc[k0:k1]); nd = np.maximum(need(own, sc[k0:k1]) * want, sure) * (1 - .7 * np.clip((v[k0:k1] - 20) / 80, 0, 1)); C = calm(C, edge(w, h, x0, own.sum((1, 2)) / 255. / 5184.), v[k0:k1], nd, whole(own, mids)) + WETS * WET_ * (uniform_filter1d(np.float64(ch > .12), 9, mode='constant') < 1e-6)[:, None, None]      # (not where a front takes its land away: there it stays as long as it can)
        p, P, val = way(round_(C), A[k0:k1], st, has, start, bx, AWAY * (.08 + .92 * nd) * (1 + whole(own, mids)) * np.where(room > ROOM, 2. if F0.N[i][5] <= 19 else 4.5 if co.NAMES[i][2] in ('RUSSIAN EMPIRE', 'RUSSIA', 'SOVIET UNION', 'RED ARMY') else 3., 0.), fades(own, has, v[k0:k1], room, ch), zoomed[k0:k1])      # (a small country at the picture's side goes without its name sooner than have it hang over the sea)
        if os.environ.get('DUMPWAY') == f'{co.NAMES[i][2]}|{co.NAMES[i][0][:4]}': np.savez('/dev/shm/dumpway.npz', C=C.astype(np.float16), ch=ch, st=st, k0=k0, K=K, p=p, g=P[np.arange(len(p)), np.maximum(p, 0)], A=A[k0:k1]); print('dumped', flush=True); return
        g = np.zeros((k1 - k0, 2)); on = p >= 0; g[on] = P[np.nonzero(on)[0], p[on]]; G_ = np.zeros((len(K), 2)); O_ = np.zeros(len(K), bool); G_[k0:k1] = g; O_[k0:k1] = on; iy, ix = inside(p); c = np.array([C_[k, iy[k], ix[k]] if on[k] else np.nan for k in range(k1 - k0)]); D[i] = (G_, O_)
        if os.environ.get('REGRET'): CE = C_ + 30. * edge(w, h, x0)[None]; j_ = CE.reshape(len(C_), -1).argmin(1); REG[i] = (K[k0:k1], v[k0:k1], c, CE.min((1, 2)), np.stack([ix, iy], 1) * CELL + CELL / 2 + (x0 + w / 2, 0), np.stack([j_ % NX, j_ // NX], 1) * CELL + CELL / 2 + (x0 + w / 2, 0), on, nd)
        vl = np.maximum(vel, np.interp(np.arange(S.M), K, drift[i])); e = even(S, K, G_, O_, vl, V, bx); E_[i] = e if e is None or not EASE else clear(S, e, C_, A[k0:k1], K[k0:k1], vel)
        E_[i] = peeks(E_[i], V, bx); e = E_[i]
        if before is not None and E_[before] is not None and e is not None and e[1].any():      # (the same land under a new name: to the pixel where the old one stood, where it was given nearly that place)
            m = int(np.argmax(e[1])); n = m + int(np.argmin(np.r_[e[1][m:], False])); d = E_[before][0][max(0, m - 1)] - e[0][m]
            if np.hypot(*d) * S.sc[S.fr[m]] < 24: e[0][m:n] += d
        if E_[i] is not None and False:                                # (its coming in and going out at the picture's edge are drawn out in even(): not to where it would hang over the sea)
            g_, up = E_[i]; dg = g_ - V[:, 2:]; X, Y = 960 + V[:, 0] * dg[:, 0] - V[:, 1] * dg[:, 1], 540 + V[:, 1] * dg[:, 0] + V[:, 0] * dg[:, 1]; see = (np.minimum(X + bx[2], 1920) - np.maximum(X + bx[0], 0)) / w > .5; see &= (Y > 0) & (Y < 1080); bad = np.zeros(S.M, bool)
            for k in range(len(K)):
                m0, m1 = K[k], min(S.M, K[k] + EACH)
                if not up[m0:m1].any() or not see[m0]: continue
                bad[m0:m1] = (WET_[k - k0, int(np.clip(Y[m0] // CELL, 0, NY - 1)), int(np.clip((X[m0]) // CELL, 0, NX - 1))] > .6) if k0 <= k < k1 and has[k - k0] else True
            d = np.diff(np.r_[0, up.astype(int), 0]); up = up.copy()
            for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
                if bad[a:b].mean() > .9: up[a:b] = False; continue
                while a < b and bad[a]: up[a] = False; a += 1
                while b > a and bad[b - 1]: up[b - 1] = False; b -= 1
            E_[i] = g_, up
        if i in word:
            j = word[i]; new = S.day >= co.NAMES[i][0]; new_ = new[K]
            if E_[i] is not None: g_, up = E_[i]; E_[j] = g_, up & ~new; E_[i] = g_, up & new
            else: E_[j] = None
            D[j] = G_, O_ & ~new_; D[i] = G_, O_ & new_
        for k in np.nonzero(O_)[0]:
            a, b, cx, cy = A[k]; dx, dy = G_[k] - (cx, cy); X, Y = 960 + a * dx - b * dy + x0, 540 + b * dx + a * dy; put.setdefault(k, []).append((X, Y - h / 2, X + w, Y + h / 2))
        rep.append((co.NAMES[i][2].replace('\n', ' '), co.NAMES[i][0][:4], 'there', round(on.sum() * EACH / 10), 'of', round(has.sum() * EACH / 10), 's; comes', int((np.diff(np.r_[0, on.astype(int)]) == 1).sum()), 'cost', round(float(np.nanmean(c)), 2) if on.any() else '', 'worst', round(float(np.nanpercentile(c, 97)), 1) if on.any() else ''))
    o = dict(clips=np.array(S.clips), n0=np.array(S.n0), fr=S.fr)
    for i, (g, on) in D.items():
        e = E_[i]
        if e is None: continue
        key = f'{co.NAMES[i][2]}|{co.NAMES[i][0]}'.replace('\n', '~'); o['w' + key] = np.round(e[0], 2).astype(np.float32); o['u' + key] = e[1]; j = np.r_[0, np.hypot(*np.diff(e[0], axis=0).T), 0] * np.r_[S.sc[S.fr], 1]; j = (j[:-1] > 48) | (j[:-1] > 5) & (np.r_[0, j[:-2]] < 1) & (j[1:] < 1); o['c' + key] = np.convolve(j, np.ones(3), 'same') > 0      # (where it stands at another place at once: it must be gone from the picture there, names_plan.py)
    if os.environ.get('REGRET'): pickle.dump(REG, open(os.environ['REGRET'], 'wb'))      # (for tools/scratch/regret.py)
    nudge(o); np.savez_compressed(os.environ.get('WAYS_TO', FILE(part)), **o); print('\n'.join(' '.join(map(str, r)) for r in rep)); print('done', round(time.time() - t0, 1), 's', os.path.getsize(os.environ.get('WAYS_TO', FILE(part))) >> 10, 'KB')
if __name__ == '__main__': main(int(sys.argv[1]), 'check' in sys.argv)
