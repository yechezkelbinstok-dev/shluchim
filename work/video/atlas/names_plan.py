# The names of a whole part of the film, planned as one: python3 names_plan.py 1|2 [rounds]  ->  names_plan/part1.json (film.py reads its clip from there)
# The owner, notes 168-202: a name stands in one spot, on one side of its dot, at one size for its year; it never moves over for him, never blinks beside a caption or the date, never comes or goes in the middle of a still
# picture. So nothing here is a rule that takes a name off: each name is weighed over the whole part at once (`walk`). To stand is worth something every second, more for a town where he is and for the big ones. To stand on
# another name, under a caption or half over the edge while the picture is still costs much more than it is worth. To come or to go where one can see it costs too: most in a still picture, less while the camera zooms, nothing over the
# picture's edge. The cheapest way through the whole part is taken, so a name is never gone for a moment and back again: that would cost it twice.
# The side of the dot is chosen the same way, for the whole part, and gone over again (`rounds`) till the names together lose least.
import re, sys, os, json, math, time, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, names, town_years as TY, countries as co; from numba import njit, prange
A = os.path.dirname(os.path.abspath(__file__)); STEP = names.STEP; PER = 60 / STEP                                  # looks a second
WORTH = {'hq': 10., 'place': 3., 'mid': 2.8, 'chabad': 1.3, 'town': 1., 'land': 5.}; HERE = 9.                   # a second of a name on the picture; where he is just then
STILL, MOVE, ZOOM, EDGE = 60., 14., 3., .4                                                                       # what it costs to come or to go: in a still picture, while the camera goes along, in a zoom, by the edge
SIDE = np.array((0, .03, .05, .06, .07, .08, .10, .11))                                                         # right of its dot if all else is equal, then left, above, below, the corners
LOOKS = ('hq', 'place', 'mid', 'chabad', 'town')
OFF = [('Disna', 'frierdiker_rebbe', 10060, 10613), ('Polotzk', 'frierdiker_rebbe', 10060, 10613), ('Dokshitz', 'frierdiker_rebbe', 10060, 10613), ('Shklov', 'alter_rebbe', 8020, 8540), ('Kiev', 'frierdiker_rebbe', 8080, 10100), ('Philadelphia', 'france', 5400, 5900), ('Baltimore', 'france', 5400, 5900), ('Washington', 'france', 5400, 5900), ('Springfield', 'france', 5400, 5900), ('Vichy', 'rr1930', 0, 15881), ('Vichy', 'poland', 0, 7090),
       *((n, 'rr1930', 0, 40000) for n in ('Gander', 'Shannon'))]      # (Vichy: nothing there before June 1940; Gander and Shannon: never named, note 276)
