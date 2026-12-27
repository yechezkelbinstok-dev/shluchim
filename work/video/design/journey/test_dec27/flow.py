# His ways as flowing curves (the owner, notes 165, 228, 236, 238: "not smooth", "turny bumpy"): the same roads and railways through the same towns, but every little kink taken out, as much as the eye can see at the distance the camera
# has when he rides there. Each ride is one curve from the town he starts in to the town he comes to; it still goes through every town of the map it went through; two rides on the same road lie on the same curve; it does not run into the sea.
import os, json, pickle, numpy as np, cv2
from scipy.spatial import cKDTree
# Which ride is smoothed (the owner, notes 269 and 297: "you smoothed out too many of them"): a ride keeps its real road ('real'); only a long one with very many bumps (the trains through Europe, the ride to Tzfas: 30 to 48 sharp turns; Liozna to Lubavitch has one or two) is
# somewhat smoothed ('mid': the real way with its real bends, never more than OFF px from it, only the little wiggles out)
OFF = 3.; SM = {'mid': 16., 'real': 1.6, 'wagon': 4.}                     # how much of the way is smoothed together, in pixels of the picture (one standard deviation). wagon: a real road too; the atlas of the 1820s has it as straight pieces, whose corners are rounded a little
BUMPY = 20                                                               # sharp turns in one ride
def style(P, sc, mode): return 'wagon' if mode in ('wagon', 'road') else 'mid' if turns(P, sc)[0] >= BUMPY else 'real'
ROADS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'short_roads.json')))['roads']
hyp = lambda v: np.hypot(v[..., 0], v[..., 1])
def along(P): return np.r_[0, np.cumsum(hyp(np.diff(P, axis=0)))]
def even(P, step):
    q = along(P); k = np.r_[True, np.diff(q) > 1e-9]; P, q = P[k], q[k]; n = max(24, int(np.ceil(q[-1] / step)) + 1); u = np.linspace(0, q[-1], n); return np.stack([np.interp(u, q, P[:, i]) for i in (0, 1)], 1), u
def blur(X, sg):
    """a gaussian along the way, its width in samples may change on the way; both ends stay where they are (the way goes on past them turned about its end)"""
    n = len(X); m = min(n - 1, int(4 * sg.max()) + 1); E = np.vstack([2 * X[0] - X[m:0:-1], X, 2 * X[-1] - X[-2:-m - 2:-1]]); o = np.empty_like(X)
    for i in range(n):
        s = max(sg[i], .3); r = min(m, int(3.6 * s) + 1); k = np.arange(-r, r + 1); w = np.exp(-.5 * (k / s) ** 2); o[i] = (w[:, None] * E[i + m - r:i + m + r + 1]).sum(0) / w.sum()
    return o
def curve(P, sg_km, towns=(), sea=None, tight=1., w='mid'):
    """one ride. sg_km: the smoothing in km at the start, in the middle and at the end of it; towns: points of the map near the way that it must go through"""
    X, u = even(np.asarray(P, float), max(.05, min(sg_km) / 14)); h = u[1]; L = u[-1]; sg = np.interp(u / L, np.linspace(0, 1, len(sg_km)), sg_km) / h * tight; sg = np.minimum(sg, L / h / 7.)
    T = cKDTree(X); SMOOTH = SM[w]
    if w == 'mid':                                                  # (less smoothing wherever the line would leave the road by more than OFF px, till it does not: the wiggles go, the bends stay)
        g0 = sg.copy()
        for _ in range(24):
            r = T.query(blur(blur(X, sg), sg * .5))[0]; bad = (r > OFF / SMOOTH * g0) & (sg > .3 * g0)
            if not bad.any(): break
            w = int(1.2 * np.median(sg[bad])) + 1; m = np.convolve(bad, np.ones(2 * w + 1), 'same') > 0; m = np.convolve(np.pad(m.astype(float), w, 'edge'), np.ones(2 * w + 1) / (2 * w + 1), 'valid'); sg = sg * (1 - .2 * m)
    Y = blur(blur(X, sg), sg * .5); fix = []
    for t in towns:                                                    # (a town the old way touched: the new one is drawn over to it, gently, over some three widths of the smoothing)
        r, i = T.query(t)
        if r < min(6., (6.8 / SMOOTH * (g0[i] if w == 'mid' else sg[i])) * h) and 3 * h < u[i] < L - 3 * h: fix.append((i, np.asarray(t, float)))
    for _ in range(6):
        for i, t in fix: w = np.exp(-.5 * ((np.arange(len(Y)) - i) / (1.15 * sg[i])) ** 2) * np.minimum(1, np.minimum(np.arange(len(Y)), np.arange(len(Y))[::-1]) / max(1., min(i, len(Y) - 1 - i, 2 * sg[i]))); Y = Y + np.outer(w, t - Y[i])
    if sea is not None:                                                 # (never out over the water where the road was on land: there less smoothing, till it is on land again)
        for k in range(12):
            bad = sea(Y) & ~sea(X); bad[:2] = bad[-2:] = False
            if not bad.any(): break
            m = np.convolve(bad, np.ones(2 * int(2 * sg.max()) + 1), 'same') > 0; w = np.convolve(m.astype(float), np.ones(2 * int(sg.max()) + 1) / (2 * int(sg.max()) + 1), 'same'); sg = sg * (1 - .35 * w); Z = blur(blur(X, sg), sg * .5)
            for _ in range(4):
                for i, t in fix: v = np.exp(-.5 * ((np.arange(len(Z)) - i) / (1.15 * sg[i])) ** 2) * np.minimum(1, np.minimum(np.arange(len(Z)), np.arange(len(Z))[::-1]) / max(1., min(i, len(Z) - 1 - i, 2 * sg[i]))); Z = Z + np.outer(v, t - Z[i])
            Y = Z
    return Y
