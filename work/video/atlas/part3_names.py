# The countries' names of Part 3, planned as one, as in Parts 1 and 2 (names_plan.py; the owner, notes 168-202, 265): python3 part3_names.py -> names_plan/part3.json, read by part3.py lands().
# Before this a name stepped back whenever a caption, a town or the picture's edge came near it and came again after, and in a zoom many flashed for a fraction of a second. Now each is up or not for good: weighed over the whole part at once,
# at least four seconds when it is there and four and a half away, never coming or going in a still picture if it can be helped, and out of the way of the captions, the date, the small maps and the towns.
import os, sys, json, math, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
STEP, PER = 6, 10.; STILL, MOVE, ZOOM, EDGE = 60., 14., 3., .4; SMALL, FITS = 11.2, 1.
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'names_plan', 'part3.json')
BIG = ('USA', 'SUN', 'CAN', 'CHN', 'BRA', 'AUS', 'RUS', 'IND')
def look(P, o, room, w1, h1, sc, near=False):
    """a name's size on the picture at each look, and whether its land has room for it"""
    if near: z = np.full(len(sc), (25 if o in ('USA', 'SUN') else 21) * 1.5); return z, np.ones(len(sc), bool)
    k = room * sc * .88; e = np.clip((sc - .15) / .7, 0, 1); e = e * e * (3 - 2 * e); return np.minimum((25 if o in BIG else 21) * (1 + .5 * e), k), k > SMALL
def items(P):
    I = []; B = {}
    for o, L in P.lab.items():
        for t, x, y, room, w1, h1, st in L: B.setdefault((o, t, round(x, 3), round(y, 3)), []).append((room, w1, h1, st))
    for (o, t, x, y), V in B.items(): I.append(dict(o=o, t=t, x=x, y=y, V=V, near=None))
    for o, L in P.near.items():
        for t, x, y, lo, hi, w1, h1, st in L: I.append(dict(o=o, t=t, x=x, y=y, V=[(0, w1, h1, st)], near=(lo, hi)))
    return I
