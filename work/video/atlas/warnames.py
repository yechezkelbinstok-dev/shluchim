# The names of the armies in the Civil War (the owner, notes 271, 272): each in the middle of the land its army holds, clear of the towns' names, from when there is room for it; as the land moves it drifts with it, slowly, and it never jumps.
#   python3 warnames.py  -> war_names.json {"text|from": [[day, lon, lat], ...]}, read by film.py (moving()) and names_plan.py; run it after warflow.py, then plan the names again
import os, sys, json, pickle, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import countries as co
HERE = os.path.dirname(os.path.abspath(__file__)); FILE = f'{HERE}/war_names.json'; STEP, CELL, REACH, PULL = 12, 12, 3, .035
def moving(F):
    """country number -> its place (km) at every frame of the clip"""
    import prep_common as pc
    from scipy.ndimage import gaussian_filter1d as g1
    if not os.path.exists(FILE) or F.area != 'east': return {}
    J = json.load(open(FILE)); o = {}; d = np.asarray(F.date, float) / 86400000.
    for i, q in enumerate(co.NAMES):
        K = J.get(f'{q[2]}|{q[0]}')
        if not K or d[-1] < K[0][0] or d[0] > K[-1][0]: continue
        k = np.array(K); f = np.searchsorted(d, k[:, 0]).clip(0, len(d) - 1); f, j = np.unique(f, return_index=True); x, y = pc.ll2(k[j, 1], k[j, 2], F.area); n = np.arange(len(d)); o[i] = np.stack([g1(np.interp(n, f, np.asarray(v, float)), 26., mode='nearest') for v in (x, y)], 1)
    return o