def turns(P, sc, over=28., px=26.):
    """how many sharp turns the eye sees: more than `over` degrees within `px` pixels, in this many seconds of riding"""
    Q, u = even(np.asarray(P, float) * sc, 2.); n = int(px / 2); d = Q[n:] - Q[:-n]; a = np.unwrap(np.arctan2(d[:, 1], d[:, 0])); t = np.abs(a[n:] - a[:-n]) > np.radians(over); return int((np.diff(np.r_[0, t.astype(int)]) == 1).sum()), u[-1] / 240

_L = {}
def land(area, box, more=0.):
    """is a point on land? (the coast at its finest, on a small picture of the box round the ride)"""
    import atlas as at
    if area not in _L: q = pickle.load(open(f'{at.D}/{area}/land.pkl', 'rb')); v = q[max(q)] if area == 'east' else q[sorted(q)[-2] if len(q) > 1 else max(q)]; _L[area] = [(np.asarray(r[0]).min(0), np.asarray(r[0]).max(0), r) for r in v]
    (x0, y0), (x1, y1) = box; k = 2400 / max(x1 - x0, y1 - y0); k = min(k, 4.); im = np.zeros((int((y1 - y0) * k) + 2, int((x1 - x0) * k) + 2), np.uint8)
    for a, b, r in _L[area]:
        if a[0] < x1 and b[0] > x0 and a[1] < y1 and b[1] > y0 and max(b - a) * k > 1: cv2.fillPoly(im, [np.round((np.asarray(q, float) - (x0, y0)) * k * 16).astype(np.int32) for q in r], 1, lineType=8, shift=4)
    im = cv2.dilate(im, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(more * k + 1) + 1,) * 2))
    return lambda P: im[np.clip(((P[:, 1] - y0) * k).astype(int), 0, im.shape[0] - 1), np.clip(((P[:, 0] - x0) * k).astype(int), 0, im.shape[1] - 1)] > 0
KIND = {'sea': 'sea', 'air': 'air'}
def groups(s):
    """the rides: legs one after another with no stop between them (he only passes the place) are one ride"""
    G = s.C['legs']; o = []
    for k, g in enumerate(G):
        if g['mode'] == 'stay' or g['d1'] - g['d0'] < 1e-6: continue
        stop = (np.abs(s.dist - g['d0']) < .3).sum() > 14
        if not stop and k: m = np.searchsorted(s.pd, g['d0']); A, B = s.path[max(0, m - 400):m][::-1], s.path[m:m + 400]; stop = len(A) > 3 and len(B) > 3 and hyp(A[np.argmin(np.abs(hyp(A - A[0]) - 25))] - B[np.argmin(np.abs(hyp(B - B[0]) - 25))]) < 12      # (back by the way he came: the town where he turns is an end)
        if o and o[-1][-1] == k - 1 and not stop and KIND.get(G[k - 1]['mode'], 'land') == KIND.get(g['mode'], 'land') and G[k - 1].get('col') == g.get('col'): o[-1].append(k)
        else: o.append([k])
    return o
def sway(Y, sc, T):
    """an old wagon road: the atlas of the 1820s has it as a few straight pieces, so gentle bends, some three or four pixels to either side (the road is not known closer than that); note 165"""
    u = along(Y) * sc; L = u[-1]; h = u[1] - u[0]; d = np.gradient(Y, axis=0); N = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(1e-9, hyp(d))[:, None]; q = abs(float(Y[0].sum() * 7.13 + Y[-1].sum() * 3.71)) % 6.28
    a = 2.9 * np.sin(u / 118 * 6.283 + q) + 1.9 * np.sin(u / 67 * 6.283 + 2.3 * q + 1); r = cKDTree(np.asarray(T, float)).query(Y)[0] * sc if len(T) else np.full(len(Y), 99.); k = np.clip(np.minimum(np.minimum(u, L - u), r) / 42, 0, 1); return Y + N * (a * k * k * (3 - 2 * k) / sc)[:, None]
