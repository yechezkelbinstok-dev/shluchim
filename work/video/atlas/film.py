# A piece of the film on the new map: the camera, route, dates and captions of a journey clip (journey.py's JSON), everything drawn afresh a frame.
#   python3 film.py CLIP FRAME OUT.png [FRAME OUT.png ...]
import sys, os, json, math, pickle, datetime, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia, atlas as at, prep_common as pc, countries as co, borders as bo
from pyproj import Transformer
J = at.D + '/../jw/design/'; INK, ROUTE = skia.Color(33, 29, 26), skia.Color(158, 44, 36); FD = J + 'fonts/plex/'
TF = {k: skia.Typeface.MakeFromFile(FD + v) for k, v in {'r': 'zYXGKVElMYYaJe8bpLHnCwDKr932-G7dytD-Dmu1swZSAXcomDVmadSD6llzAA.ttf', 'm': 'zYXGKVElMYYaJe8bpLHnCwDKr932-G7dytD-Dmu1swZSAXcomDVmadSD2FlzAA.ttf', 's': 'zYXGKVElMYYaJe8bpLHnCwDKr932-G7dytD-Dmu1swZSAXcomDVmadSDNF5zAA.ttf',
      'i': 'zYXEKVElMYYaJe8bpLHnCwDKhdTEG46kmUZQCX598fQbM4jw8V78x9OWIhqbQ6g9.ttf', 'h': 'BCa5qYENg9Kw1mpLpO0bGM5lfHAAZHhDXEV93n0_.ttf', 'hm': 'BCa5qYENg9Kw1mpLpO0bGM5lfHAAZHhDXEVR2X0_.ttf'}.items()}
_F = {}
def font(k, sz):
    q = (k, round(sz * 4))
    if q not in _F: f = skia.Font(TF[k], sz); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone); _F[q] = f
    return _F[q]
def runs(t, k, sz):                                                  # Latin and Hebrew runs (Hebrew turned round: no niqqud, so its letters stand alone)
    o = []; heb = lambda c: '\u0590' <= c <= '\u05ff'; i = 0
    while i < len(t):
        j = i; h = heb(t[i])
        while j < len(t) and (heb(t[j]) == h or (h and t[j] in ' ״׳' and any(map(heb, t[j:j + 2])))): j += 1
        o.append((t[i:j][::-1] if h else t[i:j], font(('h' if k in 'sh' else 'hm') if h else k, sz))); i = j
    return o
def width(t, k, sz, ls=0): return sum(f.measureText(s) + ls * len(s) for s, f in runs(t, k, sz)) - (ls if t else 0)
def text(c, t, x, y, k, sz, col=INK, a=1.0, ls=0, al='l', glow=0.92, blur=10):
    w = width(t, k, sz, ls); x -= w / 2 if al == 'c' else w if al == 'r' else 0; G = []
    for s, f in runs(t, k, sz):
        gl = f.textToGlyphs(s); wd = f.getWidths(gl); pos = []
        for v in wd: pos.append(skia.Point(x, y)); x += v + ls
        b = skia.TextBlobBuilder(); b.allocRunPos(f, gl, pos); G.append(b.make())
    h = skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(255 * glow * a), 244, 241, 233), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur * 0.42))
    for g in G: c.drawTextBlob(g, 0, 0, h); c.drawTextBlob(g, 0, 0, h)
    p = skia.Paint(AntiAlias=True, Color=skia.ColorSetA(col, int(skia.ColorGetA(col) * a)))
    for g in G: c.drawTextBlob(g, 0, 0, p)
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))
# the Hebrew date, by the calendar's own arithmetic (as journey.html)
def _el(y): m = (235 * y - 234) // 19; p = 12084 + 13753 * m; d = 29 * m + p // 25920; return d + 1 if (3 * (d + 1)) % 7 < 3 else d
def _new(y): a, b, c = _el(y - 1), _el(y), _el(y + 1); return -1373427 + b + (2 if c - b == 356 else 1 if b - a == 382 else 0)
def heb(ms):
    fd = ms // 86400000 + 719163; y = int((fd + 1373427) / 365.25) + 1
    while _new(y) > fd: y -= 1
    while _new(y + 1) <= fd: y += 1
    n = _new(y + 1) - _new(y); d = fd - _new(y)
    for mo, l in [('תשרי', 30), ('מרחשון', 30 if n % 10 == 5 else 29), ('כסלו', 29 if n % 10 == 3 else 30), ('טבת', 29), ('שבט', 30), *([('אדר א׳', 30), ('אדר ב׳', 29)] if (7 * y + 1) % 19 < 7 else [('אדר', 29)]), ('ניסן', 30), ('אייר', 29), ('סיון', 30), ('תמוז', 29), ('אב', 30), ('אלול', 29)]:
        if d < l: return d + 1, mo, y
        d -= l
