# Which names are on the map, where and when. One rule: a name is on the map for the whole time its place is on the picture, in one spot, on one side of its
# dot, at one size, or it is not there at all. It comes in and goes out over the picture's edge with the map. In the middle of the picture it may only come or go
# while the camera is really zooming (slowly, once), or when the country itself begins or ends. A name that a caption would cover for more than a moment is
# left off that whole stretch, so nothing pops back between two captions. His stops come first, then the countries, then the towns by weight.
# names_kept.json (tools/keep.py) holds the plan of the copy that was looked at: a name keeps its place and side from there unless something is in its way, and no other small
# names come in, so that a small change of the map does not shuffle the rest.
import os, json, math, numpy as np
STRICT = 1                                                              # who may come or go in the middle of the picture during a zoom: 0 all, 1 not the plain towns, 2 only his stops of the moment
EARLY = {'Haditch': '1812-12-15'}                                        # a town of no weight for Chabad until a day
PLAIN = {'Göteborg', 'Stockholm', 'Vichy', 'Nice', 'Marseille', 'Lisbon'}   # stops on the way: a town like any other (the owner: they can be much smaller)
import town_years as TY
WEIGHT = {k: [(d, 'chabad')] for k, d in TY.WEIGHT.items()}           # the bigger letters of a Chabad town, from when
# The owner, Dec 24: "Are they really all towns that mattered to Lubavitch/Chassidim or very important Jewish towns at the time???" They were not: about sixty had come
# along with the base map. Gone over one by one (tools/towns_ved.py counts each in Vedaata's text, and Chabadpedia's pages of towns): OUT is off the film; ONLY (town_years.py) is there just for its own time, with the source for each.
OUT = set('''Maloyaroslavets Gzhatsk Kaluga Tula Voronezh Belgorod Bryansk Roslavl Tver Yaroslavl Cherkassy Memel Tilsit Stettin Breslau Dresden Mitau Reval Zaslav Lutzk Ostroh Kremenitz Chudnov
    Krichev Kobrin Nesvizh Bar Tulchin Rechitza Mozyr Amtchislav Borodino Leipzig'''.split()) | {'Novgorod-Seversky', 'Velikiye Luki', 'Sergiev Posad'}
OUT |= TY.NONE; ONLY = TY.ONLY
HIDE = {'Otvotsk': '1935-07-01'}                                        # not on the map before he moves there
SIDE = (0, .03, .05, .06, .07, .08, .10, .11)                            # right of its dot if all else is equal, then left, above, below, the corners
SET = {('alter_rebbe', 'Haditch'): 6, ('alter_rebbe', 'Orel'): 1, ('rr1930', 'Warsaw'): 6, ('poland', 'Warsaw'): 6}                                          # a side given by hand, where what comes in the next piece asks for it: the Mitteler Rebbe's way out of Haditch ran through the word
GLIDE = {'alter_rebbe': (10415, 10485), 'frierdiker_rebbe': (1900, 2060)}                           # a pan in which a country's name may come in slowly, as in a zoom: Latvia and Lithuania come out from under the date there, and stayed without a name to 1927; Prussia goes in 1795 as the camera moves off it
FIRST = {'Lubavitch', 'Liadi', 'Horodok', 'Kopust', 'Bobruisk'}                                         # of the towns of the same weight, these are set down first
STEP, FADE = 6, 48                                                     # frames between looks; frames a name takes to come in the middle of the picture
class Item: pass
def looks(F):
    """how the camera stands at each look: (frames, to-screen for points, zooming?)"""
    N = len(F.date); fr = np.r_[np.arange(0, N - 1, STEP), N - 1]; sc, r = F.sc[fr], F.cam[fr, 3]; ck = F.ck[fr]; a, b = np.cos(r) * sc, np.sin(r) * sc
    def scr(x, y): return 960 + a * (x - ck[:, 0]) - b * (y - ck[:, 1]), 540 + b * (x - ck[:, 0]) + a * (y - ck[:, 1])
    ls = np.log(F.sc); rate = np.zeros(N); rate[10:-10] = np.abs(ls[20:] - ls[:-20]) * 3; z = rate > .07     # (more than 7% a second)
    i = 0; big = np.zeros(N, bool)
    while i < N:                                                       # (only a real zoom: by a quarter or more)
        if z[i]:
            j = i
            while j < N and z[j]: j += 1
            if abs(ls[min(j, N - 1)] - ls[i]) > .22: big[i:j] = True
            i = j
        else: i += 1
    return fr, scr, big[fr]