def pier(s):
    """the Serpa Pinto tied up at Pier 8, Stapleton, on Staten Island (note 260): the sea line ends there, and from there it is a ride into the city"""
    if s.clip != 'france' or s.C['legs'][-1]['mode'] != 'sea': return
    import prep_common as pc
    at = lambda lo, la: np.array(pc.ll2(lo, la, s.area), float).ravel(); g = s.C['legs'][-1]; m = np.nonzero((s.pd >= g['d0'] - 1e-6) & (s.pd <= g['d1'] + 1e-6))[0]; P = s.path[m]; Q = at(-74.07, 40.627); k = int(np.nonzero(hyp(P - Q) < 90)[0][0])
    A = np.vstack([P[:k], at(-73.75, 40.44), at(-74.0, 40.53), at(-74.05, 40.6), Q]); B = np.linspace(Q, P[-1], 12); a, b = along(A), along(B); L = a[-1] + b[-1]; z = lambda u: g['d0'] + u / L * (g['d1'] - g['d0']); d = float(z(a[-1]))
    s.path = np.concatenate([s.path[:m[0]], A, B]); s.pd = np.concatenate([s.pd[:m[0]], z(a), z(a[-1] + b)]); s.C['legs'].append(dict(g, d0=d, mode='car')); g['d1'] = d
