# The political map of Part 3 (June 1947 to today): the countries' colors with soft mountains under them (relief.py; flat until Dec 25, note 282), true borders of the day, full state lines, no rivers. Drawn afresh for each frame at its own scale.
#   python3 world.py check                      who borders on a country of its own color, at any time
#   python3 world.py OUT.png DATE LON LAT SCALE [...]     a still (px a km of the projection at the equator)
import sys, os, pickle, math, json, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia, owners as ow, relief
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad') + '/atlas/world'
from prep_world import LOD, REG, LON0, R, merc
def xy(lo, la): return math.radians((lo - LON0 + 180) % 360 - 180) * R, float(merc(la))
def XY(P): P = np.asarray(P, float); return np.stack([np.radians((P[:, 0] - LON0 + 180) % 360 - 180) * R, merc(P[:, 1])], 1)
def path(polys, inv=False):
    p = skia.Path(); p.setFillType(skia.PathFillType.kInverseEvenOdd if inv else skia.PathFillType.kEvenOdd)
    for q in polys:
        for r in q: p.addPoly([skia.Point(*v) for v in r.tolist()], True)
    return p
def lpath(L):
    p = skia.Path()
    for l in L: p.addPoly([skia.Point(*v) for v in l.tolist()], False)
    return p
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def tint(h, a): return '#' + ''.join('%02x' % round(v + (250 - v) * a) for v in hx(h))
# lakes made by dams since 1947: a point in each, and the year it filled (Natural Earth; the lakes that were there before their dam are not here)
DAMS = [(48.65, 54.57, 1955), (32.73, 49.29, 1959), (34.1, 47.35, 1956), (-68.38, 51.34, 1968), (43.45, 48.52, 1952), (27.64, 67.97, 1967), (27.59, -17.23, 1959), (128.69, -16.43, 1972), (-55.11, 4.73, 1964), (77.63, 43.85, 1970), (30.5, 50.91, 1964), (-110.69, 37.42, 1966), (68.16, 41.13, 1965), (46.61, 40.92, 1953), (-103.49, 53.57, 1962), (70.18, 40.33, 1957), (146.2, -42.73, 1974), (76.18, 15.21, 1957), (-117.63, 51.77, 1973), (-94.38, 50.22, 1958), (75.49, 24.43, 1960), (25.59, -30.62, 1971),
        (-109.78, 27.98, 1952), (-108.17, 43.32, 1952), (-121.48, 39.65, 1968), (-114.66, 35.49, 1950), (-111.1, 43.24, 1957), (-67.01, 9.83, 1967), (-104.96, 42.54, 1957), (-104.3, 32.68, 1980), (149.01, -33.95, 1971), (-103.47, 35.38, 1963)]
