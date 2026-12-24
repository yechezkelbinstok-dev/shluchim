# His ways as flowing curves (the owner, notes 165, 228, 236, 238: "not smooth", "turny bumpy"): the same roads and railways through the same towns, but every little kink taken out, as much as the eye can see at the distance the camera
# has when he rides there. Each ride is one curve from the town he starts in to the town he comes to; it still goes through every town of the map it went through; two rides on the same road lie on the same curve; it does not run into the sea.
import numpy as np
from scipy.spatial import cKDTree
SMOOTH = 34.                                                              # how much of the way is smoothed together, in pixels of the picture (one standard deviation)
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
def curve(P, sg_km, towns=(), sea=None, tight=1.):
    """one ride. sg_km: the smoothing in km at the start, in the middle and at the end of it; towns: points of the map near the way that it must go through"""
    X, u = even(np.asarray(P, float), max(.05, min(sg_km) / 14)); h = u[1]; L = u[-1]; sg = np.interp(u / L, np.linspace(0, 1, len(sg_km)), sg_km) / h * tight; sg = np.minimum(sg, L / h / 7.)
    Y = blur(blur(X, sg), sg * .5); T = cKDTree(X); fix = []
    for t in towns:                                                    # (a town the old way touched: the new one is drawn over to it, gently, over some three widths of the smoothing)
        r, i = T.query(t)
        if r < 6. and 3 * h < u[i] < L - 3 * h: fix.append((i, np.asarray(t, float) if r < 3. else X[i]))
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