def film(s):
    """every ride of a clip as a flowing curve (his, and the others')"""
    pier(s)
    G = s.C['legs']; T = np.array([t[1:3] for t in s.T], float); mem = []; seas = []; n = len(s.dist); new = {}
    leg = lambda k: s.path[(s.pd >= G[k]['d0'] - 1e-6) & (s.pd <= G[k]['d1'] + 1e-6)]
    PL = [(d, s.spot(p)) for p in s.C.get('places') or [] for d in p['visits']]
    def ends(P, d0, d1):
        """a ride begins and ends on the very dot of its town (note 198)"""
        q = along(P); o = P.copy()
        for d, i, u in ((d0, 0, q), (d1, -1, q[-1] - q)):
            a, t = min(PL, key=lambda v: abs(v[0] - d), default=(9e9, None))
            if abs(a - d) > 1.5 or hyp(t - P[i]) > 12: r = hyp(T - P[i]); j = int(r.argmin()); t = T[j] if r[j] < 2.5 else None
            if t is not None: e = np.asarray(t, float) - P[i]; x = np.clip(1 - u / max(1., min(q[-1] * .5, 9 * hyp(e))), 0, 1); o += np.outer(x * x * (3 - 2 * x), e)
        return o
    def one(P, sg, kind, fix, road=False, w='mid'):
        box = P.min(0) - 60, P.max(0) + 60; on = land(s.area, box, min(sg) * .3 if kind == 'land' else 0) if kind != 'air' else None; bad = None if on is None else (lambda Q: ~on(Q)) if kind == 'land' else on
        X, _ = even(P, max(.05, min(sg) / 14)); Y = curve(P, sg, fix, bad, w=w)
        if road: Y = sway(Y, SM[w] / np.mean(sg), fix)
        if mem and kind == 'land':                                       # (a road he has already ridden: the very same line)
            h = along(X)[1]; g = np.exp(np.interp(np.linspace(0, 1, len(X)), np.linspace(0, 1, len(sg)), np.log(sg))); k = max(3, int(g.mean() / h)); W = np.zeros(len(X)); D = np.zeros_like(X)
            for A, B, H in mem:                                           # (the longest ride first: what one already gave is not taken again from another)
                r, i = cKDTree(A).query(X); q = np.log(H[i] / g); m = (r < 1.6) & (q < 1.9) & (q > -.95); m = np.convolve(np.pad(m.astype(float), 6, 'edge'), np.ones(13) / 13, 'valid') > .6; e = np.diff(np.r_[0, m.astype(int), 0]); f = np.arange(len(X))
                for a, b in zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0]):
                    whole = a < k and b > len(X) - k
                    if b - a < (4 * k if not whole else 0): continue
                    lo = 1 if a < k else np.clip((f - a) / (3. * k), 0, 1); hi = 1 if b > len(X) - k else np.clip((b - f) / (3. * k), 0, 1); w = np.minimum(lo, hi) * ((f >= a - k) & (f < b + k)); w = w * w * (3 - 2 * w); w = w * (1 - W); d = B[i] - Y; d = np.stack([np.interp(f, f[a:b], d[a:b, j]) for j in (0, 1)], 1); D += d * w[:, None]; W += w
            if W.max() > .5: D = blur(D, 1.5 + .3 * k * (1 - np.clip(W, 0, 1)) ** 2); D *= np.minimum(1, np.minimum(np.arange(len(X)), np.arange(len(X))[::-1]) / 4.)[:, None]; Y = Y + D
        if kind == 'land': mem.append((X, Y, np.exp(np.interp(np.linspace(0, 1, len(X)), np.linspace(0, 1, len(sg)), np.log(sg)))))
        return Y
    import prep_common as pc
    def own(P):
        """a short ride of which the real road is known (short_roads.json): that road"""
        for o in RL:
            for Q in (o, o[::-1]):
                if hyp(Q[0] - P[0]) < 3 and hyp(Q[-1] - P[-1]) < 3: return Q, True
        return P, False
    RL = [np.stack(pc.ll2(*np.array(o['pts'], float).T, s.area), 1) for o in ROADS] if s.area == 'east' else []
    R = []
    for q in groups(s):
        P = np.vstack([leg(k) for k in q]); P, real = own(P); d0, d1 = G[q[0]]['d0'], G[q[-1]]['d1']; e = min(.5, .02 * (d1 - d0)); f = np.clip(np.searchsorted(s.dist, np.linspace(d0 + e, d1 - e, 9)), 0, n - 1); w = 'mid' if KIND.get(G[q[0]]['mode']) else 'real' if real else style(P, float(np.median(s.sc[f])), G[q[0]]['mode']); R.append((q, ends(P, d0, d1), SM[w] / s.sc[f], w, real))
    for q, P, sg, w, real in sorted(R, key=lambda r: -along(r[1])[-1] * (.5 if r[2].max() > 2.5 * r[2].min() else 1)):      # (the longest first; one on which the camera comes from close by to far off follows the line of the other)
        kind = KIND.get(G[q[0]]['mode'], 'land')
        if kind == 'air' and s.clip == 'paris': continue                  # (the flight of 1947: great circles between its halts)
        V = {round(d, 1) for p in s.C.get('places') or [] for d in p['visits']}; J = [leg(k)[-1] for k in q[:-1]]; Y = one(P, sg, kind, list(T) if kind == 'land' else [j for j, k in zip(J, q) if round(G[k]['d1'], 1) in V], w == 'wagon', w)
        if kind == 'sea':                                                 # (there and back over the same sea: one line)
            z = next((z for z in seas if hyp(z[0] - Y[-1]) < 15 and hyp(z[-1] - Y[0]) < 15), None)
            if z is not None: Y = even(z[::-1], along(z)[-1] / (len(Y) - 1))[0]; [G[k].update(back=1) for k in q]
            seas.append(Y)
        c = along(Y); w = np.cumsum([along(leg(k))[-1] for k in q]); at = [0, *[int(round(v / w[-1] * (len(Y) - 1))) for v in w[:-1]], len(Y) - 1]
        # the way's own measure: even all along it, but a town he is known to be in on a day keeps its place
        mark = [(0, G[q[0]]['d0'])] + [(c[a], G[k]['d1']) for a, k in zip(at[1:-1], q[:-1]) if round(G[k]['d1'], 1) in V] + [(c[-1], G[q[-1]]['d1'])]; od = np.interp(c, *zip(*mark))
        for a, k0, k1 in zip(at[1:-1], q[:-1], q[1:]): G[k0]['d1'] = G[k1]['d0'] = float(od[a])
        new[q[0]] = (Y, od); [new.setdefault(k, None) for k in q[1:]]
    path, pd = [], []
    for k in range(len(G)):
        if k in new:
            if new[k]: path.append(new[k][0]); pd.append(new[k][1])
        else: m = (s.pd >= G[k]['d0'] - 1e-6) & (s.pd <= G[k]['d1'] + 1e-6); path.append(s.path[m]); pd.append(s.pd[m])
    if path: s.path, s.pd = np.concatenate(path), np.concatenate(pd)
    for o in s.C.get('others') or []:
        for g in o['segs']:
            if g['fb'] <= g['fa'] or len(g['pts']) < 2 or along(np.asarray(g['pts'], float))[-1] < 5: continue
            f = np.clip(np.linspace(g['fa'], g['fb'], 9).astype(int), 0, n - 1); P = np.asarray(g['pts'], float); w = style(P, float(np.median(s.sc[f])), 'rail'); g['pts'] = one(P, SM[w] / s.sc[f], 'land', T, False, w); g['cum'] = along(g['pts'])