class World:
    now = None                                                         # (the year on the clock, for the lakes)
    def filled(s, l):
        def f():
            import shapely; P = [shapely.Point(xy(lo, la)) for lo, la, _y in DAMS]; T = shapely.STRtree(P); o = []
            for _A, p in s.lakes[l]:
                g = shapely.make_valid(shapely.Polygon(p[0])); j = [j for j in T.query(g.buffer(6), predicate='intersects') if g.area < 9e4]; o.append(max((DAMS[j][2] for j in j), default=0))
            return o
        return s.c(('fill', l), f)
    def __init__(s):
        g = lambda f: pickle.load(open(f'{D}/{f}.pkl', 'rb')); s.U, s.land, s.lakes, s.states = g('units'), g('land'), g('lakes'), g('states'); s._ = {}; s.days = ow.days(); s.box = {k: [*xy(b[0], b[3]), *xy(b[2], b[1])] for k, (b, *_r) in REG.items()}; s.paint_colors()
    def c(s, k, f):
        if k not in s._: s._[k] = f()
        return s._[k]
    def lod(s, cx, cy, sc, W=1920, H=1080):
        w, h = W / 2 / sc, H / 2 / sc; ks = [k for k, b in s.box.items() if b[0] <= cx - w and cx + w <= b[2] and b[1] <= cy - h and cy + h <= b[3]] if sc > .55 else []
        if ks: ok = [k for k in ks if REG[k][1] * sc <= .5]; return max(ok, key=lambda k: REG[k][1]) if ok else min(ks, key=lambda k: REG[k][1])
        return next((k for k in LOD if sc <= k), max(LOD))
    # ---- colors
    def pairs(s): return s.c('pairs', lambda: {(a, b) for (a, b) in s.U[.4][1]} | {(a, b) for (a, b) in s.U[1.][1]})
    def paint_colors(s):
        nb = {}; root = lambda o: o.split(':')[0]
        for d in [ow._] + s.days:
            for a, b in s.pairs():
                x, y = ow.owner(a, d), ow.owner(b, d)
                if root(x) != root(y): nb.setdefault(root(x), {}).setdefault(root(y), 0); nb.setdefault(root(y), {}).setdefault(root(x), 0); nb[root(x)][root(y)] += 1; nb[root(y)][root(x)] += 1
        col = dict(ow.FIX); al = sorted({root(ow.owner(u, d)) for u in s.U[.4][0] for d in [ow._] + s.days}); s.nb = nb
        for o in sorted([o for o in al if o not in col], key=lambda o: (-len(nb.get(o, {})), o)):
            used = [col[n] for n in nb.get(o, {}) if n in col]; near = [col[m] for n in nb.get(o, {}) for m in nb.get(n, {}) if m in col and m != o]
            col[o] = min(ow.PICK, key=lambda k: (used.count(k), near.count(k) + .3 * list(col.values()).count(k) / 10, k))
        for _r in range(4):                                             # (a clash with one of the fixed ones is worked out of the others)
            for o in al:
                if o not in ow.FIX and any(col.get(n) == col[o] for n in nb.get(o, {})): col[o] = min(ow.PICK, key=lambda k: (sum(col.get(n) == k for n in nb.get(o, {})), k))
        s.col = col
    def color(s, o): r = o.split(':')[0]; h = ow.PAL[s.col[r]]; return tint(h, .42) if ':' in o else h
    # ---- the map of a day at a level of detail
    def unit(s, l, u): return s.c(('u', l, u), lambda: path(s.U[l][0][u]))
    def lines(s, l, mix):
        def f(days):
            o = {}
            for (a, b), L in s.U[l][1].items():
                k = tuple(ow.owner(a, d) != ow.owner(b, d) for d in days)
                if any(k): o.setdefault(k, skia.Path()).addPath(s.c(('l', l, a, b), lambda: lpath(L)))
            return o
        d = tuple(d for _, d in mix); return [(sum(m for v, (m, _) in zip(k, mix) if v), p) for k, p in s.c(('L', l, d), lambda: f(d)).items()]
    def base(s, cx, cy, sc, mix, W=1920, H=1080, up=1, l=None):
        """mix: [(weight, day), ...], the days whose map shows, one giving way to the next. up: drawn this many times finer (the small maps)"""
        mix = [(1., mix)] if isinstance(mix, str) else mix; S = sc * up; l = s.lod(cx, cy, S, W, H) if l is None else l; M = skia.Matrix(); M.setTranslate(-cx, -cy); M.postScale(S, S); M.postTranslate(W / 2, H / 2); land = s.c(('land', l), lambda: path(s.land[l])); inv = s.c(('inv', l), lambda: path(s.land[l], True)); w4, h4 = -(-W // 4), -(-H // 4); e4 = 60 * up      # (the glow of the shallow sea counts the land just outside the picture too, 240 px of it, or it drops at the edge when a coast slides out)
        q = skia.Surface.MakeRaster(skia.ImageInfo.Make(w4 + 2 * e4, h4 + 2 * e4, skia.kAlpha_8_ColorType, skia.kPremul_AlphaType)); c = q.getCanvas(); c.clear(0); c.translate(e4, e4); c.scale(.25, .25); c.concat(M); c.drawPath(land, skia.Paint(AntiAlias=True, Color=0xFF000000)); a = np.frombuffer(q.makeImageSnapshot().tobytes(), np.uint8).reshape(h4 + 2 * e4, -1)[:, :w4 + 2 * e4].astype(np.float32) / 255
        n = np.clip(sum(cv2.GaussianBlur(a, (0, 0), r * up) * w for r, w in ((3, .5), (9, .55), (20, .5))) * 1.25, 0, 1)[e4:e4 + h4, e4:e4 + w4]; n = cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; w_ = np.array([.74, .65, .53, 1], np.float32) * (1 - n) + np.array([.82, .76, .66, 1], np.float32) * n
        f = skia.Surface.MakeRasterN32Premul(W, H); c = f.getCanvas(); c.drawImage(skia.Image.fromarray(np.ascontiguousarray((np.clip(w_, 0, 1) * 255).astype(np.uint8)), colorType=skia.kBGRA_8888_ColorType), 0, 0); c.save(); c.concat(M); w, h = W / 2 / S, H / 2 / S
        st = lambda col, w, al=255, **k: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=skia.ColorSetARGB(round(al), *col), StrokeWidth=w * up / S, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap, **k); c.saveLayer(None, None); K = {}
        G = skia.Surface.MakeRasterN32Premul(W, H); g = G.getCanvas(); g.clear(0); g.concat(M)      # (the countries' colours by themselves, and the mountains' shades on them, relief.py; note 282)
        for u in s.U[l][0]:                                            # (a country that changes hands: from the one color to the other. First each reaches 8 km out: islands and inlets its own shape leaves out are its land too)
            o = tuple(ow.owner(u, d) for _, d in mix)
            if o not in K: K[o] = skia.ColorSetARGB(255, *[round(v) for v in np.sum([np.array(hx(s.color(q))) * m for q, (m, _) in zip(o, mix)], 0) / sum(m for m, _ in mix)])
            if S > .55: g.drawPath(s.unit(l, u), skia.Paint(AntiAlias=False, Color=K[o], Style=skia.Paint.kStroke_Style, StrokeWidth=16.))
        for u in s.U[l][0]: g.drawPath(s.unit(l, u), skia.Paint(AntiAlias=False, Color=K[tuple(ow.owner(u, d) for _, d in mix)], Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.2, 9 * min(1, S)) / S))
        for u in s.U[l][0]: g.drawPath(s.unit(l, u), skia.Paint(AntiAlias=False, Color=K[tuple(ow.owner(u, d) for _, d in mix)]))
        v = np.empty((H, W, 4), np.uint8); G.readPixels(skia.ImageInfo.Make(W, H, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), v, W * 4, 0, 0); s.rel = s.__dict__.get('rel') or relief.Relief(); relief.lay(v, s.rel.at(cx, cy, S, W, H), np.float32(relief.TINT))
        c.save(); c.resetMatrix(); c.drawImage(skia.Image.MakeRasterData(skia.ImageInfo.Make(W, H, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), v.tobytes(), W * 4), 0, 0); c.restore()
        ink = (92, 80, 76)
        if s.states[l] and sc > .035: c.drawPath(s.c(('st', l), lambda: lpath(s.states[l])), st((76, 66, 62), .7 if sc < .1 else 1.05 if sc < 1 else 1.3, 110 if sc < .1 else 165))
        W0 = skia.ColorSetARGB(255, 168, 194, 209)
        for (A, p), yr in zip(s.c(('lk', l), lambda: [(A, path([p])) for A, p in s.lakes[l]]), s.filled(l)):
            v = min(1, max(0, (A * sc * sc - 26) / 40)) * (1 if s.now is None or not yr else min(1, max(0, (s.now - yr) / .8)))
            if v > .02: c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(W0, round(255 * v)))); c.drawPath(p, st((84, 116, 138), .9, 120 * v))
        for al, p in s.lines(l, mix): c.drawPath(p, st(ink, 1.25 if sc < .1 else 1.7, 215 * al))
        c.drawPath(inv, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut, Color=0xFF000000)); c.restore(); c.drawPath(land, st((84, 112, 132), .8 if sc < .1 else 1.15, 190)); c.restore(); return f, M
    # ---- the countries' names
    def names(s):
        def f():
            import shapefile, shapely; from prep_world import NE; r = shapefile.Reader(NE + 'ne_10m_admin_0_countries/ne_10m_admin_0_countries.shp'); F = [x[0] for x in r.fields[1:]]; N = {}
            for a in r.records(): a = dict(zip(F, a)); N[a['ADM0_A3']] = (a['NAME'], a['LABEL_X'], a['LABEL_Y'])
            return N
        return s.c('ne', f)
if __name__ == '__main__':
    W = World()
    if sys.argv[1] == 'check':
        o = {tuple(sorted((a, b))): n for a, v in W.nb.items() for b, n in v.items() if W.col[a] == W.col[b]}; print('neighbors of one color:', o); print({k: ' '.join(o for o in W.col if W.col[o] == k) for k in ow.PAL})
    else:
        import time
        for i in range(1, len(sys.argv), 5):
            out, d, lo, la, sc = sys.argv[i:i + 5]; t = time.time(); f, M = W.base(*xy(float(lo), float(la)), float(sc), d); f.makeImageSnapshot().save(out, skia.kPNG); print(out, round(time.time() - t, 2), flush=True)
            t = time.time(); W.base(*xy(float(lo), float(la)), float(sc), d); print('  again', round(time.time() - t, 2))
