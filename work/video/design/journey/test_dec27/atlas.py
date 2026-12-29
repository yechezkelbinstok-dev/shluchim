# The film's map, drawn afresh for every frame from the source data at the picture's own scale: nothing is a fixed picture enlarged.
# view: centre (lon, lat), scale (screen px a km), turn (radians), size. Ground: shade.py's mosaics; coast: OpenStreetMap's land; borders: OpenHistoricalMap.
import os, json, math, pickle, numpy as np, cv2, skia
import prep_common as pc
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad') + '/atlas'
NE2 = D + '/../jw/design/ne/NE2_HR_LC_SR_W_DR.tif'
def soft(h, a): c = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return skia.Color(*[round(255 - (255 - v) * a) for v in c])
def path(polys):
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for q in polys:
        for r in q: p.addPoly([skia.Point(float(a), float(b)) for a, b in r], True)
    return p
def bysize(polys, size):
    """lakes and islands by size (each class twice as big, km2; prep.py sizes: one size for all the levels): the small ones come in as the camera nears, so that a wide picture has no crumbs on it, and none comes at once"""
    o = {}
    for q, a in zip(polys, size): o.setdefault(int(math.floor(math.log2(max(float(a), 1e-4)))), []).append(q)
    return dict(sorted(o.items()))
def grow(k, sc, a, b): return min(1., max(0., (2. ** k * sc * sc - a) / b))      # how much of a lake or island of a class is there: from a square px to a + b
def part(a, w): return 1 - (1 - a) ** w                                          # a line drawn twice over, at two levels: each one's strength, so that both together have the strength a
def lpath(lines):
    p = skia.Path()
    for l in lines: p.addPoly([skia.Point(float(a), float(b)) for a, b in l], False)
    return p
class Near:
    """lines, or whole shapes, of which only those by the picture are handed to the pen (the rest could not be seen, and took most of the time)"""
    def __init__(s, lines, whole=False):
        s.whole = whole; s.L = lines; s.got = None
        if whole: s.B = np.array([(*np.min(q[0], 0), *np.max(q[0], 0)) for q in lines], float).reshape(-1, 4)
        else: s.P = np.concatenate([np.asarray(l, float) for l in lines] or [np.zeros((0, 2))]); n = np.cumsum([len(l) for l in lines]); s.ok = np.ones(max(0, len(s.P) - 1), bool); s.ok[n[:-1] - 1] = False; s.lo, s.hi = np.minimum(s.P[:-1], s.P[1:]), np.maximum(s.P[:-1], s.P[1:])
    def __call__(s, cx, cy, r):
        """the path round (cx, cy) as far as r km; kept until the camera has gone on"""
        if s.got and abs(cx - s.got[0]) + r < s.got[2] and abs(cy - s.got[1]) + r < s.got[2] and s.got[2] < 3.2 * r: return s.got[3]
        R = 1.5 * r; a, b = np.array([cx - R, cy - R]), np.array([cx + R, cy + R])
        if s.whole: p = path([s.L[i] for i in np.nonzero((s.B[:, 0] < b[0]) & (s.B[:, 2] > a[0]) & (s.B[:, 1] < b[1]) & (s.B[:, 3] > a[1]))[0]])
        else:
            m = np.r_[False, s.ok & (s.lo < b).all(1) & (s.hi > a).all(1), False]; e = np.nonzero(np.diff(m.astype(np.int8)))[0]; p = skia.Path()
            for i, j in zip(e[::2], e[1::2]): p.addPoly([skia.Point(x, y) for x, y in s.P[i:j + 1].tolist()], False)
        s.got = (cx, cy, R, p); return p
OUT = [False]
def wide(area, cx, cy, sc):
    """does the picture run out of the box where the map is drawn at its finest (km, px a km)? Then the level before it is used"""
    b = [v[1] for v in pc.LOD[area].values() if isinstance(v, tuple)]; r = 1110 / sc; OUT[0] = False
    if b: (x0, x1), (y0, y1) = pc.ll2(np.array(b[0][::2], float), np.array(b[0][1::2], float), area); OUT[0] = bool(cx - r < x0 or cx + r > x1 or cy - r < y1 or cy + r > y0)
