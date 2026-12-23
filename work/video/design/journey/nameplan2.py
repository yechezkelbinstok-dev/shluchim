# Every country's name in a piece, planned together (the owner, Dec 19: "You really need a name label systemic overhaul"):
# for each country, the spots its name stands at and the moments it is handed from one to the next, only while both are off
# the picture, so a name never pops or fades on it. Each spot is checked as journey.html draws it, over the whole stretch the
# name is near the picture: whole on the picture or sliding with the camera (never left cut off, still, at an edge or under
# the date or a standing caption), clear of the names drawn and of his route as drawn by then, inside its country at the zoom
# of the moment. Where the full name does not fit, a smaller or two-line form of it is tried (POLAND– / LITHUANIA).
#   python3 -I nameplan2.py CLIP CONFIG.json      (run in the build folder, after a build and dumpdraw.js of the piece)
# CONFIG: {"prev": clip before or null, "names": [{"name": "POLAND–LITHUANIA", "fill": ["Polish-Lithuanian Commonwealth"],
#          "from": date or null, "until": date or null, "two": "POLAND–\nLITHUANIA", "min": 0.06, "hide": [other map names]}]}
# Writes journeys/names/CLIP.json (journey.py's with_names) and prints what each name covers and where it is left off.
import sys, os, json, math, datetime as dt, numpy as np, shapely
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
CLIP, CFG = sys.argv[1], json.load(open(sys.argv[2]))
J_DIR = os.environ.get('JDIR', '/home/user/shetachim/work/video/design/journey')
C = json.load(open(f'out/{CLIP}_clip.json')); CV = json.load(open(f"out/{C['canvas']}.json"))
cam = np.array([c[:3] for c in C['frames']['cam']], float); D = np.array(C['frames']['date'], dtype=np.int64); NF = len(cam)
# (the camera's turn, as journey.html draws it: the conic maps of part 1 are turned a little, about 6 degrees)
ROT = np.array([(c[3] if len(c) > 3 else 0.0) for c in C['frames']['cam']], float); COS, SIN = np.cos(ROT), np.sin(ROT)
def scr(x, y):
    dx, dy = x - cam[:, 0], y - cam[:, 1]
    return 960 + cam[:, 2] * (COS * dx - SIN * dy), 540 + cam[:, 2] * (SIN * dx + COS * dy)
sz = cam[:, 2]; DR = json.load(open(f'out/draw_{CLIP}.json'))
key = lambda t: t.replace('\n', ' ').replace('– ', '–').strip()
PLANNED = {key(q['name']) for q in CFG['names']} | {key(h) for q in CFG['names'] for h in q.get('hide', [])}
# ---- what a name must keep clear of: every other name drawn (sampled every few frames), the date and the caption
OB, TX = [], []
for d in DR:
    if d['d']: TX.append((d['f'], *d['d']))
    if d['c']: TX.append((d['f'], *d['c']))
    for n in d['n']:
        if key(n[0]) not in PLANNED: OB.append((d['f'], *n[2:6]))
OB = np.array(OB, float).reshape(-1, 5); TX = np.array(TX, float).reshape(-1, 5)
STEPF = int(np.median(np.diff(sorted({d['f'] for d in DR})))) if len(DR) > 2 else 10
P = np.array(C['path'], float); PD = np.array(C['pathd'], float); dist = np.array(C['frames']['dist'], float)
inc = np.r_[False, D[1:] > D[:-1]]
# ---- the map's countries day by day
P_ = lambda Q: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in Q if len(r[0]) >= 3])
fills = {}
for fl in CV['fills']: fills[fl['n']] = unary_union([fills.get(fl['n'], Polygon()), P_(fl['p'])])
EV = sorted(CV.get('events', []), key=lambda e: e['d'])
days = [dt.datetime.fromtimestamp(x / 1000, dt.timezone.utc).strftime('%Y-%m-%d') for x in D]
nev = np.array([sum(1 for e in EV if e['d'] <= dd) for dd in days])
_st = {}
def state(k):
    # (built on the nearest day before that's already worked out, one event at a time: the same steps in the same order as
    #  from the start each time, but frierdiker_rebbe's 1918-1922 map has so many events that redoing them all for every
    #  day ran past the pipeline's time limit, Dec 20)
    if k not in _st:
        j = max([i for i in _st if i < k], default=0); G = dict(_st[j]) if j in _st else dict(fills)
        for e in EV[j:k]:
            q = P_(e['p']); qb = q.bounds
            for n in list(G):
                b = G[n].bounds
                if G[n].is_empty or b[0] > qb[2] or b[2] < qb[0] or b[1] > qb[3] or b[3] < qb[1]: continue   # (nowhere near: unchanged)
                G[n] = G[n].difference(q)
            G[e['to']] = G.get(e['to'], Polygon()).union(q)
        _st[k] = G
    return _st[k]
