# Plan a country's name for a whole piece: the spots it stands at, each the middle-most clear spot of the country on its
# pictures, and the moments it is handed from one spot to the next, only while both are off the picture (the owner: names
# never pop or fade on the picture; a country on the picture is named). Prints labels_add entries for the itinerary.
#   python3 -I nameplan.py CLIP 'NAME' 'FILL' [--start lon,lat|none] [--end lon,lat|none|free] [--from DATE] [--until DATE]
#     FILL: the map fill the name is for (the canvas's 'n', e.g. 'Polish-Lithuanian Commonwealth'); several joined by '|'
#     --start: where the clip before leaves the name on its last picture (or none: not on it); --end: the same for the clip after
#     --from/--until: only that part of the clip (the name is the map's own, or another entry's, outside it)
# Needs out/CLIP_clip.json, out/draw_CLIP.json (dumpdraw.js, with the name not yet drawn: what it must keep clear of) and the
# canvas. Checks what journey.html checks: whole on the picture or sliding with the camera (never left cut off, still, at an
# edge or under the date or a standing caption), clear of the names drawn and of his route as drawn by then, inside the
# country at the zoom of the moment; and a stretch it fails anywhere it is not shown at all.
import sys, json, math, datetime as dt, numpy as np
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
from shapely.prepared import prep
A = sys.argv[1:]; CLIP, NAME, FILLS = A[0], A[1], A[2].split('|')
opt = {A[i]: A[i + 1] for i in range(3, len(A) - 1, 2)}
C = json.load(open(f'out/{CLIP}_clip.json')); CV = json.load(open(f"out/{C['canvas']}.json"))
cam = np.array([c[:3] for c in C['frames']['cam']], float); D = np.array(C['frames']['date'], dtype=np.int64); NF = len(cam)
DR = json.load(open(f'out/draw_{CLIP}.json')); DRf = np.array([d['f'] for d in DR])
P_ = lambda P: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in P if len(r[0]) >= 3])
fills = {}
for fl in CV['fills']: fills[fl['n']] = unary_union([fills.get(fl['n'], Polygon()), P_(fl['p'])])
EV = sorted(CV.get('events', []), key=lambda e: e['d'])
def state(day):
    G = dict(fills)
    for e in EV:
        if e['d'] > day: break
        q = P_(e['p'])
        for n in list(G): G[n] = G[n].difference(q)
        G[e['to']] = G.get(e['to'], Polygon()).union(q)
    return unary_union([G.get(n, Polygon()) for n in FILLS])