def levels(area, cx, cy, sc):
    """the levels of detail a picture is drawn at, and how much of each: the finer comes in over a stretch of the zoom, never at once (notes 195, 197)"""
    ez = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1., max(0., u))); A = pc.LOD[area]; ks = sorted(k for k, v in A.items() if not isinstance(v, tuple)); i = next((i for i, k in enumerate(ks) if k >= sc * .98), len(ks) - 1); w = ez((sc / ks[i] - .84) / .14); n = ks[i + 1] if i + 1 < len(ks) else None
    if n is None and w > 0:
        for k, v in A.items():
            if isinstance(v, tuple): b = v[1]; (x0, x1), (y0, y1) = pc.ll2(np.array(b[::2], float), np.array(b[1::2], float), area); r = 1110 / sc; n = k; w *= ez(min(cx - r - x0, x1 - cx - r, cy - r - y1, y0 - cy - r) * sc / 200)
    return [(ks[i], 1.)] if n is None or w < .004 else [(n, 1.)] if w > .996 else [(ks[i], 1 - w), (n, w)]
def most(lv): return max(lv, key=lambda v: v[1])[0]
def level(area, sc): ks = sorted(k for k, v in pc.LOD[area].items() if not (OUT[0] and isinstance(v, tuple))); return next((k for k in ks if k >= sc * 0.98), ks[-1])
import numba as nb
@nb.njit(cache=True)
def _tint(cs, m, o):                                                   # the land's colour, softened, times its relief
    for y in range(o.shape[0]):
        for x in range(o.shape[1]):
            b, g, r = cs[y, x, 0] / nb.float32(255), cs[y, x, 1] / nb.float32(255), cs[y, x, 2] / nb.float32(255); L = nb.float32(.114) * b + nb.float32(.587) * g + nb.float32(.299) * r; q = m[y, x]
            for k, v in ((0, b), (1, g), (2, r)):
                v = (v * nb.float32(.7) + L * nb.float32(.3)) * nb.float32(0.70 / 0.62) * nb.float32(.55) + _P1[k]; o[y, x, k] = (v * nb.float32(.9) + _P2[k]) * q
_P1, _P2 = tuple(np.float32(v * .45) for v in (.75, .79, .82)), tuple(np.float32(v) for v in (.086, .088, .089)); _W1, _W2 = tuple(np.float32(v) for v in (.74, .65, .53)), tuple(np.float32(v) for v in (.82, .76, .66))
@nb.njit(cache=True)
def _lay(G, t, a, near, o):                                            # the countries' colours on the land, and the water round it
    I = nb.float32(1)
    for y in range(o.shape[0]):
        for x in range(o.shape[1]):
            q, n = a[y, x], near[y, x]
            for k in range(3): l = min(max(G[y, x, k] * t[y, x, k] / nb.float32(255), nb.float32(0)), I); o[y, x, k] = l * q + (_W1[k] * (I - n) + _W2[k] * n) * (I - q)
@nb.njit(cache=True)
def _top(o, v, r):                                                     # the lines and names (colour times strength) over it
    I = nb.float32(1)
    for y in range(o.shape[0]):
        for x in range(o.shape[1]):
            q = I - v[y, x, 3] / nb.float32(255)
            for k in range(3): r[y, x, k] = np.uint8(min(max(o[y, x, k] * q * nb.float32(255) + v[y, x, k], nb.float32(0)), nb.float32(255)))