def fidx(s): return int(np.searchsorted(D, int(dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc).timestamp() * 1000)))
iso = lambda f: dt.datetime.fromtimestamp(D[f] / 1000, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]
from pyproj import Transformer
def proj(canvas):
    S_ = {q['name']: q for q in json.load(open('frames.json'))}[canvas]
    T = Transformer.from_crs('EPSG:4326', S_['proj'], always_xy=True); I = Transformer.from_crs(S_['proj'], 'EPSG:4326', always_xy=True)
    xc, yc = T.transform(*S_['center']); k = S_['k'] / 1000; W, H = S_['W'], S_['H']
    def px(lo, la): x, y = T.transform(lo, la); return (W / 2 + (x - xc) * k, H / 2 - (y - yc) * k)
    def ll(x, y): return I.transform((x - W / 2) / k + xc, yc - (y - H / 2) / k)
    return px, ll
px, ll = proj(C['canvas'])
# ---- where the clip before leaves each name on its last picture (the carry: only those may be on the first)
START = {}
if CFG.get('prev') and os.path.exists(f"out/{CFG['prev']}_clip.json"):
    Cp = json.load(open(f"out/{CFG['prev']}_clip.json")); pxp, llp = proj(Cp['canvas']); cp = Cp['frames']['cam'][-1]
    last = max(json.load(open(f"out/draw_{CFG['prev']}.json")), key=lambda d: d['f'])
    pplan = {key(q[0]): q for q in (json.load(open(f"{J_DIR}/journeys/names/{CFG['prev']}.json")) if os.path.exists(f"{J_DIR}/journeys/names/{CFG['prev']}.json") else []) if not q[5]}
    for n in last['n']:
        if key(n[0]) in PLANNED:
            X, Y = (n[2] + n[4]) / 2, (n[3] + n[5]) / 2; r_ = cp[3] if len(cp) > 3 else 0.0; u_, v_ = (X - 960) / cp[2], (Y - 540) / cp[2]
            mx, my = cp[0] + math.cos(r_) * u_ + math.sin(r_) * v_, cp[1] - math.sin(r_) * u_ + math.cos(r_) * v_
            q = pplan.get(key(n[0]))
            START[key(n[0])] = ((q[4][-1][1], q[4][-1][2]) if q[4] else (q[1], q[2])) + (q[0], q[6]) if q else (*llp(mx, my), n[0], {})
# ---- a name's box on the picture, for its text, type size and letter spacing (journey.html's country styles)
def boxof(text, size, ls):
    L = text.split('\n'); w = max(len(l) for l in L) * (0.62 * size + ls) / 2 + 2
    h = size * (1 + 1.32 * (len(L) - 1)) / 2
    return (w, h * 1.44 + 2, h * 0.56 + 2) if len(L) == 1 else (w, h + 2, h + 2)
DBGN = os.environ.get('DBGN'); DBGT = int(float(os.environ.get('DBGT', 0)) * 60)
BLOCK = []
if os.path.exists(f'out/whys_{CLIP}.json') and os.environ.get('FEEDBACK', '1') == '1':
    for r in json.load(open(f'out/whys_{CLIP}.json')):
        for w in r['w']:
            if w[2] == 'no': BLOCK.append((r['t'], r['x'], r['y'], int(float(w[0]) * 60), int(float(w[1]) * 60)))