def solve(F, who, text, sz, ls, d0, d1, T, land):
    d = np.asarray(F.date, float) / 86400000.; R = pickle.load(open(f'{film.at.D}/fronts/flow_{F.clip}.pkl', 'rb'))['rings']; fr = [f for f in range(0, len(d), STEP) if d0 <= d[f] < d1 and f in R]; L = text.split('\n'); w = max(F.w(v, 'm', sz, ls) for v in L) / 2; h = sz * 1.35 * len(L) / 2
    gx, gy = np.meshgrid(np.arange(0, 1920, CELL), np.arange(0, 1080, CELL)); C = np.full((len(fr),) + gx.shape, 40., np.float32); good = np.zeros(len(fr), bool); see = land(F, fr[0], who)
    for k, f in enumerate(fr):
        m = np.zeros((540, 960), np.uint8); sc = F.sc[f]; s2 = lambda p: (p - F.ck[f]) * sc / 2 + (480, 270)
        P = [np.round(s2(np.asarray(r)) * 16).astype(np.int32) for r in dict(R[f]).get(who, [])]
        if P: cv2.fillPoly(m, P, 1, cv2.LINE_8, 4)
        m &= see if abs(sc - F.sc[fr[0]]) < 1e-3 and np.hypot(*(F.ck[f] - F.ck[fr[0]])) * sc < 1 else land(F, f, who)
        if m.sum() < 200: continue
        D = cv2.distanceTransform(np.pad(m, 1), cv2.DIST_L2, 5)[1:-1, 1:-1] * 2; e = cv2.erode(np.pad(m, 1), np.ones((int(h + 9) // 1 | 1, int(w + 13) // 1 | 1), np.uint8))[1:-1, 1:-1]; b, b2 = np.zeros_like(m), np.zeros_like(m)
        for x0, y0, x1, y1 in T(f): [cv2.rectangle(b_, (int((x0 - w - p) / 2), int((y0 - h - q_) / 2)), (int((x1 + w + p) / 2), int((y1 + h + q_) / 2)), 1, -1) for b_, p, q_ in ((b, 20, 12), (b2, 32, 24))]
        _, lab, st, ce = cv2.connectedComponentsWithStats(m); big = 1 + int(st[1:, 4].argmax()); c = ce[big] * 2; I = (gy // 2).clip(0, 539), (gx // 2).clip(0, 959); ok = (e[I] > 0) & (b[I] == 0); off = np.hypot((gx - c[0]) / 1.3, gy - c[1]) / 420; C[k] = np.where(ok, 4.2 * (b2[I] > 0) + 1.6 * off - np.minimum(D[I], 110) / 160, np.where(e[I] > 0, 6., 40.) + off); good[k] = ok.any()
    if os.environ.get('DBG') and (K := [q for q in range(len(fr)) if fr[q] >= int(os.environ['DBG'])]): k = K[0]; cv2.imwrite(f"{os.environ['OUTP']}{who}_{fr[0]}.png", np.uint8(np.clip(C[k], 0, 8) * 30).repeat(6, 0).repeat(6, 1))
    # the way of the name through all this: the least of (how far from the middle) + (how far it goes)
    n = len(fr); S = C[0].copy(); B = np.zeros((n,) + gx.shape, np.int8); sh = [(a, b) for a in range(-REACH, REACH + 1) for b in range(-REACH, REACH + 1)]
    for k in range(1, n):
        best = np.full(gx.shape, np.inf, np.float32); arg = np.zeros(gx.shape, np.int8)
        for j, (a, b) in enumerate(sh):
            z = np.full(gx.shape, np.inf, np.float32); z[max(0, a):gx.shape[0] + min(0, a), max(0, b):gx.shape[1] + min(0, b)] = S[max(0, -a):gx.shape[0] + min(0, -a), max(0, -b):gx.shape[1] + min(0, -b)]; z += PULL * CELL * np.hypot(a, b); u = z < best; best[u] = z[u]; arg[u] = j
        S = best + C[k]; B[k] = arg
    p = np.unravel_index(S.argmin(), S.shape); W = [p]
    for k in range(n - 1, 0, -1): a, b = sh[B[k][p]]; p = (p[0] - a, p[1] - b); W.append(p)
    W = np.array(W[::-1]); cost = C[np.arange(n), W[:, 0], W[:, 1]]; on = np.nonzero(cost < 5)[0]
    if not len(on): print(text.replace('\n', ' '), F.clip, 'no room at all: it keeps the place it has in countries.py'); return None
    print(text.replace('\n', ' '), F.clip, 'room from', fr[on[0]], str(np.datetime64(int(d[fr[on[0]]] * 864e5), 'ms'))[:10], 'to', fr[on[-1]], str(np.datetime64(int(d[fr[on[-1]]] * 864e5), 'ms'))[:10], '| looks without room between', int((cost[on[0]:on[-1]] >= 5).sum()), '| goes', round(float(np.hypot(*np.diff(W, axis=0).T).sum() * CELL)), 'px')
    import prep_common as pc
    inv = pc.tr(F.area)[1]; o = []
    for k in range(on[0], on[-1] + 1): f = fr[k]; x, y = (np.array([W[k][1] * CELL, W[k][0] * CELL]) - (960, 540)) / F.sc[f] + F.ck[f]; lo, la = inv.transform(x * 1000, -y * 1000); o.append((round(float(d[f]), 2), round(lo, 3), round(la, 3)))
    return [o[i] for i in range(len(o)) if i in (0, len(o) - 1) or o[i][1:] != o[i - 1][1:] or o[i][1:] != o[i + 1][1:]]
if __name__ == '__main__':
    import film, flow; film.at.Atlas = lambda a: None; film.FRONTS = {}; film.co.PUSH = []; film.Film.plan = lambda s: None
    day = lambda s: np.datetime64(s, 'ms').astype(np.int64) / 86400000.; J = {}; Q = json.load(open(f'{HERE}/names_plan/part1.json')); FS = {}
    import civil, skia; WAR = {}
    def own(F, f, who):
        w = WAR.setdefault(F.clip, civil.Front(np.asarray(F.date, float), F.clip)); s = skia.Surface(960, 540); c = s.getCanvas(); c.clear(0); c.scale(.5, .5); c.translate(960, 540); c.scale(F.sc[f], F.sc[f]); c.translate(-F.ck[f][0], -F.ck[f][1]); c.drawPath(w.land(who), skia.Paint(Color=0xFFFFFFFF)); return (s.toarray()[..., 3] > 127).astype(np.uint8)
    def land(F, f, who='White'):
        gx, gy = np.meshgrid(np.arange(0, 1920, 2), np.arange(0, 1080, 2)); P = (np.stack([gx.ravel(), gy.ravel()], 1) - (960, 540)) / F.sc[f] + F.ck[f]; return flow.land(F.area, (P.min(0), P.max(0)))(P).reshape(gx.shape).astype(np.uint8) & own(F, f, who)
    for q in co.NAMES:
        who = {'WHITE': 'White', 'UKRAI': 'Ukraine'}.get(q[2][:5])
        if not who: continue
        for clip in ('rashab', 'frierdiker_rebbe'):
            F = FS.setdefault(clip, None) or film.Film(clip); FS[clip] = F; d = np.asarray(F.date, float) / 86400000.
            if d[-1] < day(q[0]) or d[0] > day(q[1]): continue
            o = Q['clips'][clip]; at_ = {t[0]: t[1:3] for t in F.T}; big = {n: v for n, v in Q['towns'].items() if n in at_}
            def T(f, F=F):                                                  # what stands there already just then: the towns' names, their dots, the caption
                o_ = []; g = f + o['from']
                for n, v in big.items():
                    if not any(a - 60 <= g < b + 60 for a, b, *_ in v['on']): continue
                    x, y = (np.array(at_[n], float) - F.ck[f]) * F.sc[f] + (960, 540); k = [z[1] for z in v['size'] if z[0] <= g][-1]; b = F.boxes(n, k, x, y)[v['side']]; o_.append((min(b[0], x - 5), min(b[1], y - 5), max(b[2], x + 5), max(b[3], y + 5)))
                for c in F.C['captions']:
                    if c['f0'] - 30 <= f < c['f1'] + 30: w, L = F.caps(c); o_.append((960 - w / 2, 960 - (len(L) - 1) * 56, 960 + w / 2, 1080))
                return o_
            r = solve(F, who, q[2], q[5], q[6], day(q[0]), day(q[1]), T, land)
            if r: J[f'{q[2]}|{q[0]}'] = r
    json.dump(J, open(FILE, 'w'))