day = lambda f: dt.datetime.fromtimestamp(D[f] / 1000, dt.timezone.utc).strftime('%Y-%m-%d')
def fidx(s): return int(np.searchsorted(D, int(dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc).timestamp() * 1000)))
F0 = fidx(opt['--from']) if '--from' in opt else 0; F1 = fidx(opt['--until']) if '--until' in opt else NF
# the name's box on the picture: as drawn somewhere in the clip, else from its letters
bx = [n[2:] for d in DR for n in d['n'] if n[0] == NAME]
if bx: b = bx[len(bx) // 2]; HW, UP, DN = (b[2] - b[0]) / 2, None, None; HH = (b[3] - b[1]) / 2
else: HW = 13.6 * max(len(l) for l in NAME.split('\n')); HH = 12.5 * len(NAME.split('\n'))
HW += 2; UP, DN = HH * 1.44 + 2, HH * 0.56 + 2
print(f'{NAME}: half width {HW:.0f} px, frames {F0}-{F1}')
# the country's states over the clip (one per event day) and the frames each holds
days = [day(f) for f in range(NF)]; segs = []
for f in range(F0, F1):
    k = sum(1 for e in EV if e['d'] <= days[f])
    if not segs or segs[-1][0] != k: segs.append([k, f, f + 1])
    else: segs[-1][2] = f + 1
GS = {k: state(days[a]) for k, a, _ in segs}
SEG = np.zeros(NF, int)
for k, a, e in segs: SEG[a:e] = k
# how much of the picture the country covers (every half second): only where it covers 6% does a name count
SCR = box(0, 80, 1920, 960); W8 = np.zeros(NF)
for f in range(F0, F1, 30):
    cx, cy, s = cam[f]; g = GS[SEG[f]]
    if g.is_empty: continue
    vis = g.intersection(box(cx - 960 / s, cy - 460 / s, cx + 960 / s, cy + 420 / s)).area * s * s / SCR.area
    W8[f:f + 30] = 1.0 if vis >= float(opt.get('--min', 0.06)) else 0.0
# candidates: a grid over the country
U = unary_union(list(GS.values())); x0, y0, x1, y1 = U.bounds; STEP = float(opt.get('--step', 20))
import os
if os.environ.get('BOX'): x0, y0, x1, y1 = map(float, os.environ['BOX'].split(','))
cands = [(x, y) for x in np.arange(x0, x1, STEP) for y in np.arange(y0, y1, STEP) if U.contains(Point(x, y))]
def fixed(s):
    from pyproj import Transformer
    lo, la = map(float, s.split(','))
    S_ = {q['name']: q for q in json.load(open('frames.json'))}[C['canvas']]; T = Transformer.from_crs('EPSG:4326', S_['proj'], always_xy=True)
    xc, yc = T.transform(*S_['center']); k = S_['k'] / 1000; xx, yy = T.transform(lo, la); return (S_['W'] / 2 + (xx - xc) * k, S_['H'] / 2 - (yy - yc) * k)
start = opt.get('--start'); end = opt.get('--end', 'free')
FIX0 = fixed(start) if start not in (None, 'none', 'any') else None; FIX1 = fixed(end) if end not in ('none', 'free') else None
cands += [p for p in (FIX0, FIX1) if p]
sz = cam[:, 2]
# the route near each spot, with the distance along it each point is drawn at
P = np.array(C['path'], float); PD = np.array(C['pathd'], float); dist = np.array(C['frames']['dist'], float)
SF = DRf[(DRf >= F0) & (DRf < F1)]; DRi = {d['f']: d for d in DR}
def evaluate(x, y):
    X = sz * (x - cam[:, 0]) + 960; Y = sz * (y - cam[:, 1]) + 540
    near = (X + HW > -300) & (X - HW < 2220) & (Y + DN > -300) & (Y - UP < 1380)
    on = (X + HW > -40) & (X - HW < 1960) & (Y + DN > -40) & (Y - UP < 1120)
    anyon = (X + HW > 0) & (X - HW < 1920) & (Y + DN > 0) & (Y - UP < 1080)
    whole = (X - HW >= 0) & (X + HW <= 1920) & (Y - UP >= 0) & (Y + DN <= 1080)
    still = np.r_[False, np.abs(np.diff(X)) + np.abs(np.diff(Y)) < 1.3]
    near[:F0] = False; near[F1:] = False
    bad = np.zeros(NF, bool); out_ = np.zeros(NF, bool); cut = anyon & ~whole & still; HITS.clear(); INS.clear()
    # under the date's text, or a caption standing still, with the camera still
    for f in SF:
        d = DRi[f]; B = (X[f] - HW - 4, Y[f] - UP - 4, X[f] + HW + 4, Y[f] + DN + 4)
        if not on[f]: continue
        ov = lambda q: q and q[0] < B[2] and q[2] > B[0] and q[1] < B[3] and q[3] > B[1]
        if still[f] and (ov(d['d']) or ov(d['c'])): cut[f:f + 10] |= still[f:f + 10]
        hit_ = [n[0] for n in d['n'] if n[0] != NAME and ov(n[2:])]
        if hit_: bad[f:f + 10] = True; HITS.setdefault(hit_[0], []).append(f)
    # inside the country at the zoom then (the letters' line, 7 points)
    for k, a, e in segs:
        g = GS[k]
        if g.is_empty: out_[a:e] |= whole[a:e]; continue
        gp = prep(g.buffer(-4)); lo, hi = 0.0, 1200.0
        if not gp.contains(Point(x, y)): out_[a:e] |= whole[a:e]; continue
        for _ in range(9):
            m = (lo + hi) / 2
            if all(gp.contains(Point(x + j * m / 3, y)) for j in range(-3, 4)): lo = m
            else: hi = m
        # (counted where it is whole on the picture: a second in all of it reaching over the border while the camera sweeps
        #  out is let be)
        IF_ = float(opt.get('--inside', 1.0)); out_[a:e] |= whole[a:e] & (IF_ * HW / sz[a:e] > lo); INS.extend(np.flatnonzero(whole[a:e] & (IF_ * HW / sz[a:e] > lo)) + a)
    # his route through the letters, as drawn by then
    R = np.hypot(P[:, 0] - x, P[:, 1] - y) < (HW + 20) / max(sz[F0:F1].min(), 0.2)
    thru = np.zeros(NF, bool)
    if R.any():
        pp, pd = P[R], PD[R]
        for f in range(F0, F1, 6):
            if not on[f]: continue
            hw, up, dn = (HW - 3) / sz[f], (UP - 3) / sz[f], (DN - 3) / sz[f]
            m = (pd <= dist[f] + 1e-6) & (np.abs(pp[:, 0] - x) < hw) & (pp[:, 1] > y - up) & (pp[:, 1] < y + dn)
            if m.any(): thru[f:f + 6] = True
    # stretches near the picture: one that fails anywhere is not shown at all
    runs = []; f = F0
    while f < F1:
        if not near[f]: f += 1; continue
        e = f
        while e < F1 and near[e]: e += 1
        r = 0; cutlong = False
        for k in range(f, e):
            r = r + 1 if cut[k] else 0
            if r > 30: cutlong = True; break
        ok = not cutlong and not (bad[f:e] & on[f:e]).any() and thru[f:e].sum() <= 30 and out_[f:e].sum() <= 60
        if DBG is not None and f <= DBG < e and whole[DBG]:
            why = []
            if cutlong: why.append('cut at %.1f' % (k / 60))
            bb = np.flatnonzero(bad[f:e] & on[f:e])
            if len(bb): why.append('bad %.1f-%.1f (%d)' % ((f + bb[0]) / 60, (f + bb[-1]) / 60, len(bb)))
            if thru[f:e].sum() > 30: why.append('route %d' % thru[f:e].sum())
            if out_[f:e].sum() > 60: why.append('outside %d frames' % out_[f:e].sum())
            why.append({k: '%.0f-%.0f' % (min(v) / 60, max(v) / 60) for k, v in HITS.items() if f <= v[0] < e})
            if INS: why.append('outside %.0f-%.0f' % (min(INS) / 60, max(INS) / 60))
            WHY.append((int(x), int(y), round(f / 60), round(e / 60), why))
        shown = whole[f:e] & True
        if ok and anyon[f:e].sum() < 90 and f > 0 and e < NF: ok = False
        runs.append((f, e, ok, float((W8[f:e] * shown).sum()), int(shown.sum())))
        f = e
    return runs, anyon
import os
DBG = int(float(os.environ['DBG']) * 60) if os.environ.get('DBG') else None; WHY = []; HITS = {}; INS = []
SPOTS = []
for (x, y) in cands:
    runs, anyon = evaluate(x, y)
    if any(r[2] and r[3] > 0 for r in runs): SPOTS.append(((x, y), runs, anyon))
print(f'{len(cands)} candidates, {len(SPOTS)} useful')
if DBG is not None:
    import collections; cnt = collections.Counter(str(w[4][0]).split(' ')[0] for w in WHY); print('at', DBG / 60, cnt)
    for w in WHY[::max(1, len(WHY) // 25)]: print('  ', w)
    sys.exit()
# centrality: how far from the middle of the country's part on the picture, where it is shown
def centre_cost(xy, a, e):
    c = 0; n = 0
    for f in range(a, e, 60):
        cx, cy, s = cam[f]; g = GS[SEG[f]]
        v = g.intersection(box(cx - 960 / s, cy - 460 / s, cx + 960 / s, cy + 420 / s))
        if v.is_empty: continue
        m = v.centroid; c += math.hypot((xy[0] - m.x) * s, (xy[1] - m.y) * s); n += 1
    return c / n if n else 999
IV = []   # intervals: (start, end, spot index, value)
for i, (xy, runs, anyon) in enumerate(SPOTS):
    for f, e, ok, val, sh in runs:
        if ok and val > 0: IV.append((f, e, i, val * 60 - centre_cost(xy, f, e) * 0.4 * (e - f) / 60))
# (only the start spot on the first picture, or none there; only the end spot, or none, on the last)
def allowed(f, e, i):
    xy, an = SPOTS[i][0], SPOTS[i][2]
    if f <= F0 + 1 and an[F0] and start != 'any':
        if FIX0 is None or xy != FIX0: return False
    if e >= F1 - 1 and an[F1 - 1]:
        if end == 'none' or (FIX1 is not None and xy != FIX1): return False
    return True
IV = [q for q in IV if allowed(q[0], q[1], q[2])]
# (the best few spots for each stretch of time)
bk = {}
for q in IV: bk.setdefault((q[0] // 240, q[1] // 240), []).append(q)
IV = sorted(q for v in bk.values() for q in sorted(v, key=lambda q: -q[3])[:4])
print(f'{len(IV)} stretches to choose from')
# a spot off the picture from t for the hand-over's second, and the days moving there (a date in a hold names its first frame)
inc = np.r_[False, D[1:] > D[:-1]]
OFF = {}
def off(i):
    if i not in OFF:
        an = SPOTS[i][2].astype(np.int32); c = np.r_[0, np.cumsum(an)]; t = np.arange(NF)
        OFF[i] = (c[np.minimum(t + 61, NF)] - c[t]) == 0
    return OFF[i]
# best chain: each interval after the last, with a hand-over second between two spots where both are off the picture
n = len(IV); best = [None] * n
for j in range(n):
    f, e, i, v = IV[j]
    cand = (v, None, None)
    for k in range(j):
        f2, e2, i2, v2 = IV[k]
        if best[k] is None or e2 > f: continue
        if i2 == i: t = None; tot = best[k][0] + v
        else:
            if f - 60 <= e2: continue
            ok_ = np.flatnonzero(inc[e2:f - 60] & off(i2)[e2:f - 60] & off(i)[e2:f - 60])
            if not len(ok_): continue
            t = e2 + int(ok_[0])
            tot = best[k][0] + v
        if tot > cand[0]: cand = (tot, k, t)
    best[j] = cand
if not any(best): print('nothing'); sys.exit()
j = max(range(n), key=lambda q: best[q][0] if best[q] else -1e18); chain = []
while j is not None: chain.append((IV[j], best[j][2])); j = best[j][1]
chain.reverse()
from pyproj import Transformer
S_ = {q['name']: q for q in json.load(open('frames.json'))}[C['canvas']]; I_ = Transformer.from_crs(S_['proj'], 'EPSG:4326', always_xy=True)
xc, yc = Transformer.from_crs('EPSG:4326', S_['proj'], always_xy=True).transform(*S_['center']); kk = S_['k'] / 1000
ll = lambda x, y: I_.transform((x - S_['W'] / 2) / kk + xc, yc - (y - S_['H'] / 2) / kk)
iso = lambda f: dt.datetime.fromtimestamp(D[f] / 1000, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]
ents = []
for (f, e, i, v), t in chain:
    if ents and ents[-1][0] == i: ents[-1][2] = e; continue
    if ents: ents[-1][3] = t
    ents.append([i, t if t is not None else F0, e, None])
tot = W8[F0:F1].sum() / 60
cov = 0
for i, a, e, t in ents:
    an = SPOTS[i][2]; z = a; zz = t if t is not None else F1
    cov += (W8[z:zz] * an[z:zz]).sum() / 60
print(f'covers about {cov:.0f} of the {tot:.0f} s the country is a good part of the picture')
for i, a, e, t in ents:
    lo, la = ll(*SPOTS[i][0])
    print(f"  ('{NAME}', {lo:.3f}, {la:.3f}, '{iso(a)}', [], {repr(iso(t)) if t is not None else None}),   # on {a / 60:.1f}-{e / 60:.1f}s")
# where the country is a good part of the picture with no spot of the plan on it, and why the best spots for that time fail
COV = np.zeros(NF, bool)
for i, a, e, t in ents: COV[a:(t if t is not None else F1)] |= SPOTS[i][2][a:(t if t is not None else F1)]
gaps = []; f = F0
while f < F1:
    if W8[f] and not COV[f]:
        e = f
        while e < F1 and W8[e] and not COV[e]: e += 1
        if e - f >= 60: gaps.append((f, e))
        f = e
    else: f += 1
print('not named:', ', '.join(f'{a / 60:.1f}-{b / 60:.1f}s' for a, b in gaps))