PLAN = []
for spec in CFG['names']:
    NAME = spec['name']; FILLS = spec['fill']; MIN = spec.get('min', 0.06)
    F0 = fidx(spec['from']) if spec.get('from') else 0; F1 = fidx(spec['until']) if spec.get('until') else NF
    G = lambda f: unary_union([state(nev[f]).get(n, Polygon()) for n in FILLS])
    segs = []
    for f in range(F0, F1):
        if not segs or segs[-1][0] != nev[f]: segs.append([nev[f], f, f + 1])
        else: segs[-1][2] = f + 1
    # (the fills of one name joined, the seams between them closed: Moldavia and the Ottoman Empire, Austria and Hungary)
    GS = {k: (lambda g: g.buffer(3).buffer(-3) if len(FILLS) > 1 and not g.is_empty else g)(unary_union([state(k).get(n, Polygon()) for n in FILLS])) for k, a, e in segs}
    if all(g.is_empty for g in GS.values()): print(NAME, ': no land'); continue
    U = unary_union([g for g in GS.values() if not g.is_empty])
    # how much of the picture it covers, every half second
    SCR = box(0, 80, 1920, 960).area; W8 = np.zeros(NF); VF = np.ones(NF)
    for f in range(F0, F1, 30):
        g = GS[nev[f]]; cx, cy, s = cam[f]
        if g.is_empty: continue
        gv = g.intersection(box(cx - 960 / s, cy - 460 / s, cx + 960 / s, cy + 420 / s)); v = gv.area * s * s / SCR
        W8[f:min(F1, f + 30)] = 1.0 if v >= MIN else 0.0
        VF[f:min(F1, f + 30)] = gv.area / g.area   # (how much of the country's own land is on the picture)
    if W8.sum() < 60: print(NAME, ': not a good part of the picture anywhere'); continue
    # inside: for each day's country, on a grid, how far a line through each point stays inside it, left and right
    x0, y0, x1, y1 = U.bounds; R = 6.0
    gx = np.arange(x0 - 12, x1 + 12, R); gy = np.arange(y0 - 12, y1 + 12, R); XX, YY = np.meshgrid(gx, gy)
    HR = {}
    for k, g in GS.items():
        if g.is_empty: HR[k] = None; continue
        ins = shapely.contains_xy(g.buffer(-4), XX, YY)
        lft = np.zeros(ins.shape, np.int32); rgt = np.zeros(ins.shape, np.int32)
        for j in range(ins.shape[1]): lft[:, j] = np.where(ins[:, j], (lft[:, j - 1] + 1) if j else 1, 0)
        for j in range(ins.shape[1] - 1, -1, -1): rgt[:, j] = np.where(ins[:, j], (rgt[:, j + 1] + 1) if j < ins.shape[1] - 1 else 1, 0)
        HR[k] = (np.minimum(lft, rgt) - 1) * R
    def hr_at(k, x, y):
        H_ = HR[k]
        if H_ is None: return -1.0
        i = int(round((y - gy[0]) / R)); j = int(round((x - gx[0]) / R))
        return float(H_[i, j]) if 0 <= i < H_.shape[0] and 0 <= j < H_.shape[1] else -1.0
    # the forms to try: the full name, then smaller, then on two lines
    VAR = [(NAME, 25, 10), (NAME, 21, 7)]
    if spec.get('two'): VAR += [(spec['two'], 25, 3), (spec['two'], 21, 2)]
    # (and, last of all, small: in a crowded picture a small name is better than none; weighed down so it is the last choice)
    if spec.get('small', True): VAR += [(NAME, 18, 5)] + ([(spec['two'], 18, 2)] if spec.get('two') else [])
    # (spots only where the country is on the picture while it is a good part of it: the Ottoman Empire reaches to Egypt,
    #  but only Moldavia is on the pictures)
    VIS = unary_union([GS[nev[f]].intersection(box(cam[f][0] - 960 / sz[f], cam[f][1] - 540 / sz[f], cam[f][0] + 960 / sz[f], cam[f][1] + 540 / sz[f]))
                       for f in range(F0, F1, 60) if W8[f] and not GS[nev[f]].is_empty])
    STEP = max(10.0, math.sqrt(max(VIS.area, 1)) / 50); vx0, vy0, vx1, vy1 = VIS.bounds
    cands = [(x, y) for x in np.arange(vx0, vx1, STEP) for y in np.arange(vy0, vy1, STEP) if VIS.contains(Point(x, y))]
    st0 = START.get(key(NAME)); TRUNC = set()
    if st0: s0 = px(st0[0], st0[1]); cands.append(s0)
    # names planned before this one keep it off their spots
    OBn = np.concatenate([OB] + [q['_ob'] for q in PLAN]) if PLAN else OB
    PR = None
    def evaluate(x, y, var):
        text, size, ls = var; HW, UP, DN = boxof(text, size, ls)
        X, Y = scr(x, y)
        near = (X + HW > -300) & (X - HW < 2220) & (Y + DN > -300) & (Y - UP < 1380); near[:F0] = False; near[F1:] = False
        on = (X + HW > -40) & (X - HW < 1960) & (Y + DN > -40) & (Y - UP < 1120)
        # (on the picture, with 30 px to spare: the estimate of the name's box is a little tight against the page's own
        #  measure and its halo, and a name taken for off the picture faded half on it at an edge, Dec 20)
        anyon = (X + HW > -30) & (X - HW < 1950) & (Y + DN > -30) & (Y - UP < 1110)
        whole = (X - HW >= 0) & (X + HW <= 1920) & (Y - UP >= 0) & (Y + DN <= 1080)
        # (and on the piece's last picture whole with 16 px to spare: POLAND hugging the foot of rr1930's last picture could not
        #  be taken over by poland, whose first picture then lacked it, a jump at the seam, Dec 23. Only there: as a rule for
        #  every frame it counted names near an edge as cut off and lost spots that read well (SWEDEN, all 52 s of it in
        #  alter_rebbe, Dec 23))
        whole16_end = bool((X[NF - 1] - HW >= 16) & (X[NF - 1] + HW <= 1904) & (Y[NF - 1] - UP >= 16) & (Y[NF - 1] + DN <= 1064))
        spd = np.r_[0.0, np.abs(np.diff(X)) + np.abs(np.diff(Y))]; still = np.r_[False, spd[1:] < 1.3]
        def meets(rows, PD_=7.5):   # (journey.html keeps 7 px between names (PAD); a little more, for the frames between the samples)
            fo = rows[:, 0].astype(int); m = (X[fo] - HW - PD_ < rows[:, 3]) & (X[fo] + HW + PD_ > rows[:, 1]) & (Y[fo] - UP - PD_ < rows[:, 4]) & (Y[fo] + DN + PD_ > rows[:, 2])
            out = np.zeros(NF + STEPF + 1, bool)
            for f in np.unique(fo[m]): out[f:f + STEPF] = True
            return out[:NF]
        bad = meets(OBn) & on
        cut = (anyon & ~whole & still) | (meets(TX, 1) & still & on)
        out_ = np.zeros(NF, bool)
        OFS = np.array([0, 4, 8, 14, 22, 34, 50, 75, 110, 160, 240])
        for k, a, e in segs:
            h = hr_at(k, x, y)
            if h < 0: out_[a:e] = whole[a:e]; continue
            # (the line through the middle and, at the zoom of each frame, the lines through the top and the foot of the letters)
            hu = np.array([min(h, hr_at(k, x, y - o), hr_at(k, x, y + o)) for o in OFS])
            ix = np.minimum(np.searchsorted(OFS, max(UP, DN) * 0.6 / sz[a:e]), len(OFS) - 1)
            # (counted with the camera at rest or slow: zooming out fast, a name may reach over a border for a moment)
            out_[a:e] = whole[a:e] & (HW * 0.92 / sz[a:e] > hu[ix]) & (spd[a:e] < 3.0)
            if os.environ.get('DBGXY') == '%d,%d' % (x, y) and a <= DBGT < e: print('  inside', var, k, h, list(hu), HW, sz[DBGT], ix[DBGT - a])
        thru = np.zeros(NF, bool); Rm = np.hypot(P[:, 0] - x, P[:, 1] - y) < (HW + 20) / max(sz[F0:F1].min(), 0.2)
        if Rm.any():
            pp, pd = P[Rm], PD[Rm]
            fs = np.flatnonzero(on[F0:F1:6]) * 6 + F0; sf = sz[fs][None, :]; cs, sn = COS[fs][None, :], SIN[fs][None, :]
            du = (pp[:, 0] - x)[:, None] * cs - (pp[:, 1] - y)[:, None] * sn; dv = (pp[:, 0] - x)[:, None] * sn + (pp[:, 1] - y)[:, None] * cs
            m = ((pd[:, None] <= dist[fs][None, :] + 1e-6) & (np.abs(du) < (HW - 3) / sf) & (dv > -(UP - 3) / sf) & (dv < (DN - 3) / sf)).any(axis=0)
            for f in fs[m]: thru[f:f + 6] = True
        runs = []; f = F0
        while f < F1:
            if not near[f]: f += 1; continue
            e = f
            while e < F1 and near[e]: e += 1
            c = cut[f:e]; cl = False
            if c.any():
                ix = np.flatnonzero(np.diff(np.r_[0, c.astype(np.int8), 0])); cl = (ix[1::2] - ix[::2]).max() > 30
            ok = not cl and not bad[f:e].any() and thru[f:e].sum() <= 30 and out_[f:e].sum() <= 60
            # (and not on the picture, for more than half a second, while its country is only a sliver of it: it comes in with
            #  its land as the camera brings it in. UNITED STATES stood in the Maine corner of the Atlantic view as the Rebbe and
            #  his mother's ship comes to New York, the United States 1-4% of the picture there: the owner, Dec 23, "on New
            #  England when the Rebbe and his mother are coming to NYC")
            # (a sliver: under its share of the picture with under a fifth of its land on it. Not a small country wholly on it,
            #  nor a big one half on it (ITALY over its north in france lost 25 s, POLAND the first 13 s of poland at half),
            #  AUSTRIA and BULGARIA in rr1930 lost their names to the rule without this, Dec 23)
            if ok and (whole[f:e] & (W8[f:e] < 0.5) & (VF[f:e] < 0.2)).sum() > 30: ok = False
            if ok and e >= NF and anyon[NF - 1] and not whole16_end: ok = False   # (on the last picture: 16 px to spare)
            # (and the spots round it too: a spot 15 px off the one the page would not show failed the same way, Dec 20)
            if ok and any(t_ == text and abs(bx_ - x) < 40 and abs(by_ - y) < 40 and b0_ < e and b1_ > f for t_, bx_, by_, b0_, b1_ in BLOCK): ok = False
            if ok and anyon[f:e].sum() < 90 and f > 0 and e < NF: ok = False
            runs.append((f, e, ok, float((W8[f:e] * whole[f:e]).sum())))
            if DBGN == NAME and f <= DBGT < e and whole[DBGT]:
                rs = []
                if cl:
                    ix2 = np.flatnonzero(np.diff(np.r_[0, c.astype(np.int8), 0])); L2 = ix2[1::2] - ix2[::2]; k2 = int(np.argmax(L2))
                    rs.append('cut %.1f-%.1f' % ((f + ix2[::2][k2]) / 60, (f + ix2[1::2][k2]) / 60))
                if bad[f:e].any(): rs.append('names %.0f-%.0f' % (np.flatnonzero(bad[f:e])[0] / 60 + f / 60, np.flatnonzero(bad[f:e])[-1] / 60 + f / 60))
                if thru[f:e].sum() > 30: rs.append('route')
                if out_[f:e].sum() > 60: rs.append('outside %d' % out_[f:e].sum())
                if anyon[f:e].sum() < 90: rs.append('short')
                print('  dbg', var[0][:8], int(x), int(y), round(f / 60), round(e / 60), rs, 'W8', W8[DBGT])
            f = e
        # (the carried spot, where its whole stretch will not do: also the part of it from the first picture up to where it first
        #  fails, to be handed over from there to a spot whose stretch overlaps it (a glide or a slide past), never to end on
        #  the picture. poland could not take over rr1930's POLAND, its spot cut at an edge 40 s on, and its first picture
        #  lacked the name, a jump at the seam, Dec 23)
        # (only for a name on the first picture: rr1930 leaves NETHERLANDS drawn off its last picture, and its carried part in
        #  poland ended on the picture, a fade at 7.6 s)
        if st0 and F0 == 0 and anyon[0] and abs(x - s0[0]) < 1e-6 and abs(y - s0[1]) < 1e-6 and runs and runs[0][0] == 0 and not runs[0][2]:
            f, e = runs[0][0], runs[0][1]
            def okpart(b):
                c = cut[f:b]
                if c.any():
                    ix = np.flatnonzero(np.diff(np.r_[0, c.astype(np.int8), 0]))
                    if (ix[1::2] - ix[::2]).max() > 30: return False
                if bad[f:b].any() or thru[f:b].sum() > 30 or out_[f:b].sum() > 60: return False
                return not any(t_ == text and abs(bx_ - x) < 40 and abs(by_ - y) < 40 and b0_ < b and b1_ > f for t_, bx_, by_, b0_, b1_ in BLOCK)
            b = None
            for b_ in range(f + 180, e, 30):
                if not okpart(b_): break
                b = b_
            if b is not None:
                runs.append((f, b, True, float((W8[f:b] * whole[f:b]).sum()))); TRUNC.add((round(x, 3), round(y, 3), f, b))
                if DBGN == NAME: print('  carried part', var[0][:8], int(x), int(y), round(f / 60, 1), round(b / 60, 1))
        return runs, anyon, whole
    # (two rounds: the grid's spots first, then, where the name is still left off, spots much closer together on the very
    #  pictures it is left off on: a narrow free strip, the foot of mitteler_rebbe's last view between its towns and the
    #  caption, falls between the grid's spots, Dec 20)
    SP = []; nc = 0; NOSPOT = False; CEN = {}; ALT = {}
    for rf in range(2):
        for vi, var in enumerate(VAR):
            for (x, y) in cands[nc:]:
                runs, anyon, whole = evaluate(x, y, var)
                if any(r[2] and r[3] > 0 for r in runs): SP.append(((x, y), vi, runs, anyon, whole))
        # (the middle of the part of it on each picture, worked out once a frame, not again for every spot: Dec 20)
        def cen(f):
            if f not in CEN:
                cx, cy, s = cam[f]; v = GS[nev[f]].intersection(box(cx - 960 / s, cy - 460 / s, cx + 960 / s, cy + 420 / s))
                CEN[f] = None if v.is_empty or v.area * s * s < 2000 else (v.centroid.x, v.centroid.y, s, math.sqrt(v.area) * s)
            return CEN[f]
        # (how far from the middle of its land on the picture, in units of that land's size there (its area's square root):
        #  0 in the middle, 0.5 well to one side. The owner, Dec 23: UNITED STATES "on New England when the Rebbe and his
        #  mother are coming to NYC" (0.53 by this measure; the old weight, 0.05 a pixel, hardly counted against it))
        def centre(xy, a, e):
            c = n = 0
            for f in range(a, e, 60):
                m = cen(f)
                if m is None: continue
                c += min(1.0, math.hypot((xy[0] - m[0]) * m[2], (xy[1] - m[1]) * m[2]) / m[3]); n += 1
            return c / n if n else 1.0
        IV = []
        for i, (xy, vi, runs, anyon, whole) in enumerate(SP):
            text, size, ls = VAR[vi]; wgt = (size / 25) ** 1.5 * (1.0 if '\n' not in text else 0.85)
            for f, e, ok, val in runs:
                if not ok or val <= 0: continue
                # ('end': 'none': the piece after cannot carry it on, so it is not on the last picture)
                if spec.get('end') == 'none' and e >= NF - 1 and anyon[NF - 1]: continue
                if f <= F0 + 1 and anyon[F0] and F0 == 0 and CFG.get('prev') is not None:
                    if not st0 or xy != s0 or text != st0[2]: continue
                # (its worth: the seconds it is named, less the farther it stands from the middle: 0.5 off keeps 60% of it)
                # (and the name carried over the join on the first picture counts heavily: without it the name went at the join,
                #  a jump there (POLAND at rr1930 -> poland, its carried stretch worth little against the middle-of-the-land
                #  weighting, Dec 23))
                cb = 400 if (F0 == 0 and f == 0 and st0 and xy == s0 and anyon[0]) else 0
                IV.append((f, e, i, val / 60 * wgt * 100 * (1 - 0.8 * centre(xy, f, e)) + cb))
        bk = {}
        for q in IV: bk.setdefault((q[0] // 300, q[1] // 300), []).append(q)
        IV = sorted(q for v in bk.values() for q in sorted(v, key=lambda q: -q[3])[:5])
        OFF = {}
        GL = 48   # (journey.html's GLIDE: a name's move takes 48 frames, eased, unless the plan gives it its own length)
        # (a longer move takes longer, at about 185 px a second on the picture, up to 3.3 s; none longer than GMAX: 380 px
        #  lost POLAND at the join of rr1930 and poland, carried there and moved 594 px, now over 3.2 s, Dec 23)
        GMAX = 650; glen = lambda d: int(min(200, max(GL, round(d / 3.25))))
        GLC = {}
        def glide(i2, i, lo2, hi2):
            """(when neither a hand-over off the picture nor a slide past at opposite edges will do, the camera going from the
            one's land to the other's with both on the picture: the name glides from the one spot to the other ('moves'), as
            the Tchum HaMoshav goes along with the camera; at the frame the glide is shortest on the picture, where all the
            way it stays clear of the other names and inside its land, and the same text and size at both ends)"""
            k_ = (i2, i, lo2, hi2)
            if k_ in GLC: return GLC[k_]
            i_to = i
            if VAR[SP[i][1]] != VAR[SP[i2][1]]:
                # (the other spot in this one's form, where that fits there too: a glide keeps the name's text, and a zoom into
                #  Mohilev took POLAND–LITHUANIA from two lines in the wide view to where only one-line spots had been checked, Dec 20)
                kk = (SP[i][0], SP[i2][1])
                if kk not in ALT:
                    runs_, anyon_, whole_ = evaluate(SP[i][0][0], SP[i][0][1], VAR[SP[i2][1]])
                    ALT[kk] = None
                    if any(r[2] for r in runs_): SP.append((SP[i][0], SP[i2][1], runs_, anyon_, whole_)); ALT[kk] = len(SP) - 1
                i_to = ALT[kk]
                if i_to is None: GLC[k_] = None; return None
            (x0, y0), (x1, y1) = SP[i2][0], SP[i_to][0]; HW, UP, DN = boxof(*VAR[SP[i_to][1]])
            X0, Y0 = scr(x0, y0); X1, Y1 = scr(x1, y1); res = None; bestd = 1e18
            wo, wn = SP[i2][4], SP[i_to][4]
            # (in the other form, it must be fine there from the glide on: one of its checked stretches running on to this one's end)
            okr = [(f_, e_) for f_, e_, o_, v_ in SP[i_to][2] if o_]
            for tG in range(lo2, min(hi2, NF - GL), 3):
                # (how far it goes on the picture, against the map: at most GMAX, and the farther, the slower (the owner, Dec 23,
                #  3:17 am: "The fuck is this goofy Russian empire jump": RUSSIAN EMPIRE glided 643 px in 48 frames across
                #  Tchernigov and Niezhin in alter_rebbe; 21 such glides of 270-1140 px in Parts 1-2))
                d = math.hypot(X1[tG] - X0[tG], Y1[tG] - Y0[tG])
                if os.environ.get('DBGG2') and tG % 30 == 0: print('   gl-try', NAME, i2, i_to, tG, round(d), 'inc', bool(inc[tG]), 'wo', bool(wo[tG]), 'wn', [bool(wn[min(NF - 1, tG + q)]) for q in (48, 90, 183)])
                if d >= bestd or d > GMAX: continue
                # (the slow length first; where the camera's move makes that one fail (the name's ends over the border as it zooms
                #  out), shorter ones, but never faster than 400 px a second: POLAND's hand-over from its carried spot, Dec 23)
                for gl in sorted({glen(d), max(GL, int(glen(d) * 0.66)), max(GL, int(math.ceil(d * 60 / 400)))}, reverse=True):
                    if tG + gl >= NF or not inc[tG] or not wo[tG] or not wn[min(NF - 1, tG + gl)]: continue
                    if i_to != i and not any(f_ <= tG + gl and e_ >= hi2 for f_, e_ in okr): continue
                    g = np.arange(tG, tG + gl); u = np.clip((g - tG) / gl, 0, 1); u = u * u * (3 - 2 * u)
                    mx, my = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
                    dx, dy = mx - cam[g, 0], my - cam[g, 1]
                    SXg = 960 + sz[g] * (COS[g] * dx - SIN[g] * dy); SYg = 540 + sz[g] * (SIN[g] * dx + COS[g] * dy)
                    # (inside its land: the middle and the two ends of the name)
                    land = GS[nev[tG]]; hw = HW / sz[g]
                    if not (shapely.contains_xy(land, mx, my).all() and shapely.contains_xy(land, mx - hw, my).all() and shapely.contains_xy(land, mx + hw, my).all()): continue
                    # (and, unless it only shifts a little, clear of the other names all the way: a name sliding over towns reads as
                    #  a glitch (Dec 23); a short shift may brush one, as the page lets a gliding name do)
                    if d > 100:
                        R_ = OBn[(OBn[:, 0] >= tG) & (OBn[:, 0] < tG + gl)]
                        if len(R_):
                            kq = (R_[:, 0] - tG).astype(int)
                            if ((SXg[kq] - HW - 4 < R_[:, 3]) & (SXg[kq] + HW + 4 > R_[:, 1]) & (SYg[kq] - UP - 4 < R_[:, 4]) & (SYg[kq] + DN + 4 > R_[:, 2])).any(): continue
                    bestd = d; res = ('g', tG, i_to, gl, d); break
            if os.environ.get('DBGG'): print('  glide?', NAME, i2, i, lo2, hi2, res)
            GLC[k_] = res
            return res
        def off(i):
            if i not in OFF:
                c = np.r_[0, np.cumsum(SP[i][3].astype(np.int32))]; t = np.arange(NF); OFF[i] = (c[np.minimum(t + 61, NF)] - c[t]) == 0
            return OFF[i]
        n = len(IV); best = [None] * n
        istr = lambda q: (round(SP[IV[q][2]][0][0], 3), round(SP[IV[q][2]][0][1], 3), IV[q][0], IV[q][1]) in TRUNC
        for j in range(n):
            f, e, i, v = IV[j]; cand = (v, None, None, f)
            for k in range(j):
                f2, e2, i2, v2 = IV[k]
                if best[k] is None or (e2 > f and (i2 == i or f2 >= f or e2 >= e)): continue
                if istr(k) and f >= e2: continue   # (the carried part goes only by a hand-over within it)
                if i2 == i: t = None; tot = best[k][0] + v; ts = best[k][3]
                else:
                    # (the one goes at a frame from which it is off the picture for the second it fades over, the other comes at
                    #  a frame before it is on the picture by that second: each fades only off the picture, and the two are never
                    #  on it together; they may both be about at once, the one leaving at an edge as the other comes in at another)
                    if f < e2:
                        # (their stretches overlap: the camera moving from the one's land to the other's, the one going off at an
                        #  edge as the other comes in. Hand over at a frame both are off the picture for the next second: the one
                        #  goes there, the other comes there; or, if there's no such frame, the other comes in (faded in off the
                        #  picture) and slides in at one edge as the one slides out at another, the two on the picture together
                        #  half a second at most, each fading only off it (mitteler_rebbe's last view, Lubavitch to Haditch, Dec 20))
                        lo2, hi2 = max(f, f2 + 60, best[k][3] + 120), min(e2, e - 60)   # (and a second at least after the one itself came: in order, Dec 20)
                        if hi2 <= lo2: continue
                        g = np.flatnonzero(inc[lo2:hi2] & off(i2)[lo2:hi2] & off(i)[lo2:hi2])
                        if len(g): t0 = lo2 + int(g[0]); t = (t0, t0)
                        else:
                            t = None; both = SP[i][3] & SP[i2][3]
                            for tC in (lo2 + np.flatnonzero(inc[lo2:hi2] & off(i)[lo2:hi2]))[::-1]:
                                gB = np.flatnonzero(inc[tC:e2] & off(i2)[tC:e2])
                                if len(gB) and both[tC:tC + int(gB[0])].sum() <= 30: t = (int(tC) + int(gB[0]), int(tC)); break
                            if t is None: t = glide(i2, i, lo2, hi2)
                            if t is None: continue
                        # (each counted only for its own part: the one up to where it goes, the other from where it is named)
                        tn = t[1] + t[3] if t[0] == 'g' else t[1]; to_ = t[1] if t[0] == 'g' else t[0]
                        # (a glide costs more the farther it goes: a name that stays put is better than one that moves)
                        ts = tn; tot = best[k][0] - v2 * max(0, e2 - to_) / max(1, e2 - f2) + v * max(0, e - tn) / max(1, e - f) - 20 - (0.1 * t[4] if t[0] == 'g' else 0)
                        if tot > cand[0]: cand = (tot, k, t, ts)
                        continue
                    g1 = np.flatnonzero(inc[e2:min(NF, e2 + 900)] & off(i2)[e2:min(NF, e2 + 900)])
                    if not len(g1): continue
                    tB = e2 + int(g1[0]); lo = max(F0, f - 900)
                    g2 = np.flatnonzero(inc[lo:f - 60] & off(i)[lo:f - 60]) if f - 60 > lo else []
                    if not len(g2): continue
                    tC = lo + int(g2[-1]); t = (tB, tC); tot = best[k][0] + v - 20; ts = tC
                if tot > cand[0]: cand = (tot, k, t, ts)
            best[j] = cand
            if os.environ.get('DBGG') and cand[2] is not None and cand[2][0] == 'g': print('  dp glide', NAME, j, IV[j][:3], round(cand[0], 1), cand[1], cand[2])
        if not IV and rf == 1: print(NAME, ': no spot works anywhere'); NOSPOT = True; break
        if not IV: gapf = [f for f in range(F0, F1, 60) if W8[f]]
        else:
            pool = [q for q in range(n) if not istr(q)] or list(range(n))   # (nor does the name end with the carried part)
            j = max(pool, key=lambda q: best[q][0]); chain = []
            while j is not None: chain.append((IV[j], best[j][2])); j = best[j][1]
            chain.reverse(); ents = []
            if os.environ.get('DBGG'): print('  chain', NAME, [(c[0][0], c[0][1], c[0][2], round(c[0][3], 1), c[1]) for c in chain], 'best', round(max(b_[0] for b_ in best), 1))   # each: [[spot, from], ...] (a glide to the next spot at its 'from'), its end
            for (f, e, i, v), t in chain:
                if ents and (ents[-1]['segs'][-1][0] == i or ents[-1].get('as') == i): ents[-1]['e'] = e; continue
                if t is not None and t[0] == 'g':
                    j_ = t[2] if len(t) > 2 else i; ents[-1]['segs'].append([j_, t[1], t[3]]); ents[-1]['e'] = e; ents[-1]['as'] = i if j_ != i else None; continue
                if ents: ents[-1]['t'] = t[0]
                ents.append({'segs': [[i, t[1] if t is not None else F0]], 'e': e, 't': None})
            # what it covers (where each spot is whole on the picture and its stretch is shown) and the boxes it takes
            COV = np.zeros(NF, bool); obr = []
            for en in ents:
                z = en['t'] if en['t'] is not None else F1; en['show'] = SH = np.zeros(NF, bool)
                for k_, sg in enumerate(en['segs']):
                    i, a = sg[0], sg[1]
                    xy, vi, runs, anyon, whole = SP[i]; zz = en['segs'][k_ + 1][1] if k_ + 1 < len(en['segs']) else z
                    a0 = a + (sg[2] if len(sg) > 2 else GL) if k_ else a
                    if k_: SH[a:a0] = True; COV[a:a0] |= W8[a:a0] > 0   # (the glide: named all the way)
                    for f, ee, ok, val in runs:
                        if ok and f < zz and ee > a0: COV[max(f, a0):min(ee, zz)] |= whole[max(f, a0):min(ee, zz)]; SH[max(f, a0):min(ee, zz)] = True
                    HW, UP, DN = boxof(*VAR[vi]); X, Y = scr(xy[0], xy[1])
                    for f in range(a, zz, STEPF):
                        if COV[f]: obr.append((f, X[f] - HW, Y[f] - UP, X[f] + HW, Y[f] + DN))
            gaps = []; f = F0
            while f < F1:
                if W8[f] and not COV[f]:
                    e = f
                    while e < F1 and W8[e] and not COV[e]: e += 1
                    if e - f >= 60: gaps.append(f'{f / 60:.1f}-{e / 60:.1f}s')
                    f = e
                else: f += 1
            gapf = [f for f in range(F0, F1, 60) if W8[f] and not COV[f]]
        if rf == 1 or not gapf: break
        # the closer spots: on a fine grid of the pictures it is left off on (one a second, forty at most), where its land is
        nc = len(cands); seen = set(); fine = []
        for f in gapf[:: max(1, len(gapf) // 40)]:
            g = GS[nev[f]]
            if g.is_empty: continue
            SX, SY = np.meshgrid(np.arange(90, 1840, 50), np.arange(120, 990, 30))
            u, v = (SX.ravel() - 960) / sz[f], (SY.ravel() - 540) / sz[f]
            mx, my = cam[f, 0] + COS[f] * u + SIN[f] * v, cam[f, 1] - SIN[f] * u + COS[f] * v
            inn = shapely.contains_xy(g, mx, my); q = 12 / sz[f]
            for x_, y_ in zip(mx[inn], my[inn]):
                kk = (round(x_ / q), round(y_ / q), round(sz[f], 1))
                if kk not in seen: seen.add(kk); fine.append((float(x_), float(y_)))
        cands = cands + fine[:: max(1, len(fine) // 3000)]
        print(f'  ({NAME}: {len(cands) - nc} closer spots tried where it is left off)')
    if NOSPOT: continue
    tot = W8[F0:F1].sum() / 60; cov = (W8[F0:F1] * COV[F0:F1]).sum() / 60
    print(f'{NAME}: named {cov:.0f} of the {tot:.0f} s it is a good part of the picture; left off at {", ".join(gaps) or "none"}')
    ent_out = []
    for en in ents:
        i, a = en['segs'][0]; t_ = en['t']; xy, vi = SP[i][0], SP[i][1]; text, size, ls = VAR[vi]; lo, la = ll(*xy)
        sty = {} if (size, ls) in ((25, 10), (25, 3)) else {'size': size, 'ls': ls}
        # (the stretches chosen for it, each ending at a frame the date moves on, so the build finds that very frame)
        SH = en['show']; ed = np.flatnonzero(np.diff(np.r_[0, SH.astype(np.int8), 0])); spans = list(zip(ed[::2], ed[1::2]))
        wins = []
        for f, b_ in spans:
            while b_ < NF - 1 and not inc[b_]: b_ += 1
            wins.append([iso(f), iso(b_) if b_ < NF - 1 else iso(NF - 1)[:4] + '-12-31T23:59'])
        # (and as frames: a date inside a hold names the hold's first frame, so the build takes these, exact, when its
        #  frames are the same)
        sty['show'] = wins
        sty['showf'] = [[int(f), int(b_)] for f, b_ in spans]; sty['nf'] = int(NF)
        # (each glide: when, where to, and its length in frames when not the page's 48)
        mv = [[iso(sg[1]), *[round(v_, 3) for v_ in ll(*SP[sg[0]][0])]] + ([int(sg[2])] if len(sg) > 2 and sg[2] != GL else []) for sg in en['segs'][1:]]
        q = [text, round(lo, 3), round(la, 3), iso(a) if a > 0 else iso(0)[:10] + 'T00:00', mv, iso(t_) if t_ is not None else None, sty, spec.get('hide', [])]
        print('   ', json.dumps(q, ensure_ascii=False), f'# {a / 60:.1f}-{(t_ if t_ is not None else F1) / 60:.1f}s')
        ent_out.append(q)
    PLAN.append({'name': NAME, 'ents': ent_out, '_ob': np.array(obr, float).reshape(-1, 5)})
out = f'{J_DIR}/journeys/names/{CLIP}.json'
json.dump([q for p in PLAN for q in p['ents']], open(out, 'w'), ensure_ascii=False, indent=1)
print('wrote', out)
