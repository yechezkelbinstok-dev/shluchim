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
def bysize(polys):
    """lakes by size (each class twice as big, km2): the small ones come in as the camera nears, so that a wide picture has no crumbs on it"""
    o = {}
    for q in polys:
        r = np.asarray(q[0], float); x, y = r[:, 0], r[:, 1]; a = abs(float(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))) / 2; l = float(np.hypot(*np.diff(np.vstack([r, r[:1]]), axis=0).T).sum()); a *= min(1, max(.25, 12 * a / max(1e-9, l * l) * 3))   # (a thread of a lake counts for less)
        o.setdefault(int(math.floor(math.log2(max(a, 1e-4)))), []).append(q)
    return {k: path(v) for k, v in sorted(o.items())}
def lpath(lines):
    p = skia.Path()
    for l in lines: p.addPoly([skia.Point(float(a), float(b)) for a, b in l], False)
    return p
OUT = [False]
def wide(area, cx, cy, sc):
    """does the picture run out of the box where the map is drawn at its finest (km, px a km)? Then the level before it is used"""
    b = [v[1] for v in pc.LOD[area].values() if isinstance(v, tuple)]; r = 1110 / sc; OUT[0] = False
    if b: (x0, x1), (y0, y1) = pc.ll2(np.array(b[0][::2], float), np.array(b[0][1::2], float), area); OUT[0] = bool(cx - r < x0 or cx + r > x1 or cy - r < y1 or cy + r > y0)