def gem(n):
    o = ''
    while n >= 400: o += 'ת'; n -= 400
    for v, c in ((300, 'ש'), (200, 'ר'), (100, 'ק')):
        if n >= v: o += c; n -= v
    if n in (15, 16): o += {15: 'טו', 16: 'טז'}[n]; n = 0
    for v, c in ((90, 'צ'), (80, 'פ'), (70, 'ע'), (60, 'ס'), (50, 'נ'), (40, 'מ'), (30, 'ל'), (20, 'כ'), (10, 'י'), (9, 'ט'), (8, 'ח'), (7, 'ז'), (6, 'ו'), (5, 'ה'), (4, 'ד'), (3, 'ג'), (2, 'ב'), (1, 'א')):
        while n >= v: o += c; n -= v
    return o[:-1] + '״' + o[-1] if len(o) > 1 else o + '׳'
MO = 'January February March April May June July August September October November December'.split()
class Film:
    def __init__(s, clip, area='east'):
        s.a = at.Atlas(area); s.area = area; s.C = C = json.load(open(f'{J}out/{clip}_clip.json')); F = {q['name']: q for q in json.load(open(J + 'frames.json'))}[C['canvas']]; s.M = json.load(open(f'{J}out/{C["canvas"]}.json'))
        T = Transformer.from_crs('EPSG:4326', F['proj'], always_xy=True); I = Transformer.from_crs(F['proj'], 'EPSG:4326', always_xy=True); x0, y0 = T.transform(*F['center']); s.k = F['k']; same = 'lcc' in F['proj'] and area == 'east'
        W, H = F.get('W', 1920), F.get('H', 1080)
        def km(P):                                                   # the clip's map px to the atlas's km
            P = np.asarray(P, float).reshape(-1, 2); X, Y = (P[:, 0] - W / 2) / s.k * 1000 + x0, y0 - (P[:, 1] - H / 2) / s.k * 1000
            if same: return np.stack([X / 1000, -Y / 1000], 1)
            lo, la = I.transform(X, Y); return np.stack(pc.ll2(lo, la, area), 1)
        s.km = km; s.path = km(C['path']); s.pd = np.array(C['pathd']); s.cam = np.array([(c + [0])[:4] if len(c) < 4 else c[:4] for c in C['frames']['cam']], float); s.ck = km(s.cam[:, :2]); s.sc = s.cam[:, 2] * s.k; s.date = np.array(C['frames']['date'], np.int64); s.dist = np.array(C['frames']['dist'], float)
        s.S = json.load(open(f'{at.D}/{area}/states/states.json')); s._st = {}
        ren = C.get('rename') or {}; tier = C.get('town_tier') or {}; seen = set(); s.T = []
        for p in C.get('places') or []: s.T.append((ren.get(p['name'], p['name']), *km(p['xy'])[0], 'place', p)); seen.add(ren.get(p['name'], p['name']))
        for x, y, n, r in [*(C.get('towns_add') or []), *s.M['towns']]:
            n = ren.get(n, n)
            if n not in seen: seen.add(n); s.T.append((n, *km([x, y])[0], tier.get(n, 'town' if n in ('Vilna', 'Warsaw', 'Kiev') else 'town'), r))
        s.N = [(a, b, t, *pc.ll2(lo, la, area), sz, ls) for a, b, t, lo, la, sz, ls in co.NAMES]; s.first = {}
        for p in C.get('places') or []: s.first[ren.get(p['name'], p['name'])] = min(p.get('visits') or [0])
    def state(s, day, sc):                                             # who holds what on a day (prep_states.py), at the level of detail for this scale
        n = next((k for a, b, k in s.S if a <= day < b), None); lod = next((q for q in (1.2, 2.6, 5.5, 20) if q >= sc * .98), 20)
        if (n, lod) not in s._st:
            o = pickle.load(open(f'{at.D}/{s.area}/states/{n}.pkl', 'rb')); s._st[n, lod] = ([(co.COL.get(k) or co.OTHER[sum(map(ord, k)) % len(co.OTHER)], at.path(g)) for k, g in o['fills'][lod]], at.lpath(o['lines'][lod]))
        return s._st[n, lod]
    def at_d(s, d): i = min(max(np.searchsorted(s.pd, d), 1), len(s.pd) - 1); u = (d - s.pd[i - 1]) / max(1e-6, s.pd[i] - s.pd[i - 1]); return s.path[i - 1] + (s.path[i] - s.path[i - 1]) * min(1, max(0, u)), i
    def draw(s, f, layers='all'):
        C = s.C; W, H = 1920, 1080; sc = s.sc[f]; rot = s.cam[f, 3]; cx, cy = s.ck[f]; ms = int(s.date[f]); day = str(np.datetime64(ms, 'ms'))[:10]; lo, la = pc.tr(s.area)[1].transform(cx * 1000, -cy * 1000); fills, lines = s.state(day, sc); co_, si_ = math.cos(rot) * sc, math.sin(rot) * sc
        scr = lambda p: (W / 2 + co_ * (p[0] - cx) - si_ * (p[1] - cy), H / 2 + si_ * (p[0] - cx) + co_ * (p[1] - cy)); d = s.dist[f]; here, hi = s.at_d(d) if len(s.pd) > 1 else (s.path[0], 0)
        def over(c, M, sc_):
            c.resetMatrix(); taken = []; hit = lambda b, P=6: any(b[0] < q[2] + P and b[2] > q[0] - P and b[1] < q[3] + P and b[3] > q[1] - P for q in taken)
            cap = next((q for q in C['captions'] if q['f0'] <= f < q['f1']), None); L = []
            if cap:                                                   # the caption: lines as even as they come, never over 1560 px
                w = cap['text'].split(' '); n = max(1, math.ceil(width(cap['text'], 'm', 42) / 1560)); cut = []
                while True:
                    from itertools import combinations; best = None
                    for br in combinations(range(1, len(w)), n - 1):
                        q = [' '.join(w[a:b]) for a, b in zip((0, *br), (*br, len(w)))]; m = max(width(x, 'm', 42) for x in q)
                        if best is None or m < best[0]: best = (m, q)
                    if best[0] <= 1560: L = best[1]; break
                    n += 1
                taken.append((W / 2 - best[0] / 2 - 26, H - 64 - (len(L) - 1) * 56 - 50, W / 2 + best[0] / 2 + 26, H))
            taken.append((40, 40, 470, 180)); X, Y = scr(here); taken.append((X - 12, Y - 12, X + 12, Y + 12))
            # the way so far (his last ways fade as the next begins: only the leg under way and the one before it)
            legs = [g for g in C['legs'] if g['d0'] < d]; rt = []
            for g in legs[-2:]:
                e = min(d, g['d1']); m = (s.pd >= g['d0'] - 1e-6) & (s.pd <= e + 1e-6); P = [scr(p) for p in s.path[m]]
                if e < g['d1']: P.append(scr(here))
                if len(P) > 1: rt.append((g, P))
            for g, P in rt:
                p = skia.Path(); p.addPoly([skia.Point(*q) for q in P], False); st = lambda col, w: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=col, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap)
                c.drawPath(p, st(skia.ColorSetARGB(150, 250, 247, 240), 9.5)); c.drawPath(p, st(ROUTE, 5))
            pts = [q for _, P in rt for q in P[::3]]
            for a, b, t, x, y, sz, ls in s.N:                         # the countries: one place each, only when it is well inside the picture
                if not a <= day < b: continue
                X0, Y0 = scr((x, y)); q = t.split('\n'); wd = max(width(v, 'm', sz, ls) for v in q); h = sz * 1.35 * len(q); bx = (X0 - wd / 2, Y0 - h / 2, X0 + wd / 2, Y0 + h / 2)
                if bx[0] < 40 or bx[2] > W - 40 or bx[1] < 40 or bx[3] > H - 40 or hit(bx, 10): continue
                for j, v in enumerate(q): text(c, v, X0, Y0 + (j - (len(q) - 1) / 2) * sz * 1.35 + sz * .36, 'm', sz, skia.ColorSetARGB(165, 48, 40, 36), 1, ls, 'c', .6, 7)
                taken.append((bx[0], Y0 - h * .4, bx[2], Y0 + h * .4))
            ST = {'place': ('s', 33, 7, .98), 'mid': ('s', 28, 4.6, .95), 'chabad': ('m', 26, 4.2, .9), 'town': ('r', 24, 3.4, .82)}; order = {'place': 0, 'mid': 1, 'chabad': 2, 'town': 3}
            for n, x, y, kind, r in sorted(s.T, key=lambda t: (order[t[3]], t[4] if isinstance(t[4], int) else 0)):
                near = None
                if kind == 'place': v = r['visits']; near = min((abs(q - d) for q in v)); kind = 'place' if near < 1 or any(g['d0'] < d <= g['d1'] + 1e-6 and any(abs(q - e) < 1 for q in v for e in (g['d0'], g['d1'])) for g in legs[-1:]) else 'chabad'
                X0, Y0 = scr((x, y))
                if not (30 < X0 < W - 30 and 30 < Y0 < H - 30): continue
                k, sz, dot, al = ST[kind]; w = width(n, k, sz); z = 11 if near is not None and near < 1 else dot + 7
                for bx, tx, ty, an in (((X0 + z, Y0 - sz * .5, X0 + z + w, Y0 + sz * .5), X0 + z, Y0 + sz * .34, 'l'), ((X0 - z - w, Y0 - sz * .5, X0 - z, Y0 + sz * .5), X0 - z, Y0 + sz * .34, 'r'), ((X0 - w / 2, Y0 - z - sz, X0 + w / 2, Y0 - z), X0, Y0 - z - sz * .14, 'c'), ((X0 - w / 2, Y0 + z, X0 + w / 2, Y0 + z + sz), X0, Y0 + z + sz * .8, 'c')):
                    if bx[0] > 24 and bx[2] < W - 24 and bx[1] > 24 and bx[3] < H - 24 and not hit(bx) and not (kind != 'place' and any(bx[0] - 3 < q[0] < bx[2] + 3 and bx[1] - 3 < q[1] < bx[3] + 3 for q in pts)): break
                else: continue
                c.drawCircle(X0, Y0, dot, skia.Paint(AntiAlias=True, Color=skia.Color(251, 249, 244))); c.drawCircle(X0, Y0, dot * .68, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(225, 33, 29, 26)))
                text(c, n, tx, ty, k, sz, INK, al, 0, an, .92, 9); taken += [bx, (X0 - dot, Y0 - dot, X0 + dot, Y0 + dot)]
            X, Y = scr(here)
            for r, col in ((9.5, skia.Color(251, 249, 244)), (7, ROUTE), (2.6, skia.Color(251, 249, 244))): c.drawCircle(X, Y, r, skia.Paint(AntiAlias=True, Color=col))
            dd, mo, hy = heb(ms); D_ = datetime.date(1970, 1, 1) + datetime.timedelta(days=ms // 86400000); vague = any(np.datetime64(a) <= np.datetime64(ms, 'ms') < np.datetime64(b) for a, b in (C.get('month_only') or []) if isinstance(a, str))
            text(c, (f'{mo} ' if vague else f'{gem(dd)} {mo} ') + gem(hy % 1000), 64, 108, 'h', 64, INK, 1, 0, 'l', .9, 12); text(c, (f'{MO[D_.month - 1]} ' if vague else f'{D_.day} {MO[D_.month - 1]} ') + str(D_.year), 66, 156, 'r', 30, skia.ColorSetARGB(215, 33, 29, 26), 1, 0, 'l', .95, 12)
            if cap:
                al = ease((f - cap['f0']) / 30) * ease((cap['f1'] - f) / 30)
                for j, l in enumerate(L): text(c, l, W / 2, H - 64 - (len(L) - 1 - j) * 56, 'm', 42, INK, al, 0, 'c', .94, 13)
        return s.a.frame(lo, la, sc, fills, lines, rot, W, H, over)[0]
if __name__ == '__main__':
    import time; t = time.time(); F = Film(sys.argv[1]); print('ready', round(time.time() - t, 1), flush=True)
    for f, o in zip(sys.argv[2::2], sys.argv[3::2]): t = time.time(); cv2.imwrite(o, F.draw(int(f))); print(f, round(time.time() - t, 2), flush=True)
