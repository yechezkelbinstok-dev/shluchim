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
PLACE = {'Teveria': (35.541, 32.7885)}                                 # where the old film had a town's dot off the town
THROUGH = {'mitteler_rebbe': {7: (8, 31.89, 51.05), 1: (8, 31.89, 51.05)}}   # Homel - Haditch and Haditch - Shklov go through Niezhin itself
FRONTS = {'alter_rebbe': ['1812'], 'rashab': ['1915'], 'poland': ['1939']}
NONAME = {'Brindisi', 'Le Havre'}                                      # only where he changed ships: no name (the owner)
SMALL = {'Alexandria'}
class Film:
    def spot(s, p): return np.array(pc.ll2(*PLACE[p['name']], s.area), float).ravel() if p['name'] in PLACE else s.km(p['xy'])[0]
    def __init__(s, clip, area=None):
        s.C = C = json.load(open(f'{J}out/{clip}_clip.json')); F = {q['name']: q for q in json.load(open(J + 'frames.json'))}[C['canvas']]; area = area or ('west' if 'merc' in F['proj'] or C['frames']['date'][0] > -1275000000000 else 'east'); s.a = at.Atlas(area); s.area = area; s.M = json.load(open(f'{J}out/{C["canvas"]}.json'))
        T = Transformer.from_crs('EPSG:4326', F['proj'], always_xy=True); I = Transformer.from_crs(F['proj'], 'EPSG:4326', always_xy=True); x0, y0 = T.transform(*F['center']); s.k = F['k']; same = pc.PROJ[area].replace(' +datum=WGS84', '') in F['proj']
        W, H = F.get('W', 1920), F.get('H', 1080)
        def km(P):                                                   # the clip's map px to the atlas's km
            P = np.asarray(P, float).reshape(-1, 2); X, Y = (P[:, 0] - W / 2) / s.k * 1000 + x0, y0 - (P[:, 1] - H / 2) / s.k * 1000
            if same: return np.stack([X / 1000, -Y / 1000], 1)
            lo, la = I.transform(X, Y); return np.stack(pc.ll2(lo, la, area), 1)
        s.km = km; s.path = km(C['path']); s.pd = np.array(C['pathd']); s.cam = np.array([(c + [0])[:4] if len(c) < 4 else c[:4] for c in C['frames']['cam']], float); s.ck = km(s.cam[:, :2]); s.sc = s.cam[:, 2] * s.k; s.date = np.array(C['frames']['date'], np.int64); s.dist = np.array(C['frames']['dist'], float); s.clip = clip; s.rides(); s.pace()
        s.S = json.load(open(f'{at.D}/{area}/states/states.json')); s.S0 = np.array([np.datetime64(a, 'ms').astype(np.int64) for a, _, _ in s.S], float); s._st = {}; s._own = {}; s._cap, s._w = {}, {}
        ren = C.get('rename') or {}; tier = C.get('town_tier') or {}; seen = set(); s.T = []
        for p in C.get('places') or []: s.T.append((ren.get(p['name'], p['name']), *s.spot(p), 'town' if p['name'] in SMALL else 'place', p)); seen.add(ren.get(p['name'], p['name']))
        for x, y, n, r in [*(C.get('towns_add') or []), *s.M['towns']]:
            n = ren.get(n, n)
            if n not in seen and n not in NONAME: seen.add(n); s.T.append((n, *km([x, y])[0], tier.get(n, 'town' if n in ('Vilna', 'Warsaw', 'Kiev') else 'town'), r))
        s.N = [(a, b, t, *pc.ll2(lo, la, area), sz, ls) for a, b, t, lo, la, sz, ls in co.NAMES];
        s.vis2 = [(g['fa'], g['fb'], *P) for o in s.C.get('others') or [] for g in o['segs'] if g['fb'] > g['fa'] for P in (g['pts'][0], g['pts'][-1])]
        import fronts as fr; s.fronts = [fr.Front(w, s.date) for w in FRONTS.get(clip, [])]
        t0 = __import__('time').time(); s.plan(); print('names planned', round(__import__('time').time() - t0, 1), flush=True)
    PACE, SEA, PAN = 240, 480, 300                                     # px a second on the picture: his dot on land, his dot over the ocean, the camera by itself
    def rides(s):
        """his ways along the railways and roads of the time (rides.py, survey.py) in place of the old lines, eased onto the towns' dots at both ends"""
        import rides as rd; G = s.C['legs']; V = [(d, s.spot(p)) for p in s.C.get('places') or [] for d in p['visits']]; R = {}
        def get(k):
            v = rd.way(s.clip, k)
            if v is None: return None
            v = np.array(v, float); return np.stack(pc.ll2(v[:, 0], v[:, 1], s.area), 1)
        for k in range(len(G)):
            P = get(k)
            if P is not None: R[k] = P
        for k, (back, lo, la) in THROUGH.get(s.clip, {}).items():        # (a ride the old roads took past a town: into it, and on by the very road of the ride that starts or ends there)
            leg = lambda j: s.path[(s.pd >= G[j]['d0'] - 1e-6) & (s.pd <= G[j]['d1'] + 1e-6)]; P, B = leg(k), leg(back); t = np.array(pc.ll2(lo, la, s.area), float).ravel(); B = B[::-1] if np.hypot(*(B[-1] - t)) < np.hypot(*(B[0] - t)) else B; turn = np.hypot(*(P[0] - B[-1])) < np.hypot(*(P[-1] - B[-1])); P = P[::-1] if turn else P
            r = np.hypot(*(P - t).T); n = int(r.argmin()); i = n - int(np.argmax(r[:n + 1][::-1] > 9)); u = np.linspace(0, 1, 14)[1:-1, None]; e = B[0] - P[i]; c = P[i] + (P[i] - P[i - 1]) / max(1e-6, np.hypot(*(P[i] - P[i - 1]))) * np.hypot(*e) * .45; P = np.vstack([P[:i + 1], (1 - u) ** 2 * P[i] + 2 * u * (1 - u) * c + u * u * B[0], B]); R[k] = P[::-1] if turn else P
        s.new = sorted(R); path, pd = [], []
        for k, g in enumerate(G):
            m = (s.pd >= g['d0'] - 1e-6) & (s.pd <= g['d1'] + 1e-6); old = s.path[m]; od = s.pd[m]
            if k in R:
                P = R[k]; e = []
                for d, i, nb in ((g['d0'], 0, k - 1), (g['d1'], -1, k + 1)):
                    t = min(V, key=lambda q: abs(q[0] - d), default=(9e9, None)); e.append((t[1] if abs(t[0] - d) < 1 else (P[i] + R[nb][-1 - i if i == 0 else 0]) / 2 if nb in R and abs(G[nb]['d1' if i == 0 else 'd0'] - d) < 1e-3 else P[i] if nb < 0 or nb >= len(G) else old[i]) - P[i])
                q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L = q[-1]
                for v, u in ((e[0], q), (e[1], L - q)): w = min(max(4., 7 * np.hypot(*v)), L * .5); x = np.clip(1 - u / w, 0, 1); P = P + np.outer(x * x * (3 - 2 * x), v)
                q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; old, od = P, g['d0'] + q / q[-1] * (g['d1'] - g['d0'])
            path.append(old); pd.append(od)
        if path: s.path, s.pd = np.concatenate(path), np.concatenate(pd)
        import glob; Q = [np.stack(pc.ll2(*np.array(json.load(open(p)), float).T, s.area), 1) for p in sorted(glob.glob(f'{at.D}/rides/*.json'))]
        for o in s.C.get('others') or []:                            # (another's journey: each stretch on the ride that joins the same two towns, turned round if need be)
            o['at'] = s.km(o['at'])[0]
            for g in o['segs']:
                P = s.km(g['pts']); d = lambda a, b: np.hypot(*(a - b)); L = np.hypot(*np.diff(P, axis=0).T).sum()
                c = min((max(d(q[0], P[0]), d(q[-1], P[-1])), i, q) for i, q in enumerate([*Q, *[q[::-1] for q in Q]])) if L > 50 else (99,)
                if c[0] < 12:
                    q = c[2]; r = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
                    for v, u in ((P[0] - q[0], r), (P[-1] - q[-1], r[-1] - r)): x = np.clip(1 - u / max(4., 7 * np.hypot(*v)), 0, 1); q = q + np.outer(x * x * (3 - 2 * x), v)
                    P = q
                g['pts'] = P; g['cum'] = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    def pace(s):
        """the clip's own time stretched where he or the camera goes faster than the one pace of the film, and nowhere else: everything (camera, dates, captions) stretches with it"""
        n = len(s.date); at_ = np.array([s.at_d(d)[0] for d in s.dist]) if len(s.pd) > 1 else np.repeat(s.path[:1], n, 0); sc = s.sc; v = np.hypot(*np.diff(at_, axis=0).T) * sc[1:] * 60
        sea = np.zeros(n - 1, bool)
        for g in s.C['legs']:
            if g['mode'] in ('sea', 'air'): sea |= (s.dist[1:] > g['d0']) & (s.dist[1:] <= g['d1'])
        cam = np.hypot(*np.diff(s.ck, axis=0).T) * sc[1:] * 60 + np.abs(np.diff(np.log(sc))) * 60 * 420
        from scipy.ndimage import gaussian_filter1d as gf, maximum_filter1d as mx
        x = np.maximum(v / np.where(sea, s.SEA, s.PACE), cam / np.where(sea, s.SEA, s.PAN))
        for o in s.C.get('others') or []:
            for g in o['segs']:
                a, b = int(g['fa']), int(min(g['fb'], n - 1))
                if b > a + 1 and a >= 0:                             # (only while he is on the picture)
                    t = (np.arange(a, b) - g['fa']) / (g['fb'] - g['fa']); u = g['cum'][-1] * t * t * (3 - 2 * t); p = np.stack([np.interp(u, g['cum'], g['pts'][:, i]) for i in (0, 1)], 1); see = (np.abs(p - s.ck[a:b]) * sc[a:b, None] < [1040, 640]).all(1); x[a:b] = np.maximum(x[a:b], see * g['cum'][-1] * 6 * t * (1 - t) / (g['fb'] - g['fa']) * 60 * sc[a:b] / s.PACE)
        x = gf(mx(x, 9), 7, mode='nearest'); dt = (1 + x ** 6) ** (1 / 6); s.stretch = dt; T = np.r_[0, np.cumsum(dt)]; m = int(round(T[-1])) + 1; f = np.interp(np.linspace(0, T[-1], m), T, np.arange(n)); s.f_old = f
        for k in ('cam', 'ck'): a = getattr(s, k); setattr(s, k, np.stack([np.interp(f, np.arange(n), a[:, i]) for i in range(a.shape[1])], 1))
        s.sc = np.exp(np.interp(f, np.arange(n), np.log(sc))); s.dist = np.interp(f, np.arange(n), s.dist)
        # (the old camera's path was written down to a hundredth of its map's pixel: close in, the whole picture hopped a third of a pixel at a time instead of gliding)
        s.ck = gf(s.ck, 9, axis=0, mode='nearest'); s.sc = np.exp(gf(np.log(s.sc), 9, mode='nearest')); s.cam[:, 2] = s.sc / s.k; s.cam[:, 3] = gf(s.cam[:, 3], 9, mode='nearest'); s.dist = gf(s.dist, 5, mode='nearest')
        s.date = np.interp(f, np.arange(n), s.date.astype(float)).astype(np.int64); to = lambda q: float(np.interp(q, np.arange(n), T)) if q < n else q + T[-1] - n + 1
        for q in s.C['captions']: q['f0'], q['f1'] = to(q['f0']), to(q['f1'])
        for o in s.C.get('others') or []:
            for q in [o, *o['segs']]:
                for k in ('f0', 'f1', 'fa', 'fb', 'l1'):
                    if k in q: q[k] = to(q[k])
        s.to = to; s.trips()
    REST, HOLD, GO = 100, 75, 45                                       # frames: a halt shorter than REST does not end a trip; a trip's line stays HOLD after he arrives, and is gone GO later
    def trips(s):
        """[first d, last d, frame it starts to go]: the legs he does in one go keep one line"""
        s.trip = []; n = len(s.dist)
        for g in s.C['legs']:
            if g['mode'] == 'stay' or g['d1'] - g['d0'] < 1e-6: continue
            e = min(1., (g['d1'] - g['d0']) * .004); a = int(np.searchsorted(s.dist, g['d0'] + e)); b = int(np.searchsorted(s.dist, g['d1'] - e))   # (he creeps the last of the way in)
            if s.trip and (a - s.trip[-1]['b'] < s.REST or (isinstance(g.get('trip'), str) and g['trip'] == s.trip[-1]['legs'][-1].get('trip'))) and s.trip[-1]['col'] == g.get('col'): s.trip[-1].update(b=b, d1=g['d1']); s.trip[-1]['legs'].append(g)
            else: s.trip.append(dict(a=a, b=b, d0=g['d0'], d1=g['d1'], col=g.get('col'), legs=[g]))
    def lines(s, f):
        """the lines on the picture at a frame: [(points in km, mode, colour, strength)]"""
        o = []; d = s.dist[f]
        for t in s.trip:
            a = 1 - ease((f - t['b'] - s.HOLD) / s.GO)
            if f < t['a'] or a < .01: continue
            for g in t['legs']:
                if g['d0'] >= d: break
                e = min(d, g['d1']); m = (s.pd >= g['d0'] - 1e-6) & (s.pd <= e + 1e-6); P = s.path[m]
                if e < g['d1']: P = np.vstack([P, s.at_d(e)[0]])
                if len(P) > 1: o.append((P, g['mode'], g.get('col'), a))
        return o
    def rest(s, f):
        """the others, where they are at a frame: [(place, [(points, strength)], colour, strength of the dot)]"""
        o = []
        for q in s.C.get('others') or []:
            if not any(g['fb'] > g['fa'] for g in q['segs']): continue      # (someone only waiting is not shown: the caption says it)
            if not q['f0'] <= f < q['f1'] + (q.get('fade') or 0): continue
            at_ = q['at']; L = []
            for g in q['segs']:
                if f < g['fa']: break
                r = g['cum']; dd = r[-1] * (1 if g['fb'] <= g['fa'] else ease((f - g['fa']) / (g['fb'] - g['fa']))); i = max(1, int(np.searchsorted(r, dd))); i = min(i, len(r) - 1); u = min(1, max(0, (dd - r[i - 1]) / max(1e-9, r[i] - r[i - 1]))); at_ = g['pts'][i - 1] + (g['pts'][i] - g['pts'][i - 1]) * u; a = 1 - ease((f - g['fb'] - s.HOLD) / s.GO)
                if a > .01 and g['fb'] > g['fa']: L.append((np.vstack([g['pts'][:i], at_]), a))
            o.append((at_, L, q.get('col'), (1 - ease((f - q['f1']) / q['fade'])) if q.get('fade') and f >= q['f1'] else 1, bool(q.get('nodot'))))
        return o
    def state(s, day, sc):                                             # who holds what on a day (prep_states.py), at the level of detail for this scale
        n = next((k for a, b, k in s.S if a <= day < b), None); lod = at.level(s.area, sc)
        if (n, lod) not in s._st:
            o = pickle.load(open(f'{at.D}/{s.area}/states/{n}.pkl', 'rb')); s._own[n, lod] = {}; [s._own[n, lod].setdefault(co.GROUP.get(k, k), []).append(g) for k, g in o['fills'][lod]]; s._st[n, lod] = ([(co.colour(co.GROUP.get(k, k) if n < '1918-10-30' or k not in co.HABS else k, n), at.path(g)) for k, g in o['fills'][lod]], at.lpath(o['lines'][lod]))
        return s._st[n, lod]
    def whole(s, name, day, sc):                                       # all of a country's land on a day, as one outline
        s.state(day, sc); n = next(k for a, b, k in s.S if a <= day < b); p = skia.Path(); lod = at.level(s.area, sc)
        if ('path', name, n, lod) not in s._own: [p.addPath(at.path(g)) for g in s._own[n, lod][name]]; s._own['path', name, n, lod] = p
        return s._own['path', name, n, lod]
    ST = {'place': ('s', 33, 7, .98), 'mid': ('s', 28, 4.6, .95), 'chabad': ('m', 26, 4.2, .9), 'town': ('r', 24, 3.4, .82)}; STEP = 6
    def view(s, f):
        sc = s.sc[f]; r = s.cam[f, 3]; cx, cy = s.ck[f]; a, b = math.cos(r) * sc, math.sin(r) * sc; return lambda P: np.stack([960 + a * (P[..., 0] - cx) - b * (P[..., 1] - cy), 540 + b * (P[..., 0] - cx) + a * (P[..., 1] - cy)], -1)
    def caps(s, cap):                                                  # a caption's lines, as even as they come, never over 1560 px
        t = cap['text']
        if t not in s._cap:
            from itertools import combinations; w = t.split(' '); n = max(1, math.ceil(width(t, 'm', 42) / 1560))
            while True:
                best = min(((max(width(x, 'm', 42) for x in q), q) for br in combinations(range(1, len(w)), n - 1) for q in [[' '.join(w[a:b]) for a, b in zip((0, *br), (*br, len(w)))]]), default=(9e9, []))
                if best[0] <= 1560: break
                n += 1
            s._cap[t] = best
        return s._cap[t]
    def kind(s, t, d, f=None):                                         # a stop of his is big while he is there, comes from it or goes to it (so with the others)
        if f is not None and any(a - 60 <= f <= b + 150 and abs(t[1] - x) + abs(t[2] - y) < 12 for a, b, x, y in s.vis2): return 'place'
        if t[3] != 'place': return t[3]
        v = t[4]['visits']; g = next((g for g in s.C['legs'] if g['d0'] - 1e-6 <= d <= g['d1'] + 1e-6), None)
        return 'place' if min(abs(q - d) for q in v) < 1 or (g and any(abs(q - e) < 1 for q in v for e in (g['d0'], g['d1']))) else 'chabad'
    def boxes(s, n, kd, X, Y):
        k, sz, dot, _ = s.ST[kd]; w = s._w.setdefault((n, kd), width(n, k, sz)); z = dot + 8
        return ((X + z, Y - sz * .5, X + z + w, Y + sz * .5), (X - z - w, Y - sz * .5, X - z, Y + sz * .5), (X - w / 2, Y - z - sz * .8, X + w / 2, Y - z), (X - w / 2, Y + z, X + w / 2, Y + z + sz * .8))
    def plan(s):
        """where every name stands and when, worked out once for the clip: a name keeps its side as long as it can, and never comes for less than a second"""
        N = len(s.date); F_ = list(range(0, N, s.STEP)) + [N - 1]; XY = np.array([[t[1], t[2]] for t in s.T]); CX = np.array([[n[3], n[4]] for n in s.N]).reshape(-1, 2); S_ = np.full((len(F_), len(s.T)), -1, np.int8); V = np.zeros((len(F_), len(s.N)), bool); was = {}; KD = {}
        for j, f in enumerate(F_):
            v = s.view(f); d = s.dist[f]; day = str(np.datetime64(int(s.date[f]), 'ms'))[:10]; T = [(40, 40, 480, 180)]; hit = lambda b, P=6: any(b[0] < q[2] + P and b[2] > q[0] - P and b[1] < q[3] + P and b[3] > q[1] - P for q in T)
            cap = next((q for q in s.C['captions'] if q['f0'] <= f < q['f1']), None)
            if cap: w, L = s.caps(cap); T.append((960 - w / 2 - 26, 1016 - (len(L) - 1) * 56 - 50, 960 + w / 2 + 26, 1080))
            h = v(s.at_d(d)[0]); R = [P for P, *_ in s.lines(f)] + [P for o in s.rest(f) for P, _ in o[1]]; g = next((g for g in s.C['legs'] if g['d0'] <= d + 1 and d < g['d1'] - .5), None)
            if g: R.append(s.path[(s.pd >= g['d0']) & (s.pd <= g['d1'])])       # (and the road ahead of him)
            R += [g['pts'] for o in s.C.get('others') or [] for g in o['segs'] if g['fa'] - 30 <= f < g['fb']]
            R = v(np.vstack([s.dense(P[s.thin(P, .5 / s.sc[f])], 9 / s.sc[f]) for P in R])) if R else np.zeros((0, 2)); R = R[(R[:, 0] > 0) & (R[:, 0] < 1920) & (R[:, 1] > 0) & (R[:, 1] < 1080)]; p = v(XY); xy = v(CX); q_ = CX
            for i, (a, b, t, _, _, sz, ls) in enumerate(s.N):
                if not a <= day < b: continue
                q = t.split('\n'); w = max(width(x, 'm', sz, ls) for x in q); hh = sz * 1.35 * len(q); X, Y = xy[i]; e = 40 if not V[j - 1, i] or j == 0 else 14; bx = (X - w / 2, Y - hh / 2, X + w / 2, Y + hh / 2)
                if bx[0] > e and bx[2] < 1920 - e and bx[1] > e and bx[3] < 1080 - e and not hit(bx, 8): V[j, i] = True; T.append((bx[0], Y - hh * .4, bx[2], Y + hh * .4))
            order = {'place': 0, 'mid': 1, 'chabad': 2, 'town': 3}; kd = [s.kind(t, d, f) for t in s.T]; vis = [i for i in range(len(s.T)) if 26 < p[i, 0] < 1894 and 26 < p[i, 1] < 1054]; vis.sort(key=lambda i: (order[kd[i]], 0 if s.T[i][3] == 'place' else 1, s.T[i][4].get('imp', 99) if s.T[i][3] == 'place' else 0, 0 if i in was else 1, s.T[i][4] if isinstance(s.T[i][4], int) else 0)); T.append((h[0] - 9, h[1] - 9, h[0] + 9, h[1] + 9))
            for i in vis:
                if order[kd[i]] < 3: T.append((*(p[i] - 5), *(p[i] + 5)))
            now = {}
            for i in vis:
                X, Y = p[i]; o = s.ST[kd[i]][2]; dotb = (X - o, Y - o, X + o, Y + o)
                if order[kd[i]] == 3 and hit(dotb, 2): continue
                B = s.boxes(s.T[i][0], kd[i], X, Y); seq = [was[i]] + [q for q in range(4) if q != was[i]] if i in was else range(4); own = (*(p[i] - 5), *(p[i] + 5))
                on = [int(((R[:, 0] > b[0] - 5) & (R[:, 0] < b[2] + 5) & (R[:, 1] > b[1] - 4) & (R[:, 1] < b[3] + 4)).sum()) if len(R) else 0 for b in B]; been = kd[i] == 'place' or (s.T[i][3] == 'place' and len(R) and np.hypot(*(R - p[i]).T).min() < 14)
                if been: seq = sorted(seq, key=lambda q: (on[q] > 3, on[q] > 0 and not (i in was and was[i] == q), on[q]))   # (off his road where it can be; a stop on the way on the picture always has its name)
                for q in seq:
                    b = B[q]
                    if b[0] < 20 or b[2] > 1900 or b[1] < 20 or b[3] > 1060 or any(b[0] < t[2] + 5 and b[2] > t[0] - 5 and b[1] < t[3] + 5 and b[3] > t[1] - 5 for t in T if t != own and not (been and t[2] - t[0] <= 19)): continue
                    if not been and on[q]: continue
                    now[i] = q; T += [b, dotb]; break
            was = now
            for i, q in now.items(): S_[j, i] = q
        def runs_(x):
            o = []; a = 0
            for j in range(1, len(x) + 1):
                if j == len(x) or x[j] != x[a]: o.append([a, j, x[a]]); a = j
            return o
        s.P, s.PC = {}, {}
        for i in range(len(s.T)):                                       # runs of one side: (from, to, side) in frames; blinks left out
            r = [q for q in runs_(S_[:, i]) if q[2] >= 0]
            for a, b, q in r:
                if b - a >= 10 or a == 0 or s.T[i][3] == 'place': s.P.setdefault(i, []).append((F_[a] if a else -99, F_[min(b, len(F_) - 1)] if b < len(F_) else N + 99, q))
        for i in range(len(s.N)):
            for a, b, q in runs_(V[:, i]):
                if q and (b - a >= 10 or a == 0): s.PC.setdefault(i, []).append((F_[a] if a else -99, F_[min(b, len(F_) - 1)] if b < len(F_) else N + 99))
    @staticmethod
    def dense(P, step):
        q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; k = np.linspace(0, q[-1], max(2, int(q[-1] / step) + 1)); return np.stack([np.interp(k, q, P[:, i]) for i in (0, 1)], 1)
    @staticmethod
    def thin(P, tol):
        """the points that matter at this scale (a line's shape kept to within `tol` km)"""
        if len(P) < 60: return np.arange(len(P))
        q = cv2.approxPolyDP((P * 64).astype(np.int32)[:, None], tol * 64, False)[:, 0]; k = np.zeros(len(P), bool); j = 0; R = (P * 64).astype(np.int32)
        for v in q:
            while j < len(R) and (R[j] != v).any(): j += 1
            if j < len(R): k[j] = True
        k[0] = k[-1] = True; return np.nonzero(k)[0]
    def at_d(s, d): i = min(max(np.searchsorted(s.pd, d), 1), len(s.pd) - 1); u = (d - s.pd[i - 1]) / max(1e-6, s.pd[i] - s.pd[i - 1]); return s.path[i - 1] + (s.path[i] - s.path[i - 1]) * min(1, max(0, u)), i
    def draw(s, f, layers='all'):
        C = s.C; W, H = 1920, 1080; sc = s.sc[f]; rot = s.cam[f, 3]; cx, cy = s.ck[f]; ms = int(s.date[f]); day = str(np.datetime64(ms, 'ms'))[:10]; lo, la = pc.tr(s.area)[1].transform(cx * 1000, -cy * 1000); fills = lines = None; co_, si_ = math.cos(rot) * sc, math.sin(rot) * sc
        scr = lambda p: (W / 2 + co_ * (p[0] - cx) - si_ * (p[1] - cy), H / 2 + si_ * (p[0] - cx) + co_ * (p[1] - cy)); d = s.dist[f]; here, hi = s.at_d(d) if len(s.pd) > 1 else (s.path[0], 0)
        def over(c, M, sc_):
            c.resetMatrix(); cap = next((q for q in C['captions'] if q['f0'] <= f < q['f1']), None); fade = lambda a, b: ease((f - a) / 21) * ease((b - f) / 21); X, Y = scr(here)
            # the way so far (one line for each trip, gone soon after he arrives), and the others' ways
            def way(P, mode, col, a):
                P = P[s.thin(P, .3 / sc)]; Q = np.stack([W / 2 + co_ * (P[:, 0] - cx) - si_ * (P[:, 1] - cy), H / 2 + si_ * (P[:, 0] - cx) + co_ * (P[:, 1] - cy)], 1); p = skia.Path(); p.addPoly([skia.Point(float(x), float(y)) for x, y in Q], False)
                st = lambda c_, w, **k: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=c_, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap, **k); c_ = skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)]) if col else ROUTE; lay = a < .99
                if lay: c.saveLayerAlpha(None, int(255 * a))
                if mode in ('sea', 'air'): c.drawPath(p, st(c_, 4 if mode == 'sea' else 4.5, PathEffect=skia.DashPathEffect.Make([8, 10] if mode == 'sea' else [.01, 10], 0)))
                else: c.drawPath(p, st(skia.ColorSetARGB(150, 250, 247, 240), 9.5)); c.drawPath(p, st(c_, 5))
                if lay: c.restore()
            others = s.rest(f)
            for _, L, col, a, _ in others:
                for P, b in L: way(P, 'rail', col, a * b)
            for P, m, col, a in s.lines(f): way(P, m, col, a)
            for i, R in s.PC.items():                                   # the countries: one place each
                a = max(fade(*q) for q in R)
                if a > .01:
                    _, _, t, x, y, sz, ls = s.N[i]; X0, Y0 = scr((x, y)); q = t.split('\n')
                    for j, v in enumerate(q): text(c, v, X0, Y0 + (j - (len(q) - 1) / 2) * sz * 1.35 + sz * .36, 'm', sz, skia.ColorSetARGB(180, 48, 40, 36), a, ls, 'c', .8, 8)
            for i, R in s.P.items():
                for a, b, q in R:
                    al = fade(a, b)
                    if al < .01: continue
                    n, x, y = s.T[i][:3]; kd = s.kind(s.T[i], d, f); k, sz, dot, o = s.ST[kd]; X0, Y0 = scr((x, y)); bx = s.boxes(n, kd, X0, Y0)[q]
                    c.drawCircle(X0, Y0, dot, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(255 * al), 251, 249, 244))); c.drawCircle(X0, Y0, dot * .68, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(225 * al), 33, 29, 26)))
                    text(c, n, (bx[0], bx[2], (bx[0] + bx[2]) / 2, (bx[0] + bx[2]) / 2)[q], (Y0 + sz * .34, Y0 + sz * .34, bx[3] - sz * .1, bx[3])[q], k, sz, INK, al * o, 0, 'lrcc'[q], .92, 9)
            for p, _, col, a, no in others:
                X, Y = scr(p)
                if no or np.hypot(X - scr(here)[0], Y - scr(here)[1]) < 1: continue
                for r, k in ((8.6, skia.Color(251, 249, 244)), (6.3, skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)]) if col else ROUTE), (2.3, skia.Color(251, 249, 244))): c.drawCircle(X, Y, r, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(k, int(255 * a))))
            X, Y = scr(here); col = next((g.get('col') for g in reversed(C['legs']) if g['d0'] < d), None)   # (a grey way keeps its grey dot at its end too)
            for r, col in ((9.5, skia.Color(251, 249, 244)), (7, skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)]) if col else ROUTE), (2.6, skia.Color(251, 249, 244))): c.drawCircle(X, Y, r, skia.Paint(AntiAlias=True, Color=col))
            dd, mo, hy = heb(ms); D_ = datetime.date(1970, 1, 1) + datetime.timedelta(days=ms // 86400000); mv = C.get('month_only') or []; vague = any(np.datetime64(a) <= np.datetime64(ms, 'ms') < np.datetime64(b) for a, b in (mv if mv and isinstance(mv[0], list) else [mv] if mv else []))
            text(c, (f'{mo} ' if vague else f'{gem(dd)} {mo} ') + gem(hy % 1000), 64, 108, 'h', 64, INK, 1, 0, 'l', .9, 12); text(c, (f'{MO[D_.month - 1]} ' if vague else f'{D_.day} {MO[D_.month - 1]} ') + str(D_.year), 66, 156, 'r', 30, skia.ColorSetARGB(215, 33, 29, 26), 1, 0, 'l', .95, 12)
            if cap:
                al = ease((f - cap['f0']) / 30) * ease((cap['f1'] - f) / 30); L = s.caps(cap)[1]
                for j, l in enumerate(L): text(c, l, W / 2, H - 64 - (len(L) - 1 - j) * 56, 'm', 42, INK, al, 0, 'c', .94, 13)
        fr = [(col, p, s.whole(over, x.on, sc), dk, al) for x in s.fronts for col, p, over, dk, al in x.at(f)]
        q = s.date[np.clip(np.arange(f - 24, f + 25, 2), 0, len(s.date) - 1)]; n, k = np.unique(np.searchsorted(s.S0, q, 'right') - 1, return_counts=True); mix = [(m / 25, *s.state(s.S[max(0, i)][0], sc)) for i, m in zip(n, k)]   # (when borders change, the old give way to the new over most of a second)
        return s.a.frame(lo, la, sc, (), None, rot, W, H, over, fronts=fr, mix=mix)[0]
if __name__ == '__main__':
    import time; t = time.time(); F = Film(sys.argv[1]); print('ready', round(time.time() - t, 1), flush=True)
    for f, o in zip(sys.argv[2::2], sys.argv[3::2]): t = time.time(); cv2.imwrite(o, F.draw(int(f))); print(f, round(time.time() - t, 2), flush=True)