def level(area, sc): ks = sorted(k for k, v in pc.LOD[area].items() if not (OUT[0] and isinstance(v, tuple))); return next((k for k in ks if k >= sc * 0.98), ks[-1])
class Atlas:
    def __init__(s, area='east'):
        pc.AREA = area; s.area = area; s.J = {int(k): v for k, v in json.load(open(f'{D}/shade/shade.json')).items()}; s.M = {(z, q[0]): np.load(f'{D}/shade/{q[0]}_{z}.npy', mmap_mode='r') for z, v in s.J.items() for q in v}
        s.land = {k: path(v) for k, v in pickle.load(open(f'{D}/{area}/land.pkl', 'rb')).items()}
        f = f'{D}/{area}/lakes.pkl'; s.lakes = {k: bysize(v) for k, v in pickle.load(open(f, 'rb')).items()} if os.path.exists(f) else None
        s.rivers = {k: lpath(v) for k, v in pickle.load(open(f'{D}/{area}/rivers.pkl', 'rb')).items()}
        f = f'{D}/colour.npy'
        if not os.path.exists(f):                                     # Natural Earth II's land colour as a soft field, its water and relief taken out
            C = cv2.resize(cv2.imread(NE2), (5400, 2700), interpolation=cv2.INTER_AREA); b, g, r = [C[..., i].astype(int) for i in range(3)]
            w = cv2.dilate(((b > g + 8) & (b > r + 20)).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32); a = 1 - w; C = C.astype(np.float32) / 255
            B = lambda x, k: cv2.GaussianBlur(x, (0, 0), k); small = B(C * a[..., None], 4) / np.maximum(B(a, 4), 1e-3)[..., None]; big = B(C * a[..., None], 30) / np.maximum(B(a, 30), 1e-3)[..., None]
            k = np.clip(B(a, 4) * 3, 0, 1)[..., None]; np.save(f, ((small * k + big * (1 - k)) * 255).astype(np.uint8))
        s.C = np.load(f)
    def lod(s, X, sc): ks = sorted(k for k in X if not (OUT[0] and isinstance(pc.LOD[s.area].get(k), tuple))); return X[next((k for k in ks if k >= sc * 0.98), ks[-1])]
    def ground(s, W, H, cx, cy, sc, rot):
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
                im = cv2.remap(A, fine(px - a), fine(py - b), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 128
                if c.min() >= 1: return im
                P.append((im, fine(c)))
            r = one(z - 1) if z - 1 in s.J else np.ones((H, W), np.float32)
            for im, c in P: r = r * (1 - c) + im * c
            return r
        m = one(z0) if f < 0.02 or z1 == z0 else one(z1) if f > 0.98 else one(z0) * (1 - f) + one(z1) * f
        m = 1 + (m - 1) * float(np.interp(want, [5.3, 8.2], [0.58, 1.0]))   # (high mountains calmer from afar, so the names on them read)
        k = s.C.shape[1] / 360; cs = cv2.remap(s.C, np.float32((lo + 180) * k - .5), np.float32((90 - la) * k - .5), cv2.INTER_LINEAR); cs = cv2.warpAffine(cs, np.float32([[st, 0, 0], [0, st, 0]]), (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
        L = cs @ np.array([.114, .587, .299], np.float32); cs = cs * .7 + L[..., None] * .3; cs = cs * (0.70 / 0.62); cs = cs * .55 + np.array([.75, .79, .82], np.float32) * .45; cs = cs * .9 + np.array([.086, .088, .089], np.float32)
        return cs * m[..., None]
    def frame(s, lon, lat, sc, fills=(), lines=None, rot=0, W=1920, H=1080, over=None, SS=1, fronts=(), mix=None, push=None):
        cx, cy = pc.ll2(lon, lat, s.area); M = skia.Matrix(); M.setTranslate(-cx, -cy); M.postRotate(math.degrees(rot)); M.postScale(sc, sc); M.postTranslate(W / 2, H / 2); G = s.ground(W, H, cx, cy, sc, rot)
        def mask(draw):
            f = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kAlpha_8_ColorType, skia.kPremul_AlphaType)); c = f.getCanvas(); c.clear(0); c.concat(M); draw(c); return np.frombuffer(f.makeImageSnapshot().tobytes(), np.uint8).reshape(H, -1)[:, :W].astype(np.float32) / 255
        lp = s.lod(s.land, sc); kp = [(p, v) for k, p in s.lod(s.lakes, sc).items() for v in [min(1, max(0, (2. ** k * sc * sc - 26) / 26))] if v > .02] if s.lakes else []; P = skia.Paint(AntiAlias=True, Color=0xFF000000)
        a = mask(lambda c: (c.drawPath(lp, P), [c.drawPath(p, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut, Color=skia.ColorSetARGB(round(255 * v), 0, 0, 0))) for p, v in kp]))
        mix = mix or [(1, fills, lines)]; t = 0                          # (mix: more than one day's borders at once, one giving way to the next)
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
            t = t + w * np.array(f.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))[..., :3].astype(np.float32) / 255
        land = np.clip(G * t, 0, 1)
        q = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); near = np.clip(sum(cv2.GaussianBlur(q, (0, 0), r) * w for r, w in ((3, .5), (9, .55), (20, .5))) * 1.25, 0, 1); near = cv2.resize(near, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]
        water = np.array([.74, .65, .53], np.float32) * (1 - near) + np.array([.82, .76, .66], np.float32) * near; o = land * a[..., None] + water * (1 - a[..., None])
        f = skia.Surface.MakeRasterN32Premul(W, H); c = f.getCanvas(); c.clear(0); c.concat(M); st = lambda col, w: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=col, StrokeWidth=w / sc, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap)
        c.save(); c.clipPath(lp, skia.ClipOp.kIntersect, True)
        for k, p in s.rivers.items():                                 # a river's width by its water; the small ones come in as the camera nears
            v = 0.62 * 2 ** (k * 0.40) * (sc / 2.4) ** 0.45; al = min(1, max(0, (v - 0.62) / 0.35))
            if al > 0.03: c.drawPath(p, st(skia.ColorSetARGB(int(215 * al), 70, 114, 148), max(0.7, v)))
        c.restore()
        for p, v in kp: c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * v), 168, 194, 209))); c.drawPath(p, st(skia.ColorSetARGB(round(110 * v), 59, 92, 117), 0.9))
        c.drawPath(lp, st(skia.ColorSetARGB(150, 59, 92, 117), 1.1))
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
            if own: c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.save(); c.clipPath(whole, skia.ClipOp.kIntersect, True); c.drawColor(0, skia.BlendMode.kClear); c.restore(); c.clipPath(lp, skia.ClipOp.kIntersect, True); c.drawPath(whole, st(skia.ColorSetARGB(165, 62, 50, 44), 1.7)); c.restore()
        c.restore()
        if fronts:
            c.saveLayer(None, None)
            for col, p, whole, dk, al, _ in [q for q in fronts if q[5] is not None]: c.save(); c.clipPath(lp, skia.ClipOp.kIntersect, True); c.clipPath(whole, skia.ClipOp.kIntersect, True); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawColor(0, skia.BlendMode.kClear); c.restore(); c.drawPath(p, st(skia.ColorSetARGB(round(200 * al), 52, 44, 48), 2.6)); c.restore()
            c.restore()
        if over: over(c, M, sc)
        v = f.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32) / 255; al = v[..., 3:]; o = o * (1 - al) + v[..., :3] * al
        return np.clip(o * 255, 0, 255).astype(np.uint8), M