def main():
    import part3 as p3, names_plan as NP; P = p3.Part3(); W, H = p3.W, p3.H; fr = np.arange(0, P.n, STEP); M = len(fr); cam = np.array([P.cam[f] for f in fr], float); cx, cy, sc = cam.T; mix = [P.mix(int(f)) for f in fr]; ix = {d: i for i, d in enumerate(P.st)}
    wt = np.zeros((M, len(P.st)), np.float32)
    for m, q in enumerate(mix):
        for v, d in q: wt[m, ix[d]] += v
    zm = np.r_[0, np.abs(np.diff(np.log(sc)))] * PER; pn = np.r_[0, np.hypot(np.diff(cx), np.diff(cy)) * sc[1:]] * PER; w = int(PER * 1.2); av = lambda v: np.stack([np.convolve(np.pad(v, (0, w)), np.ones(w) / w, 'full')[w - 1:w - 1 + M], np.convolve(v, np.ones(w) / w, 'full')[:M]])
    u = np.clip((av(zm) - .05) / .2, 0, 1); v = np.clip((av(pn) - 30) / 150, 0, 1); cost = STILL + (MOVE - STILL) * v; cost = cost + (ZOOM - cost) * u; vel = np.hypot(pn, zm * 500)
    ob = [[(b, a) for b, a in P.boxes(int(f)) if a > .02] + [(b, a) for b, a in P._t if a > .02] for f in fr]; nb = max(map(len, ob)); O = np.full((M, nb, 4), 1e7); [O[m].__setitem__(k, b) for m, q in enumerate(ob) for k, (b, _) in enumerate(q)]
    I = items(P); T = []
    for q in I:
        X, Y = (q['x'] - cx) * sc + W / 2, (q['y'] - cy) * sc + H / 2; z = np.zeros(M); fit = np.zeros(M, bool); w1 = q['V'][0][1]
        a = np.zeros(M)
        for room, w1_, h1, st in q['V']:
            g = wt[:, sorted(st)].sum(1) if st else np.zeros(M); zz, ff = look(P, q['o'], room, w1_, h1, sc, bool(q['near'])); on_ = g > a; z = np.where(on_, zz, z); fit = np.where(on_, ff, fit); a = np.maximum(a, g)
        if q['near']: fit &= (sc > q['near'][0]) & (sc < q['near'][1])
        if q['o'] == 'FRA:MAR': fit &= sc > .42
        hw, hh = w1 * z / 2, z * .7 * (1 + q['t'].count('\n')); b = np.stack([X - hw, Y - hh, X + hw, Y + hh], 1); q.update(b=b, fit=fit, ok=(a > .5) & fit, see=(b[:, 0] < W) & (b[:, 2] > 0) & (b[:, 1] < H) & (b[:, 3] > 0) & (z > 0), a=a, z=z, X=X, Y=Y)
        if (q['ok'] & q['see']).sum() > 5: T.append(q)
    def over(b, c, mx, my): return (b[:, 0] < c[..., 2] + mx) & (b[:, 2] > c[..., 0] - mx) & (b[:, 1] < c[..., 3] + my) & (b[:, 3] > c[..., 1] - my)
    T.sort(key=lambda q: -((q['ok'] & q['see']).sum() * (1.5 if q['o'] in BIG else 1) * (.2 if q['near'] else 1))); done = []; out = []; n_ = [0, 0]
    for q in T:
        b, ok, see = q['b'], q['ok'], q['see']; whole = (b[:, 0] > 24) & (b[:, 2] < W - 24) & (b[:, 1] > 16) & (b[:, 3] < H - 16); r = np.where(see, np.where(whole, 3., -14. * (1 - np.clip(vel / 90, 0, 1))), 0.)
        for k in range(nb): h = over(b, O[:, k], 12, 6) & see; r[h] = np.minimum(r[h], -40.)
        for d in done:
            h = over(b, d['b'], 14, 8) & see & d['up']; r[h] = np.minimum(r[h], -60.)
            if d['o'] == q['o']: h = d['up'] & d['see'] & see; r[h] = np.minimum(r[h], -60.)      # (one country, one name at a time)
        cr = np.array([P.crowd(int(fr[m]), b[m], cx[m], cy[m], sc[m]) if see[m] and ok[m] and m % 5 == 0 else np.nan for m in range(M)]); g = np.nonzero(~np.isnan(cr))[0]
        if len(g): cr = np.interp(np.arange(M), g, cr[g]); r = np.where(see & (cr > .4), np.minimum(r, -6.), r)
        r = np.where(ok, r, np.where(see, -14., 0.)); f = np.clip((np.minimum.reduce([b[:, 0], W - b[:, 2], b[:, 1], H - b[:, 3]]) + 10) / 60, 0, 1); f = np.where(see, f, 0); ev = np.ones((2, M)); L = q['a'] > .5
        for k, e in ((0, np.nonzero(np.diff(L.astype(int)) == 1)[0] + 1), (1, np.nonzero(np.diff(L.astype(int)) == -1)[0] + 1)):
            for m in e: ev[k, max(0, m - 3):m + 14] = .04
        for v in os.environ.get('WHY', '').split():                    # WHY='USA:16000 FRA:2000': what stands in a name's way there
            o_, _, f_ = v.rpartition(':')
            if o_ == q['o']: m = min(int(f_) // STEP, M - 1); print('WHY', o_, q['t'].replace('\n', ' '), f_, 'near' if q['near'] else '', 'ok', bool(ok[m]), 'fit', bool(q['fit'][m]), 'land', round(float(q['a'][m]), 2), 'seen', bool(see[m]), 'whole', bool(whole[m]), 'size', round(float(q['z'][m]), 1), 'box', [round(float(x)) for x in b[m]], 'dots', round(float(cr[m]), 2) if len(g) else '', 'worth', round(float(r[m]), 1), 'under', [k for k in range(nb) if over(b, O[:, k], 12, 6)[m]], [d['t'] for d in done if over(b, d['b'], 14, 8)[m] and d['up'][m]])
        ci, co = .4 + (cost[0] - .4) * f * ev[0], .4 + (cost[1] - .4) * f * ev[1]; t, up = NP.walk(r / PER, ci, co, see); q['up'] = up
        if t <= 0 or not (up & see).any(): q['up'] = np.zeros(M, bool); continue
        done.append(q); d = np.diff(np.r_[0, up.astype(int), 0]); on = [[int(fr[s]) if s else -99, int(fr[e]) if e < M else P.n + 99] for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]) if (up & see)[s:e].any()]; out.append(dict(o=q['o'], t=q['t'], x=q['x'], y=q['y'], near=bool(q['near']), on=on))
        for s, e in on:
            for k, m in ((0, s), (1, e)):
                m //= STEP
                if 0 < m < M and see[min(m, M - 1)] and f[min(m, M - 1)] > .7 and cost[k, m] > 40 and ev[k, m] == 1: print('STILL', 'comes' if k == 0 else 'goes', q['t'].replace('\n', ' '), m * STEP, [round(float(v)) for v in b[m]])
    json.dump(dict(n=P.n, names=out), open(FILE, 'w'), ensure_ascii=False, indent=0); print(len(T), 'names,', len(out), 'up')
if __name__ == '__main__': main()