class Atlas:
    def __init__(s, area='east'):
        pc.AREA = area; s.area = area; s.J = {int(k): v for k, v in json.load(open(f'{D}/shade/shade.json')).items()}; s.M = {(z, q[0]): np.load(f'{D}/shade/{q[0]}_{z}.npy', mmap_mode='r') for z, v in s.J.items() for q in v}
        q = pickle.load(open(f'{D}/{area}/land.pkl', 'rb')); z = lambda n: pickle.load(open(f'{D}/{area}/{n}_size.pkl', 'rb')); Z = z('land'); s.land = {k: path(v) for k, v in q.items()}; s.main, s.isles, s.coast = {}, {}, {}; edge = lambda v: Near([np.vstack([r, r[:1]]) for g in v for r in g if len(r) > 1])
        for k, v in q.items():                                         # (the land that is always there as one shape, and the small islands by size)
            lo = max([.2] + [.84 * j for j in q if j < k]); o = bysize(v, Z[k]); big = [g for c, u in o.items() if grow(c, lo, 5, 9) >= 1 for g in u]; s.main[k] = path(big); s.coast[k] = edge(big); s.isles[k] = {c: (Near(u, True), edge(u)) for c, u in o.items() if grow(c, lo, 5, 9) < 1}
        f = f'{D}/{area}/lakes.pkl'; s.lakes = (lambda Z: {k: {c: Near(u, True) for c, u in bysize(v, Z[k]).items()} for k, v in pickle.load(open(f, 'rb')).items()})(z('lakes')) if os.path.exists(f) else None
        s.rivers = {k: Near(v) for k, v in pickle.load(open(f'{D}/{area}/rivers.pkl', 'rb')).items()}
        f = f'{D}/colour.npy'
        if not os.path.exists(f):                                     # Natural Earth II's land colour as a soft field, its water and relief taken out
            C = cv2.resize(cv2.imread(NE2), (5400, 2700), interpolation=cv2.INTER_AREA); b, g, r = [C[..., i].astype(int) for i in range(3)]
            w = cv2.dilate(((b > g + 8) & (b > r + 20)).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32); a = 1 - w; C = C.astype(np.float32) / 255
            B = lambda x, k: cv2.GaussianBlur(x, (0, 0), k); small = B(C * a[..., None], 4) / np.maximum(B(a, 4), 1e-3)[..., None]; big = B(C * a[..., None], 30) / np.maximum(B(a, 30), 1e-3)[..., None]
            k = np.clip(B(a, 4) * 3, 0, 1)[..., None]; C = small * k + big * (1 - k)
            from scipy.ndimage import distance_transform_edt as edt; far = B(a, 30) < .03; j = edt(far, return_distances=False, return_indices=True); u = np.clip(1 - B(a, 30) / .03, 0, 1)[..., None]; C = C * (1 - u) + B(C[tuple(j)], 12) * u      # (far islands, the Azores and Bermuda: the colour of the nearest land; they came out black)
            np.save(f, (C * 255).astype(np.uint8))
        s.C = np.load(f)
    def ground(s, W, H, cx, cy, sc, rot, land=None):                   # (land: only where there is any is the relief worked out)
        blocks = [(slice(y, min(H, y + 135)), slice(x, min(W, x + 160))) for y in range(0, H, 135) for x in range(0, W, 160) if land is None or land[y:y + 135, x:x + 160].any()]
        st = 8; gx, gy = np.meshgrid(np.arange(0, W + st, st, np.float64), np.arange(0, H + st, st, np.float64)); u, v = (gx - W / 2) / sc, (gy - H / 2) / sc; c, n = math.cos(rot), math.sin(rot)
        lo, la = pc.tr(s.area)[1].transform((cx + u * c + v * n) * 1000, -(cy - u * n + v * c) * 1000); up = lambda a: cv2.resize(a.astype(np.float32), None, fx=st, fy=st, interpolation=cv2.INTER_LINEAR)
        mx = (lo + 180) / 360; my = (1 - np.log(np.tan(np.radians(la)) + 1 / np.cos(np.radians(la))) / math.pi) / 2; a, b = mx.shape[0] // 2, mx.shape[1] // 2
        want = 0.15 - math.log2(256 * math.sqrt(abs((mx[a, b + 1] - mx[a, b]) * (my[a + 1, b] - my[a, b]) - (mx[a + 1, b] - mx[a, b]) * (my[a, b + 1] - my[a, b]))) / st); zs = sorted(s.J); z0 = min(max(math.floor(want), zs[0]), zs[-1]); z1 = min(z0 + 1, zs[-1]); f = min(max(want - z0, 0), 1)
        def fine(g, inter=cv2.INTER_LINEAR): return cv2.warpAffine(np.float32(g), np.float32([[st, 0, 0], [0, st, 0]]), (W, H), flags=inter)   # (the coarse grid's corners to pixels)
        def one(z):                                                    # a level of relief: its pieces, feathered into the level below where there are none
            P = []
            for name, x0, y0, w, h in s.J[z]:
                px, py = mx * 2 ** z * 256 - x0 * 256 - .5, my * 2 ** z * 256 - y0 * 256 - .5; e = np.minimum(np.minimum(px, w - 1 - px), np.minimum(py, h - 1 - py)); c = np.clip(e / 90, 0, 1)
                if c.max() <= 0: continue
                a, b = min(max(0, int(px.min()) - 3), w - 8), min(max(0, int(py.min()) - 3), h - 8); A = np.asarray(s.M[z, name][b:max(b + 8, int(py.max()) + 4), a:max(a + 8, int(px.max()) + 4)])
                qx, qy = fine(px - a), fine(py - b); im = np.ones((H, W), np.float32)
                for q in blocks: im[q] = cv2.remap(A, qx[q], qy[q], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 128
                if c.min() >= 1: return im
                P.append((im, fine(c)))
            r = one(z - 1) if z - 1 in s.J else np.ones((H, W), np.float32)
            for im, c in P: r = r * (1 - c) + im * c
            return r
        m = one(z0) if f < 0.02 or z1 == z0 else one(z1) if f > 0.98 else one(z0) * (1 - f) + one(z1) * f
        m = 1 + (m - 1) * float(np.interp(want, [5.3, 8.2], [0.58, 1.0]))   # (high mountains calmer from afar, so the names on them read)
        k = s.C.shape[1] / 360; cs = cv2.remap(s.C, np.float32((lo + 180) * k - .5), np.float32((90 - la) * k - .5), cv2.INTER_LINEAR); cs = cv2.warpAffine(cs, np.float32([[st, 0, 0], [0, st, 0]]), (W, H), flags=cv2.INTER_LINEAR)
        o = np.empty((H, W, 3), np.float32); _tint(cs, m.astype(np.float32), o); return o
    def frame(s, lon, lat, sc, fills=(), lines=None, rot=0, W=1920, H=1080, over=None, SS=1, fronts=(), mix=None, push=None, along=()):      # (along: the rivers the borders run on, (strength, {class of river: lines}))
        cx, cy = pc.ll2(lon, lat, s.area); K = s.__dict__.get('_view'); same = K is not None and K['at'][4:] == (W, H) and math.hypot(cx - K['at'][0], cy - K['at'][1]) * sc < .01 and abs(sc / K['at'][2] - 1) * 960 < .01 and abs(rot - K['at'][3]) * 1100 < .01
        if same: cx, cy, sc, rot = K['at'][:4]                          # (the camera is still: the map under the names is kept from the frame before)
        else: K = s._view = {'at': (cx, cy, sc, rot, W, H)}
        M = skia.Matrix(); M.setTranslate(-cx, -cy); M.postRotate(math.degrees(rot)); M.postScale(sc, sc); M.postTranslate(W / 2, H / 2)
        def finish(o, f, c):
            if over: over(c, M, sc)
            v = np.empty((H, W, 4), np.uint8); f.makeImageSnapshot().readPixels(skia.ImageInfo.Make(W, H, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), v, W * 4, 0, 0); r = np.empty((H, W, 3), np.uint8); _top(o, v, r); return r, M
        mix = mix or [(1, fills, lines)]; whose = None if fronts or push else tuple((w, tuple((c, id(p)) for c, p in fi), id(li)) for w, fi, li in mix)
        if whose is not None and K.get('whose') == whose: f = skia.Surface.MakeRasterN32Premul(W, H); c = f.getCanvas(); c.drawImage(K['img'], 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kSrc)); c.concat(M); return finish(K['o'], f, c)
        def mask(draw):
            f = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kAlpha_8_ColorType, skia.kPremul_AlphaType)); c = f.getCanvas(); c.clear(0); c.concat(M); draw(c); return np.frombuffer(f.makeImageSnapshot().tobytes(), np.uint8).reshape(H, -1)[:, :W].astype(np.float32) / 255
        LV = levels(s.area, cx, cy, sc); lp = s.land[most(LV)]; r = 1115 / sc; kp = {l: [(p(cx, cy, r), v) for k, p in s.lakes[l].items() for v in [grow(k, sc, 26, 26)] if v > .02] if s.lakes else [] for l, _ in LV}; isl = {l: [(p(cx, cy, r), e, v) for k, (p, e) in s.isles[l].items() for v in [grow(k, sc, 5, 9)] if v > .02] for l, _ in LV}
        black = lambda v, m=skia.BlendMode.kSrcOver: skia.Paint(AntiAlias=True, BlendMode=m, Color=skia.ColorSetARGB(round(255 * v), 0, 0, 0))
        def ground(l): return mask(lambda c: (c.drawPath(s.main[l], black(1)), [c.drawPath(p, black(v)) for p, _, v in isl[l]], [c.drawPath(p, black(v, skia.BlendMode.kDstOut)) for p, v in kp[l]]))
        a = K['a'] if same else ground(LV[0][0]) if len(LV) == 1 else sum(np.float32(w) * ground(l) for l, w in LV)
        G = K['G'] if same else K.setdefault('G', s.ground(W, H, cx, cy, sc, rot, a))
        T = []                                                           # (mix: more than one day's borders at once, one giving way to the next)
        for w, fi, _ in mix:
            f = skia.Surface(W, H); c = f.getCanvas(); c.clear(0xFFFFFFFF); c.concat(M)
            for col, p in fi: c.drawPath(p, skia.Paint(AntiAlias=False, Style=skia.Paint.kStroke_Style, StrokeWidth=9, Color=soft(col, 0.45)))   # (km: the colour carried on to the water's edge)
            for col, p in fi: c.drawPath(p, skia.Paint(AntiAlias=False, Color=soft(col, 0.45)))
            if push:                                                   # (land taken in a sweep, push.py: the new day's map inside it)
                for p_, clip in push[0]:
                    c.save(); c.clipPath(clip, skia.ClipOp.kIntersect, True); c.clipPath(p_, skia.ClipOp.kIntersect, True)
                    for col, p in push[1]: c.drawPath(p, skia.Paint(AntiAlias=False, Color=soft(col, 0.45)))
                    c.restore()
            for col, p, whole, dk, al, _ in fronts: q = soft(col, dk); c.save(); c.clipPath(whole, skia.ClipOp.kIntersect, True); c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(q, round(255 * al)))); c.restore()   # (land an army holds: its colour over the country it is in)
            v = np.empty((H, W, 4), np.uint8); f.makeImageSnapshot().readPixels(skia.ImageInfo.Make(W, H, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), v, W * 4, 0, 0); T.append((w, v))
        t = T[0][1] if len(T) == 1 else sum(np.float32(w) * v for w, v in T)
        if same: near = K['near']
        else: q = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); near = np.clip(sum(cv2.GaussianBlur(q, (0, 0), r) * w for r, w in ((3, .5), (9, .55), (20, .5))) * 1.25, 0, 1); near = cv2.resize(near, (W, H), interpolation=cv2.INTER_CUBIC)
        K.update(a=a, near=near); o = np.empty((H, W, 3), np.float32); _lay(G, t, a, near.astype(np.float32), o)
        f = skia.Surface.MakeRasterN32Premul(W, H); c = f.getCanvas(); c.clear(0); c.concat(M); st = lambda col, w: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=col, StrokeWidth=w / sc, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap)
        c.save(); c.clipPath(lp, skia.ClipOp.kIntersect, True); c.saveLayer(None, None); wide_ = lambda k: 0.62 * 2 ** (k * 0.40) * (sc / 2.4) ** 0.45
        for k, p in s.rivers.items():                                 # a river's width by its water; the small ones come in as the camera nears
            v = wide_(k); al = min(1, max(0, (v - 0.62) / 0.35))
            if al > 0.03:                                              # (a faint one with flat ends: round ones would lie over each other where its pieces meet)
                q = st(skia.ColorSetARGB(int(215 * al), 70, 114, 148), max(0.7, v)); al >= 1 or q.setStrokeCap(skia.Paint.kButt_Cap); c.drawPath(p(cx, cy, r), q)
        for w, A in along:                                            # (where a border runs on a river only the border is drawn, so that it is one line of one width all along; note 167)
            for k, p in A.items(): q = st(skia.ColorSetARGB(round(255 * w), 0, 0, 0), max(.7, wide_(k)) + 1.6); q.setBlendMode(skia.BlendMode.kDstOut); q.setStrokeCap(skia.Paint.kButt_Cap); c.drawPath(p(cx, cy, r), q)
        c.restore(); c.restore()
        two = len(LV) > 1; c.saveLayer(None, None) if two else None      # (two levels: each drawn whole by itself, and the two added up by their shares. Laid one over the other the new one's lakes covered the old one's shores at once)
        for l, w in LV:
            if two: c.saveLayer(None, skia.Paint(Alphaf=float(w), BlendMode=skia.BlendMode.kPlus))
            for p, v in kp[l]: c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * v), 168, 194, 209))); c.drawPath(p, st(skia.ColorSetARGB(round(110 * v), 59, 92, 117), 0.9))
            for e, v in [(s.coast[l], 1.)] + [(e, v) for _, e, v in isl[l]]: c.drawPath(e(cx, cy, r), st(skia.ColorSetARGB(round(150 * v), 59, 92, 117), 1.1))
            if two: c.restore()
        if two: c.restore()
        if push:
            ln = st(skia.ColorSetARGB(255, 62, 50, 44), 1.7); c.save(); c.clipPath(lp, skia.ClipOp.kIntersect, True); c.saveLayerAlpha(None, 165); c.drawPath(mix[0][2], ln)
            for p, clip in push[0]:                                     # (the old lines gone and the new ones there in the land taken so far, and a line on its edge)
                c.save(); c.clipPath(clip, skia.ClipOp.kIntersect, True); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawColor(0, skia.BlendMode.kClear); c.drawPath(push[2], ln); c.restore(); c.drawPath(p, ln); c.restore()
            c.restore(); c.restore()
        c.saveLayer(None, None)
        if push: pass
        elif len(mix) == 1 and mix[0][2] is not None: c.save(); c.clipPath(lp, skia.ClipOp.kIntersect, True); c.drawPath(mix[0][2], st(skia.ColorSetARGB(165, 62, 50, 44), 1.7)); c.restore()
        elif len(mix) > 1:
            k = np.zeros((H, W, 4), np.uint8); k[..., :3] = (44, 50, 62); k[..., 3] = np.clip(sum(w * mask(lambda c: (c.clipPath(lp, skia.ClipOp.kIntersect, True), c.drawPath(l, st(0xFF000000, 1.7)))) for w, _, l in mix) * 165, 0, 255); c.save(); c.resetMatrix(); c.drawImage(skia.Image.fromarray(k, colorType=skia.kBGRA_8888_ColorType), 0, 0); c.restore()
        for i, (col, p, whole, dk, al, own) in enumerate(fronts):         # (a country come up in the war: the old borders inside it go, and its own real border stands round it)
            if own: c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.save(); c.clipPath(whole, skia.ClipOp.kIntersect, True); c.drawColor(skia.ColorSetARGB(round(255 * al), 0, 0, 0), skia.BlendMode.kDstOut); c.restore(); c.clipPath(lp, skia.ClipOp.kIntersect, True); c.drawPath(whole, st(skia.ColorSetARGB(round(165 * al), 62, 50, 44), 1.7)); c.restore()
        c.restore()
        if fronts:
            c.saveLayer(None, None)
            for col, p, whole, dk, al, own in [q for q in fronts if q[5] not in (None, 'land')]: c.save(); c.clipPath(lp, skia.ClipOp.kIntersect, True); c.clipPath(whole, skia.ClipOp.kIntersect, True); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawColor(0, skia.BlendMode.kClear); c.restore(); [c.clipPath(q, skia.ClipOp.kIntersect, True) for q in (own if isinstance(own, tuple) else ())]; c.drawPath(p, st(skia.ColorSetARGB(round(222 * al), 52, 44, 48), 3.6)); c.restore()
            c.restore()
        if whose is not None: K.update(whose=whose, o=o, img=f.makeImageSnapshot())
        return finish(o, f, c)