def runs(x):
    d = np.diff(np.r_[0, x.astype(np.int8), 0]); return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))
def tier(F, t, day):
    """the look of a town's name: by its weight for Chabad at the time, never by whether he is there just then"""
    w = [v for d, v in WEIGHT.get(t[0], ()) if d <= day]
    if w and (t[3] == 'town' or t[3] == 'place' and t[4].get('small')): return w[-1]
    if t[3] == 'place' and t[4]['name'] in PLAIN: return 'town'
    if t[3] != 'place': return t[3]
    p = t[4]; k = None
    for d, v in (F.C.get('tierk') or {}).get(p['name'], []):
        if d[:10] <= day: k = v
    for x0, y0, x1, y1, v in F.C.get('name_zone') or []:
        if x0 < p['xy'][0] < x1 and y0 < p['xy'][1] < y1 and p['name'] not in (F.C.get('name_full') or []) and (k or 1) <= 1: return 'chabad'
    if k is None and p.get('small') or day < EARLY.get(p['name'], ''): return 'town'   # (a stop on the way that meant nothing to Chabad then looks like any town, Piena too: settled)
    return 'hq' if k and k > 1.1 else 'mid' if k and k < .95 else 'place'
def plan(F, carry=None):
    """F.P: town -> [(from, to, side, look, comes slowly?, goes slowly?)], F.PC the same for the countries (side 0)"""
    fr, scr, zoom = looks(F); M = len(fr); N = len(F.date); days = [str(np.datetime64(int(F.date[f]), 'ms'))[:10] for f in fr]; F.lost = []
    # ---- the date's corner and the captions
    title = np.stack([np.full(M, 40.), np.full(M, 40.), np.maximum(F.TW[fr], np.maximum(F.TW[np.maximum(fr - 30, 0)], F.TW[np.minimum(fr + 30, N - 1)])), np.full(M, 180.)], 1); cap = np.full((M, 4), np.nan)
    for q in F.C['captions']:
        w, L = F.caps(q); m = (fr >= q['f0']) & (fr < q['f1']); cap[m] = (960 - w / 2 - 22, 1016 - (len(L) - 1) * 56 - 44, 960 + w / 2 + 22, 1090)
    # ---- the lines on the picture at each look, as points a few px apart
    R = []
    for j, f in enumerate(fr):
        d = F.dist[f]; o = [P for P, *_ in F.lines(f)] + [P for q in F.rest(f) for P, _ in q[1]]; g = next((g for g in F.C['legs'] if g['d0'] <= d + 1 and d < g['d1'] - .5), None)
        if g: o.append(F.path[(F.pd >= g['d0']) & (F.pd <= g['d1'])])
        o += [g['pts'] for q in F.C.get('others') or [] for g in q['segs'] if g['fa'] - 30 <= f < g['fb']]
        if o: p = F.view(f)(np.vstack([F.dense(P[F.thin(P, .5 / F.sc[f])], 9 / F.sc[f]) for P in o])); p = p[(p[:, 0] > -200) & (p[:, 0] < 2120) & (p[:, 1] > -60) & (p[:, 1] < 1140)]
        else: p = np.zeros((0, 2))
        R.append(p)
    def online(B, a):                                                  # looks at which a box has a line through it
        o = np.zeros(len(B), bool)
        for k in range(len(B)):
            p = R[a + k]
            if len(p): b = B[k]; o[k] = ((p[:, 0] > b[0] - 5) & (p[:, 0] < b[2] + 5) & (p[:, 1] > b[1] - 4) & (p[:, 1] < b[3] + 4)).any()
        return o
    # ---- the T'chum's line: a small town's name goes to the side where the line does not run through it, if there is one
    TL = []
    for t, r in F.tch:
        if r is None: TL.append((t, None)); continue
        g = max(r); P = F.tchraw[(t, g)]; TL.append((t, np.vstack([F.dense(q, 1.) for q in P]) if P else None))
    def pale(B, a):
        """how much of a name the T'chum's line runs through (0 to 1), over the looks at which it is seen"""
        if not TL: return 0.
        w = np.nonzero((B[:, 0] > 0) & (B[:, 2] < 1920) & (B[:, 1] > 0) & (B[:, 3] < 1080))[0]; h = []
        for k in w[np.unique(np.linspace(0, len(w) - 1, min(9, len(w))).astype(int))] if len(w) else []:
            f = int(fr[a + k]); i = np.searchsorted([t for t, _ in TL], F.date[f], 'right') - 1
            if i < 0 or TL[i][1] is None: h.append(0.); continue
            p = F.view(f)(TL[i][1]); b = B[k]; p = p[(p[:, 0] > b[0] - 3) & (p[:, 0] < b[2] + 3) & (p[:, 1] > b[1] - 2) & (p[:, 1] < b[3] + 2)]; h.append(min(1., (len(p) and (np.ptp(p[:, 0]) + np.ptp(p[:, 1])) / (b[2] - b[0]))))
        return float(np.mean(h)) if h else 0.
    kept = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'names_kept.json'); kept = json.load(open(kept)).get(F.clip) if os.path.exists(kept) else None
    if kept and kept['n'] != N: kept = None                            # (the clip's timing has changed: planned afresh)
    done = []                                                          # what stands already: (first look, last look, boxes, dots or None, name)
    def clash(B, a, dot=None):
        o = np.zeros(len(B), bool); b = a + len(B)
        for x, y, Q, D, _ in done:
            u, v = max(a, x), min(b, y)
            if u >= v: continue
            p, q = B[u - a:v - a], Q[u - x:v - x]
            if p[:, 0].min() > q[:, 2].max() + 26 or p[:, 2].max() < q[:, 0].min() - 26 or p[:, 1].min() > q[:, 3].max() + 5 or p[:, 3].max() < q[:, 1].min() - 5: hit = False
            else: hit = (p[:, 0] < q[:, 2] + 5) & (p[:, 2] > q[:, 0] - 5) & (p[:, 1] < q[:, 3] + 3) & (p[:, 3] > q[:, 1] - 3)
            if dot is not None: e = dot[u - a:v - a]; hit = hit | ((e[:, 0] < q[:, 2] + 3) & (e[:, 2] > q[:, 0] - 3) & (e[:, 1] < q[:, 3]) & (e[:, 3] > q[:, 1]))
            if D is not None: e = D[u - x:v - x]; hit = hit | ((p[:, 0] < e[:, 2] + 1) & (p[:, 2] > e[:, 0] - 1) & (p[:, 1] < e[:, 3]) & (p[:, 3] > e[:, 1]))
            if dot is not None:                                        # (side by side on one line with no dot between them they read as one name: "GERMANY Posen")
                l, r = np.minimum(p[:, 2], q[:, 2]), np.maximum(p[:, 0], q[:, 0]); d = [(z[:, 0] + z[:, 2]) / 2 for z in (dot[u - a:v - a], D[u - x:v - x] if D is not None else dot[u - a:v - a])]
                c = (np.abs(p[:, 1] + p[:, 3] - q[:, 1] - q[:, 3]) < np.minimum(p[:, 3] - p[:, 1], q[:, 3] - q[:, 1])) & (r >= l) & (r - l < (26 if D is None else 13)) & ~np.any([(z > l - 4) & (z < r + 4) for z in d], 0)
                for x1, y1 in runs(c): c[x1:y1] = y1 - x1 >= 60 / STEP     # (in passing, while the camera moves, it does not matter)
                hit = hit | c
            o[u - a:v - a] |= hit
        return o
    def faults(B, a, X, Y, stop, line=True):
        """looks at which a name in these boxes would be wrong: on another, on a line, cut off at rest, or long under the date or a caption"""
        n = len(B); see = (B[:, 0] < 1920) & (B[:, 2] > 0) & (B[:, 1] < 1080) & (B[:, 3] > 0); v = np.hypot(np.gradient(X), np.gradient(Y)) * 60 / STEP if n > 2 else np.zeros(n)
        cut = see & ((B[:, 0] < 10) | (B[:, 2] > 1910) | (B[:, 1] < 8) | (B[:, 3] > 1072)); bad = cut & (v < 45); most = int((150 if stop else 75) / STEP)
        for q in runs(cut & ~bad):                                     # (sliding in or out is fine; half in and back again is not)
            if q[1] - q[0] > 240 / STEP: bad[q[0]:q[1]] = True
        for T in (title[a:a + n], cap[a:a + n]):
            with np.errstate(invalid='ignore'): h = see & (B[:, 0] < T[:, 2] + 13) & (B[:, 2] > T[:, 0] - 13) & (B[:, 1] < T[:, 3] + 13) & (B[:, 3] > T[:, 1] - 13)
            for q in runs(h):
                if q[1] - q[0] > most or (v[q[0]:q[1]] < 45).any(): bad[q[0]:q[1]] = True
        return see, bad
    def windows(see, bad, a, first, last, born=False, dies=False, strict=False, pan=None):
        """the stretches a name may stand: they begin and end off the picture, in a real zoom, or at the clip's own ends"""
        n = len(see); z = zoom[a:a + n] & (not strict); o = []; z = z | pan[a:a + n] if pan is not None else z
        for x, y in runs(~bad):
            sx = sy = False
            if x > 0 or (a == 0 and not first) or (a > 0 and see[0] and not born):
                if see[max(x - 1, 0)] or x == 0:
                    if not born or x > 0:
                        k = x
                        while k < y and see[k] and not z[k]: k += 1
                        sx = k < y and bool(see[k]); x = k
            if born and x == 0 and see[0]: sx = True
            if y < n or (not last and see[n - 1]) or dies:
                if y < n and (see[min(y, n - 1)] or see[y - 1]) or (y == n and see[n - 1] and a + n < M and not dies):
                    k = y
                    while k > x and see[k - 1] and not z[k - 1]: k -= 1
                    sy = k > x and bool(see[k - 1]); y = k
                elif dies and y == n and see[n - 1]: sy = True
            if y < n and not sy and y - x > 1 and not see[y - 1]: y -= 1      # (it was already off the picture)
            if y <= x: continue
            on = int(see[x:y].sum())
            if on * STEP < (150 if born or dies else 240 if sx or sy else 40): continue
            o.append((x, y, sx, sy, on))
        for p, q in list(zip(o, o[1:])):                               # (up for a few seconds, off for one, and back: then it only comes the second time)
            if q[0] - p[1] < 240 / STEP: d = min(p, q, key=lambda w: w[1] - w[0]); o = [w for w in o if w is not d or (d[1] - d[0]) * STEP >= 420 or (a == 0 and d[0] == 0)]
        return o
    F.P, F.PC = {}, {}; carry = carry or {}
    # ---- every stretch of every town on or near the picture
    its = []; tf = {(F.C.get('rename') or {}).get(k, k): v for k, v in (F.C.get('town_from') or {}).items()}
    vis = [(F.C['legs'][0]['d0'] if F.C['legs'] else 0)]
    for i, t in enumerate(F.T):
        X, Y = scr(t[1], t[2]); near = (X > -400) & (X < 2320) & (Y > -260) & (Y < 1340); v = tf.get(t[0])
        if v is not None and t[3] != 'place':
            if v < 0: continue
            if v > 0: near &= fr >= F.to(v)
        if t[0] in OUT: continue
        if t[0] in ONLY: W = ONLY[t[0]]; near &= np.array([any(W[k] <= d < W[k + 1] for k in range(0, len(W), 2)) for d in days])
        if t[0] in TY.NEAR and t[3] != 'place': near &= F.sc[np.minimum(fr, len(F.sc) - 1)] >= TY.NEAR[t[0]]
        if t[0] in HIDE: near &= np.array([d >= HIDE[t[0]] for d in days])
        for a, b in runs(near):
            if not ((X[a:b] > 0) & (X[a:b] < 1920) & (Y[a:b] > 0) & (Y[a:b] < 1080)).any(): continue
            q = Item(); q.i, q.a, q.b, q.X, q.Y, q.t = i, a, b, X[a:b], Y[a:b], t; q.k = carry[t[0]][1] if a == 0 and t[0] in carry else tier(F, t, days[(a + b) // 2]); on = (q.X > 0) & (q.X < 1920) & (q.Y > 0) & (q.Y < 1080); q.on = int(on.sum()); q.stop = False
            q.late = (v is not None and v > 0 and t[3] != 'place' and a == int(np.searchsorted(fr, F.to(v)))) or (t[0] in HIDE and a > 0 and days[a - 1] < HIDE[t[0]])
            if t[3] == 'place':
                d = F.dist[fr[a:b]]; lo, hi = d[on].min() - 1, d[on].max() + 1; q.stop = any(lo <= w <= hi for w in t[4]['visits'])
            q.stop = q.stop or any(f0 - 60 <= fr[b - 1] and f1 + 60 >= fr[a] and abs(t[1] - x) + abs(t[2] - y) < 12 for f0, f1, x, y in F.vis2)
            if q.stop and t[0] in ONLY and a > 0 and any(days[a - 1] < w <= days[a] for w in ONLY[t[0]][::2]): q.late = True   # (a stop of his whose time begins on the picture comes in slowly: he is on his way there)
            q.kk = q.k + '+' * bool(q.stop)                            # (his dot is bigger than the town's: there is room for the name with his dot there too, film.py staying())
            q.was = None
            if kept:
                h = [(min(z[1], fr[b - 1]) - max(z[0], fr[a]), z[2]) for z in kept['T'].get(f'{t[0]}|{t[1]:.0f}|{t[2]:.0f}', ())]; h = max(h) if h else (0, None); q.was = h[1] if h[0] > 0 else None
            q.keep = a == 0 and t[0] in carry; q.o = (0 if q.stop else .5 if q.keep else 2, {'hq': 0, 'place': 1, 'mid': 1, 'chabad': 2, 'town': 3}[q.k], 0 if t[3] == 'place' or t[0] in FIRST else 1, 0 if t[0] in carry and a == 0 else 1, t[4].get('imp', 99) if t[3] == 'place' else t[4] if isinstance(t[4], (int, float)) else 9, -q.on); its.append(q)
    for i, (d0, d1, txt, x, y, sz, ls) in enumerate(F.N):
        X, Y = scr(x, y); L = txt.split('\n'); w = max(F.w(v, 'm', sz, ls) for v in L); h = sz * 1.35 * len(L) - sz * .2; ok = np.array([d0 <= d < d1 for d in days]); near = ok & (X > -w / 2 - 240) & (X < 2160 + w / 2) & (Y > -h - 240) & (Y < 1320 + h)      # (well past the edges: with the camera moving fast a name is on the picture two looks after it was off it, and was taken for one coming up out of nowhere)
        for a, b in runs(near):
            q = Item(); q.i, q.a, q.b, q.X, q.Y, q.t, q.k, q.stop = i, a, b, X[a:b], Y[a:b], (txt,), 'land', False; q.box = np.stack([q.X - w / 2, q.Y - h / 2, q.X + w / 2, q.Y + h / 2], 1); q.born = a > 0 and not ok[a - 1]; q.dies = b < M and not ok[b]; q.o = (1, 0, 0, 0, -sz, 0); its.append(q)
    def room(B, q):
        """looks at which the name of a stop would take the place of each country's name (or stand right beside it on one line)"""
        for l in its:
            if l.k != 'land' or l.b <= q.a or l.a >= q.b: continue
            u, v = max(l.a, q.a), min(l.b, q.b); p, r = B[u - q.a:v - q.a], l.box[u - l.a:v - l.a]; h = np.zeros(len(B), bool); m = 26 * (np.abs(p[:, 1] + p[:, 3] - r[:, 1] - r[:, 3]) < r[:, 3] - r[:, 1])
            h[u - q.a:v - q.a] = (p[:, 0] < r[:, 2] + 5 + m) & (p[:, 2] > r[:, 0] - 5 - m) & (p[:, 1] < r[:, 3] + 3) & (p[:, 3] > r[:, 1] - 3) & (r[:, 0] > 8) & (r[:, 2] < 1912) & (r[:, 1] > 8) & (r[:, 3] < 1072); yield h
    def stay(B, q, D=None):
        """a name the piece before left standing, which cannot stay to the end of its stretch: the look at which it is gone (it goes slowly, before anything gets in its way)"""
        see, bad = faults(B, 0, q.X, q.Y, q.stop); bad = bad | (see & clash(B, 0, D)) | (online(B, 0) & see); n = np.nonzero(bad)[0]; k = int(n[0]) if len(n) else len(B); return int(min(len(B) - 1, max(60 // STEP, k)))
    def put(its):
        """names set down one after the other; what stands at the end is in F.P, F.PC and F.lost"""
        F.P, F.PC, F.lost = {}, {}, []; del done[:]
        for q in its:
            first, last = q.a == 0 and (not carry or q.t[0] in carry), q.b == M
            if q.k == 'land':
                see, bad = faults(q.box, q.a, q.X, q.Y, False); bad |= see & clash(q.box, q.a)
                g = GLIDE.get(F.clip, (0, 0)); W = windows(see, bad, q.a, first, last, q.born, q.dies, strict=STRICT > 1, pan=(fr >= g[0]) & (fr < g[1]))
                if q.a == 0 and q.t[0] in carry and see[0] and not (W and W[0][0] == 0):
                    k = stay(q.box, q); F.PC.setdefault(q.i, []).append((-99, int(fr[k]), 0, 'land', False, True)); done.append((0, k, q.box[:k], None, q.t[0])); W = [(x, y, sx, sy, on) for x, y, sx, sy, on in W if x >= k + 40]
                for x, y, sx, sy, on in W: F.PC.setdefault(q.i, []).append((int(fr[q.a + x]) if q.a + x else -99, int(fr[min(q.a + y, M - 1)]) if q.a + y < M else N + 99, 0, 'land', sx, sy)); done.append((q.a + x, q.a + y, q.box[x:y], None, q.t[0]))
                continue
            o = F.ST[q.k][2] + 1; D = np.stack([q.X - o, q.Y - o, q.X + o, q.Y + o], 1); best = None
            for side in range(8):
                B = np.stack(F.boxes(q.t[0], q.kk, q.X, q.Y)[side], 1); see, bad = faults(B, q.a, q.X, q.Y, q.stop); see = see | ((q.X > 0) & (q.X < 1920) & (q.Y > 0) & (q.Y < 1080)); c = see & clash(B, q.a, D); ln = online(B, q.a) & see
                if not q.stop: c = c | ln
                over = sum(int((h & see).sum()) for h in (room(B, q) if q.stop else ()))      # (of its sides the one that leaves the country's name its place: Riga stood on LATVIA)
                W = windows(see, bad | c, q.a, first, last, q.late, strict=not q.stop and (STRICT > 1 or STRICT and q.k == 'town')); on = sum(w[4] for w in W); score = (on - (1.0 * sum(int(ln[x:y].sum()) for x, y, *_ in W) if q.stop else 0) - .5 * over + (9e3 if q.a == 0 and q.t[0] in carry and carry[q.t[0]][0] == side and W and W[0][0] == 0 else 0) + (.25 * on if any(w[2] == side for w in F.P.get(q.i, ())) else 0) + (9e3 if SET.get((F.clip, q.t[0])) == side else 0) + (.12 * on if q.was == side else 0) - SIDE[side] * on - (.4 * pale(B, q.a) * on if on and q.k in ('town', 'chabad') and q.t[0] not in FIRST else 0), )
                if on and (best is None or score > best[0]): best = (score, side, W, B)
                if q.stop: q.alt = getattr(q, 'alt', []) + [(int((see & (bad | c)).sum()) + .5 * int(ln.sum()), side, B, see)]
            if q.a == 0 and q.t[0] in carry and not (best and best[1] == carry[q.t[0]][0] and best[2][0][0] == 0):      # (it stood there when the piece before ended, and cannot stay: it goes slowly, and may come elsewhere later)
                side = carry[q.t[0]][0]; B = np.stack(F.boxes(q.t[0], q.kk, q.X, q.Y)[side], 1); k = stay(B, q, D); F.P.setdefault(q.i, []).append((-99, int(fr[k]), side, q.k, False, True)); done.append((0, k, B[:k], D[:k], q.t[0]))
                if best: _, side, W, B = best; best = (0, side, [w for w in W if w[0] >= k + 40], B)     # (not back at once on the other side of its dot)
                if best and not best[2]: best = None
            if best is None:
                if q.stop: F.lost.append((q.t[0], int(fr[q.a]), int(fr[q.b - 1]), min(q.alt)[0]))
                continue
            _, side, W, B = best
            for x, y, sx, sy, on in W: F.P.setdefault(q.i, []).append((int(fr[q.a + x]) if q.a + x else -99, int(fr[min(q.a + y, M - 1)]) if q.a + y < M else N + 99, side, q.k, sx, sy)); done.append((q.a + x, q.a + y, B[x:y], D[x:y], q.t[0]))
    its.sort(key=lambda q: q.o); stops = [q for q in its if q.stop]; rest = [q for q in its if not q.stop]; best = None
    for _ in range(5):                                                 # (a stop left without a name goes first and its neighbours move round it)
        for q in stops: q.alt = []
        put(stops); miss = [q for q in stops if any(n == q.t[0] and a == fr[q.a] for n, a, _, _ in F.lost)]; bad = sum(q.on for q in miss)
        if best is None or bad < best[0]: best = (bad, list(stops))
        if not miss: break
        stops = miss + [q for q in stops if q not in miss]
    for q in stops: q.alt = []
    put(best[1] + rest)
    [r.sort() for q in (F.P, F.PC) for r in q.values()]; F.last = {F.T[i][0]: r[-1][2:4] for i, r in F.P.items() if r[-1][1] > N} | {F.N[i][2]: (0, 'land') for i, r in F.PC.items() if r[-1][1] > N}