HAND = {'Vichy': 3}                                                        # a town's side by hand (under its dot: FRANCE goes down past it in May 1940, his road to Paris and to Nice is above and right of it)
SIDES = ('RED ARMY', 'WHITE ARMY', 'WHITE\nARMY', 'UKRAINIAN\nNATIONALISTS', 'GERMAN AND\nAUSTRIAN ARMIES', 'T’CHUM\nHAMOSHAV', 'T’CHUM HAMOSHAV')                       # each side of the Civil War has its name as soon as it has land, however short it is (note 214)
class Part:
    def __init__(s, part):
        s.part = part; s.clips = film.PARTS[:6] if part == 1 else film.PARTS[6:]; plan = film.Film.plan; film.Film.plan = lambda F: None; hold = film.at.Atlas, film.FRONTS, film.co.PUSH
        film.at.Atlas = lambda a: None; film.FRONTS = {}; film.co.PUSH = []; s.F = []
        for c in s.clips: s.F.append(film.Film(c)); film.last(s.F[-1])                                          # (each leaves its dot for the next)
        film.Film.plan = plan; film.at.Atlas, film.FRONTS, film.co.PUSH = hold; F = s.F; s.n0 = np.r_[0, np.cumsum([len(f.date) for f in F])]; s.N = int(s.n0[-1])
        cat = lambda g: np.concatenate([g(f) for f in F]); s.ck, s.sc, s.rot, s.date, s.TW = cat(lambda f: f.ck), cat(lambda f: f.sc), cat(lambda f: f.cam[:, 3]), cat(lambda f: f.date), cat(lambda f: f.TW)
        s.fr = np.r_[np.arange(0, s.N - 1, STEP), s.N - 1]; s.M = len(s.fr); s.ci = np.searchsorted(s.n0, s.fr, 'right') - 1; s.day = np.array([str(np.datetime64(int(s.date[f]), 'ms'))[:10] for f in s.fr]); s.motion(); s.texts(); s.towns(); s.lands(); s.ways()
    def scr(s, x, y):
        a, b = np.cos(s.rot[s.fr]) * s.sc[s.fr], np.sin(s.rot[s.fr]) * s.sc[s.fr]; dx, dy = x - s.ck[s.fr, 0], y - s.ck[s.fr, 1]; return 960 + a * dx - b * dy, 540 + b * dx + a * dy
    def motion(s):
        """how the camera goes at each look: the zoom, in parts of the picture a second, and how fast the picture's middle moves in px a second"""
        l = np.log(s.sc[s.fr]); k = 3; p = np.pad(l, k, 'edge'); s.zoom = (p[2 * k:] - p[:-2 * k]) / (2 * k) * PER; c = s.ck[s.fr]; p = np.pad(c, ((k, k), (0, 0)), 'edge'); s.pan = np.hypot(*((p[2 * k:] - p[:-2 * k]) / (2 * k) * PER).T) * s.sc[s.fr]
        for j in s.n0[1:-1]: q = np.abs(s.fr - j) <= STEP * k; s.zoom[q] = 0; s.pan[q] = 0
    def texts(s):
        """the date's corner and the captions, at each look"""
        N = s.N; f = s.fr; s.said = []; w = np.maximum(s.TW[f], np.maximum(s.TW[np.maximum(f - 30, 0)], s.TW[np.minimum(f + 30, N - 1)])); s.title = np.stack([np.full(s.M, 52.), np.full(s.M, 48.), w - 6, np.full(s.M, 168.)], 1); s.cap = np.full((s.M, 4), -1e6)
        for F, o in zip(s.F, s.n0):
            for q in F.C['captions']: s.said.append((o + q['f0'], o + q['f1'], q['text'])); w, L = F.caps(q); m = (f >= o + q['f0'] - 4) & (f < o + q['f1'] + 4); s.cap[m] = (960 - w / 2 - 12, 1016 - (len(L) - 1) * 56 - 40, 960 + w / 2 + 12, 1080)
    def towns(s):
        T = {}; s.items = []
        for ci, F in enumerate(s.F):
            for t in F.T:
                q = T.setdefault(t[0], dict(name=t[0], at={}, place=False, imp=99)); q['at'][ci] = (float(t[1]), float(t[2])); q['place'] |= t[3] == 'place' or t[0] in names.THERE; q['imp'] = min(q['imp'], t[4].get('imp', 99) if t[3] == 'place' else t[4] if isinstance(t[4], (int, float)) else 9)
        for n, q in T.items():
            if n in names.OUT: continue
            c = [ci for ci in range(len(s.F)) if ci in q['at']]; at = np.array([q['at'][min(c, key=lambda k: abs(k - ci))] for ci in range(len(s.F))]); X, Y = s.scr(at[s.ci, 0], at[s.ci, 1]); on = (X > -500) & (X < 2420) & (Y > -80) & (Y < 1160); q['at_'] = at
            ok = np.ones(s.M, bool)
            if n in TY.ONLY: W = TY.ONLY[n]; ok &= np.array([any(W[k] <= d < W[k + 1] for k in range(0, len(W), 2)) for d in s.day])
            if n in names.HIDE: ok &= s.day >= names.HIDE[n]
            for ci, F in enumerate(s.F):
                v = {(F.C.get('rename') or {}).get(k, k): v for k, v in (F.C.get('town_from') or {}).items()}.get(n)
                if v is not None and v < 0 and not any(t[0] == n and t[3] == 'place' for t in F.T) and n not in TY.ONLY and (s.part == 2 or n in ('Netanya', 'Malachovka', 'Stockholm')): ok &= s.ci != ci
            if not (on & ok).any(): continue
            here = np.zeros(s.M, bool); rest = False                                 # he is there, or another of the Rebbeim: from when he comes near till he is well away
            for ci, F in enumerate(s.F):
                m = np.nonzero(s.ci == ci)[0]; f = s.fr[m] - s.n0[ci]; H = np.stack([np.interp(F.dist[f], F.pd, F.path[:, k]) for k in (0, 1)], 1) if len(F.pd) > 1 else np.repeat(np.float64(F.path[:1]), len(f), 0); e = np.hypot(*(H - at[ci]).T) * F.sc[f]; d = e < (13 if n in names.THERE else 5)      # (a look is every tenth of a second: he may pass a town he does not stop in between two of them)
                w = np.ones(21); near = np.convolve(d, w, 'same') > .5; r = np.convolve(d, np.ones(5), 'same') > 4.5; here[m] |= near & bool(r.any() or q['place'] and d.any()); rest |= bool(r.any())      # (r: he halts there)
                for f0, f1, x, y in F.vis2: here[m] |= (np.hypot(x - at[ci][0], y - at[ci][1]) < 12) & (f >= f0 - 60) & (f < f1 + 60)
            b = np.array([TY.look(n, d) for d in s.day]) if not s.small(n) else np.full(s.M, 'chabad'); q.update(X=X, Y=Y, ok=ok, on=on, here=here, stop=bool(here[on & ok].any()), kd=np.array([LOOKS.index(v) for v in b]), near=TY.NEAR.get(n, 0.) if not rest or n in names.YISROEL else 0., land=False); s.items.append(q)
        for q in s.items:                                              # the boxes of its eight places, for the look it has at the time (a town of his: far enough from its dot for his)
            n = q['name']; q['said'] = np.zeros(s.M, bool)                 # (a town that a caption speaks of has its name while the caption is up, however wide the view: Mezhibuzh at the birth of the Alter Rebbe, Anipoli, Slavita)
            for f0, f1, x in s.said:
                if re.search(r'\b' + re.escape(n) + r'\b', x): q['said'] |= (s.fr >= f0 - 40) & (s.fr < f1 + 10)
            W = '+' * q['stop']; B = {k: np.array([[float(v) for v in b] for b in s.F[0].boxes(n, LOOKS[k] + W, 0., 0.)]) for k in set(q['kd'].tolist())}; q['B'] = np.stack([B[k] for k in range(5) if k in B]); q['bi'] = np.array([sorted(B).index(k) for k in q['kd']])
            if (s.part, n) in names.FLIP: f_, e_ = names.FLIP[s.part, n]; B = q['B'].copy(); B[:, names.SET[s.part, n]] = B[:, e_]; q['bi'] = q['bi'] + len(B) * (s.fr < f_); q['B'] = np.concatenate([q['B'], B])      # (on the other side till then)
            q['r'] = np.array([s.F[0].ST[LOOKS[k]][2] for k in range(5)])[q['kd']] * 1. + (3. if q['stop'] else 0)
            q['w'] = np.maximum(np.where(q['said'], 25., 0.), np.array([WORTH[k] for k in LOOKS])[q['kd']] * (1.15 if n in names.FIRST else 1.)); q['pr'] = (0 if q['stop'] else 2, min(q['kd'][q['on'] & q['ok']]), 0 if n in names.FIRST else 1, q['imp'], n)
    def small(s, n): return s.part == 2 and n in names.YISROEL
    def room(s, q):
        import warnames, json; K = json.load(open(warnames.FILE)).get(f'{q[2]}|{q[0]}') if s.part == 1 and os.path.exists(warnames.FILE) else None; d = s.date[s.fr] / 86400000.
        return (d >= K[0][0]) & (d <= K[-1][0]) if K else np.ones(s.M, bool)
    def lands(s):
        import landways; f_ = landways.FILE(s.part); s.ways_ = None if os.environ.get('NOWAYS') or not os.path.exists(f_) else np.load(f_); F = s.F[0]
        if s.ways_ is not None and len(s.ways_['fr']) != s.M: s.ways_ = None
        for i, q in enumerate(F.N):
            d0, d1, txt, x, y, sz, ls = q[:7]; al = q[7] if len(q) > 7 else 'c'; mv = [G.mv.get(i) for G in s.F]
            if any(v is not None for v in mv): at = np.array([mv[ci][f - s.n0[ci]] if mv[ci] is not None else (x, y) for ci, f in zip(s.ci, s.fr)]); x, y = at[:, 0], at[:, 1]      # (an army's name, which drifts with its land: warnames.py)
            X, Y = s.scr(x, y); L = co.lines(txt); w = max(F.w(v, 'm', sz, ls) for v in L); h = sz * 1.35 * len(L) - sz * .2; ok = (s.day >= d0) & (s.day < d1) & s.room(q); x0 = {'l': 0, 'c': -w / 2, 'r': -w}[al] if len(al) == 1 else F.w(al, 'm', sz, ls) / 2 - w
            cut = np.zeros(s.M, bool); fast = False
            if s.ways_ is not None and (k_ := f'u{txt}|{d0}'.replace('\n', '~')) in s.ways_.files: fast = True; ok &= s.ways_[k_]; cut = s.ways_['c' + k_[1:]] if 'c' + k_[1:] in s.ways_.files else cut; ok &= ~cut      # (landways.py: only where its land has room for it)
            on = (X + x0 + w > -300) & (X + x0 < 2220) & (Y > -h - 200) & (Y < 1280 + h)
            if i >= co.FIRST_AGAIN:                                     # (the same name once more: only from when the first has left the picture, for six seconds or more, until this one has left it; the first waits for that)
                inn = lambda X, Y, x0, w, h: (X + x0 + w > 0) & (X + x0 < 1920) & (Y + h / 2 > 0) & (Y - h / 2 < 1080); o = [k for k in s.items if k['land'] and k['name'] == txt and k['i'] < co.FIRST_AGAIN]; own = np.zeros(s.M, bool); me = inn(X, Y, x0, w, h) & ok; m = 0
                for k in o: b = k['B'][0, 0]; own |= inn(k['X'], k['Y'], b[0], b[2] - b[0], b[3] - b[1]) & k['ok']
                use = np.zeros(s.M, bool)
                while m < s.M:
                    if not me[m] or own[m]: m += 1; continue
                    e = m
                    while e < s.M and me[e]: e += 1
                    if (~own[m:e]).sum() >= 60: use[m:e] = True
                    m = e
                ok = use
                for k in o: k['ok'] = k['ok'] & ~use
            if not (on & ok).any(): continue
            s.items.append(dict(name=txt, i=i, X=X, Y=Y, ok=ok, on=on, cut=cut, fast=fast, here=np.zeros(s.M, bool), stop=False, kd=np.zeros(s.M, int), bi=np.zeros(s.M, int), near=0., land=True, B=np.array([[[x0, -h / 2, x0 + w, h / 2]]]), r=np.zeros(s.M), w=np.full(s.M, max(WORTH['land'] * (1.2 if sz >= 26 else 1.), 160. * PER / max(4 * PER, (on & ok).sum()) if txt in SIDES else 0)), pr=(1, -sz, 0, 0, txt)))
    def ways(s):
        """the lines on the picture at each look, as points a few px apart, and where they run through a town's name on each of its sides"""
        import hashlib, pickle; h = hashlib.md5(b''.join([s.sc.tobytes(), s.ck.tobytes(), s.date.tobytes(), *[q['name'].encode() + q['X'].tobytes() + q['B'].tobytes() + q['bi'].tobytes() + q['ok'].tobytes() for q in s.items]])).hexdigest(); d = f'{film.at.D}/names_cache'; os.makedirs(d, exist_ok=True); cf = f'{d}/part{s.part}.pkl'
        if os.path.exists(cf):                                          # (the slow part, kept for as long as neither the camera nor the towns change)
            z = pickle.load(open(cf, 'rb'))
            if z['h'] == h and 'oi' in z: s.P, s.o, s.oi = z['P'], z['o'], z['oi']; [q.update(ln=a, tl=b) for q, a, b in zip(s.items, z['ln'], z['tl'])]; return
        P, o, oi = [], [0], []
        for ci, f in zip(s.ci, s.fr - s.n0[s.ci]):
            F = s.F[ci]; d = F.dist[f]; L = [p for p, *_ in F.lines(f)] + [p for q in F.rest(f) for p, _ in q[1]]; g = next((g for g in F.C['legs'] if g['d0'] <= d + 1 and d < g['d1'] - .5), None)
            if g: L.append(F.path[(F.pd >= g['d0']) & (F.pd <= g['d1'])])
            t = 0; V = F.view(f); now = F.dist[min(f + 150, len(F.dist) - 1)] > d + .5 or F.dist[max(0, f - 5)] < d - .05      # (the leg he is on, or sets out on within the next two or three seconds)
            for j, q in enumerate(L):
                if g and j == len(L) - 1: oi.append(o[-1] + (len(o_) if t else 0) if not now else -1)
                if len(q) > 1: p = V(F.dense(q[F.thin(q, .5 / F.sc[f])], 9 / F.sc[f])); p = p[(p[:, 0] > -20) & (p[:, 0] < 1940) & (p[:, 1] > -20) & (p[:, 1] < 1100)]; o_ = np.vstack([o_, p]) if t else p; t = 1
            if not g: oi.append(-1)
            if t: P.append(o_)
            o.append(o[-1] + (len(o_) if t else 0))
        s.P = np.vstack(P) if P else np.zeros((0, 2)); s.o = np.array(o); oi = np.array(oi); s.oi = np.where(oi < 0, s.o[1:], oi)      # (up to where the lines are that are drawn already: the countries' names keep off these alone, landways.py)
        s.tl = []
        for ci, F in enumerate(s.F):
            for t, r in F.tch: s.tl.append((t, None if r is None else np.vstack([F.dense(q, 1.) for q in F.tchraw[(t, max(r))]]) if F.tchraw[(t, max(r))] else None))
            break
        for q in s.items: q['ln'] = through(q['X'], q['Y'], q['on'], q['B'], q['bi'], s.P, s.o) if len(s.P) else np.zeros((len(q['B'][0]), s.M)); q['tl'] = s.tchum(q)
        pickle.dump({'h': h, 'P': s.P, 'o': s.o, 'oi': s.oi, 'ln': [q['ln'] for q in s.items], 'tl': [q['tl'] for q in s.items]}, open(cf, 'wb'))
    def tchum(s, q):
        o = np.zeros((q['B'].shape[1], s.M))
        if not s.tl or q['land']: return o
        T = np.array([t for t, _ in s.tl]); k = np.searchsorted(T, s.date[s.fr], 'right') - 1; co, si = np.cos(s.rot[s.fr]), np.sin(s.rot[s.fr]); at = q['at_'][s.ci]
        for j in np.unique(k):
            if j < 0 or s.tl[j][1] is None: continue
            L = s.tl[j][1]; L = L[np.hypot(*(L - at[0]).T) < 260]; m = np.nonzero((k == j) & q['on'] & q['ok'])[0][::5]
            for i in m:
                d = (L - at[i]) * s.sc[s.fr[i]]; x, y = co[i] * d[:, 0] - si[i] * d[:, 1], si[i] * d[:, 0] + co[i] * d[:, 1]
                for e in range(8):
                    b = q['B'][q['bi'][i], e]; h = (x > b[0] - 2) & (x < b[2] + 2) & (y > b[1] - 2) & (y < b[3] + 2)
                    if h.any(): o[e, i:i + 5] = min(1., (np.ptp(x[h]) + np.ptp(y[h])) / (b[2] - b[0]))
        return o
    # ---- the plan
    def pack(s, order):
        f = f'{A}/names_plan/lines.json'; s.rv = json.load(open(f)).get(str(s.part), {}) if os.path.exists(f) else {}      # (how much of a river or a border runs through the name on each side: tools/names_lines.py)
        for q in s.items:                                              # (OFF: by hand, a small town that has nothing to do with the scene and that a country's name must pass over)
            for n_, c_, a_, b_ in OFF:
                if q['name'] == n_ and c_ in s.clips: f_ = s.fr - int(s.n0[s.clips.index(c_)]); q['ok'] = np.asarray(q['ok'], bool) & ~((f_ >= a_) & (f_ < b_))
        k = max(q['B'].shape[0] for q in s.items); I = [s.items[i] for i in order]; n = len(I); s.B = np.zeros((n, k, 8, 4)); s.ns = np.zeros(n, int)
        for j, q in enumerate(I): b = q['B']; s.B[j, :len(b), :b.shape[1]] = b; s.ns[j] = b.shape[1]
        st = lambda k, t=float: np.stack([np.asarray(q[k], t) for q in I]); s.X, s.Y, s.on, s.ok, s.bi, s.r, s.w, s.here = st('X'), st('Y'), st('on', bool), st('ok', bool), st('bi', int), st('r'), st('w'), st('here', bool); s.land = np.array([q['land'] for q in I]); s.near = np.stack([np.where(q.get('said', False), 0., q['near']) * np.ones(s.M) for q in I]); s.stop = np.array([q['stop'] for q in I])
        T = np.array([np.datetime64(d[:10]) for d in s.day]).astype(int)                # (a name may stand a moment past its day if it goes better then: no more than two seconds, or half a year)
        for j in range(n):
            g = np.nonzero(s.ok[j])[0]
            if not len(g): continue
            m = np.arange(s.M); k = np.searchsorted(g, m); a = g[np.clip(k - 1, 0, len(g) - 1)]; b = g[np.clip(k, 0, len(g) - 1)]; near = lambda o: (np.abs(m - o) <= 20) & (np.abs(T - T[o]) < 183); s.w[j] = np.where(s.ok[j], s.w[j], 400. if I[j]['name'] in SIDES[:5] else np.where(near(a) | near(b), 1.5, 12.))
            if I[j].get('cut') is not None: s.w[j] = np.where(I[j]['cut'], 9000., s.w[j])      # (a country's name goes over to another place there: never while one sees it)
        def rv(n): v = np.array(s.rv.get(n, [0.] * 8), np.float32); return .15 * (v - v.min())                      # (it helps to choose the side, no more: a name is never taken off for a river)
        s.fast = np.array([bool(q.get('fast')) for q in I]); s.cuts = np.stack([q['cut'] if q.get('cut') is not None else np.zeros(s.M, bool) for q in I])
        s.ln = np.zeros((n, 8, s.M), np.float32)
        for j, q in enumerate(I): s.ln[j, :s.ns[j]] = q['ln'] * (.35 if q['stop'] else .8) + q['tl'] * .5 + rv(q['name'])[:s.ns[j], None]
        for j, q in enumerate(I):
            if q['name'] in HAND: s.ln[j, np.nonzero(np.arange(s.ns[j]) != HAND[q['name']])[0]] += 40.
        s.want = np.full(n, -1); hint = names.SET
        s.ev = np.ones((n, 2, s.M))                                    # (a country's name comes and goes with the land itself, at the very day it changes hands: that is no pop, it costs next to nothing just then)
        for j, q in enumerate(I):
            if not q['land']: continue
            for k, e in ((0, np.nonzero(np.diff(s.ok[j].astype(int)) == 1)[0] + 1), (1, np.nonzero(np.diff(s.ok[j].astype(int)) == -1)[0] + 1)):
                for m in e: s.ev[j, k, max(0, m - 3):m + 14] = .04
        for j, q in enumerate(I):
            if (s.part, q['name']) in hint: s.want[j] = hint[s.part, q['name']]
        # what it costs to come or go at each look, but for where the name itself is: over the second in which it fades
        w = int(PER * 1.2); av = lambda v: np.stack([np.convolve(np.pad(np.abs(v), (0, w)), np.ones(w) / w, 'full')[w - 1:w - 1 + s.M], np.convolve(np.abs(v), np.ones(w) / w, 'full')[:s.M]]); z, p = av(s.zoom), av(s.pan); u = np.clip((z - .05) / .20, 0, 1); v = np.clip((p - 30) / 150, 0, 1); s.cost = (STILL + (MOVE - STILL) * v) * (1 - u) + ZOOM * u; s.cost[0, 0] = 0; s.cost[1, -1] = 0
        return I
    def go(s, side, choose=False, up=None, i0=0, i1=None):
        n = len(side); up = np.zeros((n, s.M), np.bool_) if up is None else up; sc = np.zeros(n); lay(s.X, s.Y, s.on, s.ok, s.bi, s.r, s.w, s.here, s.land, s.near, s.stop, s.B, s.ns, s.ln, s.title, s.cap, s.sc[s.fr], np.hypot(s.pan, np.abs(s.zoom) * 500), s.cost, s.ev, side, up, sc, s.want, choose, i0, n if i1 is None else i1, s.cuts, s.fast); return up, sc
    def tell(s, I, side, up):
        """every coming and going one can see, by how the camera goes just then, and names left off"""
        L = []; c0 = s.cost
        for j, q in enumerate(I):
            for m in np.nonzero(np.diff(up[j].astype(int)))[0] + 1:
                if not s.on[j, m]: continue
                b = q['B'][q['bi'][m], side[j]]; p = (q['X'][m] + b[0], q['Y'][m] + b[1], q['X'][m] + b[2], q['Y'][m] + b[3]); g = min(p[0], 1920 - p[2], p[1], 1080 - p[3])
                if g < 30: continue
                k = 0 if up[j, m] else 1; c = c0[k, m]; ci = s.ci[m]; L.append((int(s.fr[m]), 'comes' if k == 0 else 'goes', q['name'].replace('\n', ' '), 'zoom' if c < 5.5 else 'pan' if c < (MOVE + STILL) / 2 else 'STILL', s.clips[ci][:8], int(s.fr[m] - s.n0[ci]), s.day[m], round(float(s.sc[s.fr[m]]), 2), int(p[0]), int(p[1])))
        L.sort(); open(f'{os.environ.get("OUT", A)}/names_tell{s.part}.txt', 'w').write('\n'.join(' '.join(map(str, q)) for q in L)); n = lambda w: sum(q[3] == w for q in L)
        print('come or go inside the picture:', len(L), '| in a zoom', n('zoom'), '| with the camera moving', n('pan'), '| still', n('STILL')); full = [(q['name'], float(((s.on[j] & s.ok[j]) & (q['X'] > 40) & (q['X'] < 1880) & (q['Y'] > 40) & (q['Y'] < 1040)).sum()) / 10, float((up[j] & s.on[j]).sum()) / 10) for j, q in enumerate(I)]
        print('least seen:', [(a.replace('\n', ' '), round(b), round(c)) for a, b, c in sorted(full, key=lambda q: q[2] - q[1])[:24]])
    def write(s, I, side, up, sc):
        """the plan, in frames of the whole part"""
        fr = s.fr; o = {'clips': {c: {'from': int(s.n0[i]), 'n': int(s.n0[i + 1] - s.n0[i])} for i, c in enumerate(s.clips)}, 'towns': {}, 'lands': {}}; s.report = []
        for j, q in enumerate(I):
            d = np.diff(np.r_[0, up[j].astype(int), 0]); R = []
            for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
                if not (s.on[j, a:b]).any(): continue
                sees = lambda m: (lambda x, y, z: x + z[0] < 1920 - (z[2] - z[0]) * .12 and x + z[2] > (z[2] - z[0]) * .12 and y + z[1] < 1080 - (z[3] - z[1]) * .12 and y + z[3] > (z[3] - z[1]) * .12)(q['X'][m], q['Y'][m], q['B'][q['bi'][m], side[j]]); R.append((int(fr[a]) if a else -99, int(fr[b]) if b < s.M else s.N + 99, bool(a) and bool(sees(a)), bool(b < s.M) and bool(sees(b))))      # (what is out of the picture then comes and goes at full strength: it had faded over its last second in the picture; note 285)
            if not R: continue
            if q['land']: o['lands'][str(q['i'])] = {'name': q['name'], 'on': R, 'd': [str(v)[:10] for v in s.F[0].N[q['i']][:2]]}
            else: k = q['kd']; c = np.r_[0, np.nonzero(np.diff(k))[0] + 1]; ci = int(s.ci[np.nonzero(up[j] & s.on[j])[0][0]]); o['towns'][q['name']] = {'side': int(side[j]), 'stop': q['stop'], 'at': [float(v) for v in q['at_'][ci]], 'size': [(int(fr[m]) if m else 0, LOOKS[k[m]]) for m in c], 'on': R}
        # (one name after another for the same land: the one goes as the other comes, never a moment without)
        V = [*o['lands'].values()]
        for a in V:
            for b in V:
                if a['d'][1] == b['d'][0]:
                    for x in range(len(a['on'])):
                        for y in range(len(b['on'])):
                            if a['on'][x][3] and b['on'][y][2] and abs(a['on'][x][1] - b['on'][y][0]) <= 2 * STEP: w_ = np.arange(max(0, b['on'][y][0] - 240), min(s.N, a['on'][x][1] + 240)); m = int(w_[min(len(w_) - 1, int(np.searchsorted(s.date[w_], np.datetime64(b['d'][0], 'ms').astype(np.int64))))]); a['on'][x] = (*a['on'][x][:1], m + names.TURN // 2, a['on'][x][2], names.TURN); b['on'][y] = (m - names.TURN // 2, b['on'][y][1], names.TURN, b['on'][y][3]); print('one after the other:', a['name'].replace('\n', ' '), '->', b['name'].replace('\n', ' '), m)
        # (a country that ends: its name is gone as its land takes the next one's colour, not after)
        for q in V:
            m = int(np.searchsorted(s.date, np.datetime64(q['d'][1], 'ms').astype(np.int64)))
            for x, r in enumerate(q['on']):
                if r[3] is True and 0 < m < s.N and m - 12 <= r[1] <= m + 150: q['on'][x] = (r[0], max(r[0] + 60, min(r[1], m + 18)), *r[2:]); print('ends', q['name'], q['d'][1], r[1], '->', q['on'][x][1])
        s.tell(I, side, up)
        os.makedirs(f'{A}/names_plan', exist_ok=True); json.dump(o, open(f'{A}/names_plan/part{s.part}.json', 'w'), ensure_ascii=False, indent=0); print('written', len(o['towns']), 'towns', len(o['lands']), 'countries')
@njit(cache=True)
def through(X, Y, on, B, bi, P, o):
    n = B.shape[1]; M = len(X); R = np.zeros((n, M))
    for m in range(M):
        if not on[m]: continue
        for e in range(n):
            b = B[bi[m], e]; x0, y0, x1, y1 = X[m] + b[0] - 5, Y[m] + b[1] - 3, X[m] + b[2] + 5, Y[m] + b[3] + 3
            for k in range(o[m], o[m + 1]):
                if x0 < P[k, 0] < x1 and y0 < P[k, 1] < y1: R[e, m] = 1; break
    return R
@njit(cache=True)
def hit(a, b, mx, my): return a[0] < b[2] + mx and a[2] > b[0] - mx and a[1] < b[3] + my and a[3] > b[1] - my
OUT_, IN_ = 45, 40                                                         # looks (tenths of a second): once gone a name stays away at least so long, once there it stays at least so long, else it blinks (notes 174 to 196)
@njit(cache=True)
def walk(rew, cin, cout, off, cut):
    """the best way through the part for one name: stands or not at each look; never away for less than OUT_ looks, nor there for less than IN_"""
    M = len(rew); R = np.zeros(M + 1)
    for m in range(M): R[m + 1] = R[m] + rew[m]
    A = np.zeros(M); fa = np.full(M, -1, np.int64); L = np.full(M, -1e9); fl = np.full(M, -1, np.int64); E = np.full(M, -1e9)      # A[m]: away at m and free to come at m + 1, fa: the look it left at (-1: never came); E[m]: comes at m; L[m]: goes at m (no longer there at m), fl: the look it came at
    E[0] = -cin[0]; be = -1e9; ke = -1
    for m in range(1, M):
        E[m] = A[m - 1] - cin[m] - R[m]
        k = 0 if m == 1 else m - IN_
        if m == 1 and E[0] > be: be = E[0]; ke = 0
        if k > 0 and E[k] > be: be = E[k]; ke = k
        L[m] = be + R[m] - cout[m]; fl[m] = ke
        A[m] = A[m - 1]; fa[m] = fa[m - 1]; k = m - OUT_ + 1
        if k > 0 and L[k] > A[m]: A[m] = L[k]; fa[m] = k
        c = m
        while c > 0 and cut[c]: c -= 1
        if c < m and (m + 1 == M or not cut[m + 1]):                       # (a country's name that goes over to another place: it comes there at once, not after so long)
            for k in range(max(1, m - OUT_), min(c + 2, m)):
                if L[k] > A[m]: A[m] = L[k]; fa[m] = k
    o = np.zeros(M, np.bool_); v = A[M - 1]; s = 0; k = fa[M - 1]
    for m in range(max(1, M - OUT_), M):
        if L[m] > v: v = L[m]; k = m
    for m in range(M):
        if E[m] + R[M] > v: v = E[m] + R[M]; s = 1; k = m
    if s:
        o[k:] = True; k = fa[k - 1] if k > 0 else -1
    while k > 0:
        e = fl[k]; o[e:k] = True; k = fa[e - 1] if e > 0 else -1
    return v, o
@njit(cache=True)
def lay(X, Y, on, ok, bi, r, w, here, land, near, stop, B, ns, ln, title, cap, sc, vel, cost, ev, side, up, score, want, choose, i0, i1, cuts, fast):
    """the names one after the other, each round those that stand already"""
    n, M = X.shape; rew = np.zeros(M); cin = np.zeros(M); cout = np.zeros(M); p = np.zeros(4); q = np.zeros(4); T = np.zeros((2, M)); PER = 10.
    # (how much comes and goes at each look already: names should not all come at once)
    for i in range(i0, i1):
        bs = -1e18; keep = np.zeros(M, np.bool_); be = side[i]; bt = 0.
        nb = 0; near_i = np.zeros(n, np.int64); nh = 0; here_i = np.zeros(n, np.int64)
        for j in range(n):                                                         # (a name set down later, but where he is just then: this one makes way for it)
            if j == i or land[j] or not stop[j]: continue
            for m in range(0, M, 4):
                if here[j, m] and ok[j, m] and on[i, m] and not here[i, m] and abs(X[i, m] - X[j, m]) < 640 and abs(Y[i, m] - Y[j, m]) < 130: here_i[nh] = j; nh += 1; break
        for j in range(i):
            for m in range(0, M, 4):
                if up[j, m] and on[i, m] and on[j, m] and abs(X[i, m] - X[j, m]) < 640 and abs(Y[i, m] - Y[j, m]) < 130: near_i[nb] = j; nb += 1; break
        for e in range(ns[i]):
            if not choose and e != side[i]: continue
            cut = 0.
            for m in range(M):
                rew[m] = 0; cin[m] = 0; cout[m] = 0
                if not on[i, m]: 
                    if not ok[i, m]: rew[m] = -5.
                    continue
                b = B[i, bi[i, m], e]; p[0] = X[i, m] + b[0]; p[1] = Y[i, m] + b[1]; p[2] = X[i, m] + b[2]; p[3] = Y[i, m] + b[3]
                see = p[0] < 1920 and p[2] > 0 and p[1] < 1080 and p[3] > 0; whole = p[0] > 8 and p[2] < 1912 and p[1] > 6 and p[3] < 1074; dot = (not land[i]) and X[i, m] > 0 and X[i, m] < 1920 and Y[i, m] > 0 and Y[i, m] < 1080
                if not (see or dot): 
                    if not ok[i, m]: rew[m] = -5.
                    continue
                g = min(p[0], 1920 - p[2], p[1], 1080 - p[3])                    # (how far inside the picture)
                f = min(1., max(0., (g + 10) / 60.)); cin[m] = .4 + (cost[0, m] - .4) * f * ev[i, 0, m]; cout[m] = .4 + (cost[1, m] - .4) * f * ev[i, 1, m]
                cin[m] += .8 * f * T[0, m]; cout[m] += .8 * f * T[1, m]
                v = min(1., vel[m] / 90.); u = w[i, m]
                if here[i, m]: u = 9.
                if not ok[i, m]: rew[m] = -w[i, m]; continue
                if fast[i]: rew[m] = 60.; continue                    # (a country's name whose way is planned, landways.py: it is up for as long as that says; what is in its way there makes room for it)
                if whole: 
                    x = u * (1 - ln[i, e, m])
                    if near[i, m] > 0 and sc[m] < near[i, m] and not here[i, m]: x = -.3 if sc[m] > near[i, m] * .55 else -.8
                else: x = -14. * (1 - v) if see and not (dot and here[i, m]) else 0.
                if hit(p, title[m], 6., 4.): x = -40. if hit(p, title[m], 0., 0.) else -6.
                if hit(p, cap[m], 8., 4.): x = -40. if hit(p, cap[m], 0., 0.) else -6.
                if not here[i, m]:
                    for k in range(nh):
                        j = here_i[k]
                        if not here[j, m] or not ok[j, m]: continue
                        b2 = B[j, bi[j, m], side[j]]; q[0] = X[j, m] + b2[0]; q[1] = Y[j, m] + b2[1]; q[2] = X[j, m] + b2[2]; q[3] = Y[j, m] + b2[3]; d = r[j, m]
                        if q[0] < 0 or q[2] > 1920 or q[1] < 0 or q[3] > 1080: continue
                        if hit(p, q, 9., 3.): x = min(x, -60.)
                        q[0] = X[j, m] - d; q[1] = Y[j, m] - d; q[2] = X[j, m] + d; q[3] = Y[j, m] + d
                        if hit(p, q, 2., 1.): x = min(x, -30.)
                        if not land[i]:
                            d = r[i, m]; a0 = X[j, m] + b2[0]; a1 = Y[j, m] + b2[1]; a2 = X[j, m] + b2[2]; a3 = Y[j, m] + b2[3]
                            if X[i, m] - d < a2 + 2 and X[i, m] + d > a0 - 2 and Y[i, m] - d < a3 + 1 and Y[i, m] + d > a1 - 1: x = min(x, -30.)
                for k in range(nb):
                    j = near_i[k]
                    if not up[j, m] or not on[j, m] or (here[i, m] and not here[j, m]): continue
                    b2 = B[j, bi[j, m], side[j]]; q[0] = X[j, m] + b2[0]; q[1] = Y[j, m] + b2[1]; q[2] = X[j, m] + b2[2]; q[3] = Y[j, m] + b2[3]
                    if hit(p, q, 9., 3.): 
                        x = min(x, -60. if hit(p, q, 1., -2.) else -9.)
                    elif hit(p, q, 24., -8.) and (land[i] or land[j] or side[j] != e or True):       # (side by side on one line with no dot between them they read as one name)
                        l = min(p[2], q[2]); h = max(p[0], q[0]); z = False
                        if not land[i] and l - 4 < X[i, m] < h + 4: z = True
                        if not land[j] and l - 4 < X[j, m] < h + 4: z = True
                        if not z: x = min(x, -5. * (1 - v))
                    if not land[j]:
                        d = r[j, m]; q[0] = X[j, m] - d; q[1] = Y[j, m] - d; q[2] = X[j, m] + d; q[3] = Y[j, m] + d
                        if hit(p, q, 2., 1.): x = min(x, -30.)
                    if not land[i]:
                        d = r[i, m]; b2 = B[j, bi[j, m], side[j]]; a0 = X[j, m] + b2[0]; a1 = Y[j, m] + b2[1]; a2 = X[j, m] + b2[2]; a3 = Y[j, m] + b2[3]
                        if X[i, m] - d < a2 + 2 and X[i, m] + d > a0 - 2 and Y[i, m] - d < a3 + 1 and Y[i, m] + d > a1 - 1: x = min(x, -30.)
                rew[m] = x; cut += 1
            for m in range(M): rew[m] /= PER
            t, o = walk(rew, cin, cout, on[i], cuts[i])
            t2 = t - abs(t) * 0.35 * (0., .03, .05, .06, .07, .08, .10, .11)[e] * 1.
            if want[i] == e: t2 += 1e6
            if t2 > bs: bs = t2; keep[:] = o; be = e; bt = t
        side[i] = be; up[i] = keep; score[i] = bt
        for m in range(1, M):
            if up[i, m] != up[i, m - 1] and on[i, m]:
                k = 0 if up[i, m] else 1
                for h in range(max(0, m - 6), min(M, m + 7)): T[k, h] += 1
if __name__ == '__main__':
    part = int(sys.argv[1]); rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 300; t0 = time.time(); S = Part(part); print('part', part, len(S.items), 'names', S.M, 'looks', round(time.time() - t0, 1), 's', flush=True)
    order = sorted(range(len(S.items)), key=lambda i: S.items[i]['pr']); I = S.pack(order); side = np.zeros(len(I), int); S.go(side, True); up, sc = S.go(side, True); print('first', round(sc.sum(), 1), round(time.time() - t0, 1), 's', flush=True)
    if os.environ.get('SEED'):                                           # (an earlier plan's sides, if they serve better to begin with)
        o = json.load(open(os.environ['SEED']))['towns']; s2 = np.array([min(o.get(q['name'], {}).get('side', side[j]), S.ns[j] - 1) if not q['land'] else side[j] for j, q in enumerate(I)]); c2 = S.go(s2)[1]; print('seed', round(c2.sum(), 1))
        if c2.sum() > sc.sum(): side[:] = s2
    side[:] = np.where(S.want >= 0, S.want, side)                        # (a side given by hand stays)
    up, sc = names.better(S, I, side, rounds, t0); S.write(I, side, up, sc)
