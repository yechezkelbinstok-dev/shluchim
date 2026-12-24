# The camera's way made calm (the owner, notes 206, 222, 233, 237, 238, 240): it comes to rest without going past the place, does not go a little one way and back again, and every move starts and stops softly.
import numpy as np
from scipy.ndimage import gaussian_filter1d as gf
NEAR = 130.                                                              # px: a swing smaller than this is a wobble, not a move
SOFT = 22.                                                               # frames: how softly it starts and stops
def still(ck, sc, v=.05, least=20):
    """the stretches where it stands: [(from, to)]"""
    m = np.r_[0, np.hypot(*np.diff(ck, axis=0).T) * sc[1:] + np.abs(np.diff(np.log(sc))) * 960]; q = np.diff(np.r_[0, (m < v).astype(int), 0]); return [(int(a), int(b) - 1) for a, b in zip(np.nonzero(q == 1)[0], np.nonzero(q == -1)[0]) if b - a >= least]
def iron(v, w, pins):
    """one coordinate of its way: between two places where it stands (pins) every swing smaller than NEAR px is taken out, and it goes only forward from one turn to the next. w: px for one unit of v"""
    v = np.asarray(v, float).copy()
    for a, b in zip(pins, pins[1:]):
        if b - a < 3: continue
        x = v[a:b + 1]; d = np.sign(np.diff(x)); i = np.nonzero(d)[0]; T = [0] + [int(k) for j, k in zip(i, i[1:]) if d[j] != d[k]] + [len(x) - 1]; px = lambda i, j: abs(x[i] - x[j]) * min(w[a + i], w[a + j])
        while len(T) > 2:
            g = [px(i, j) for i, j in zip(T, T[1:])]; k = int(np.argmin(g))
            if g[k] >= NEAR: break
            if k == 0: del T[1]
            elif k == len(g) - 1: del T[-2]
            else: del T[k:k + 2]
        for i, j in zip(T, T[1:]):
            y = x[i:j + 1]; up = x[j] >= x[i]; z = y if up else -y; z = np.clip(z, z[0], z[-1]); z = (np.maximum.accumulate(z) + np.minimum.accumulate(z[::-1])[::-1]) / 2; x[i:j + 1] = z if up else -z
        v[a:b + 1] = x
    return v
def hold(ck, sc):
    """a move so small that it is only a creep (under 26 px, no nearer or wider) is not made: it stands, and the next real move takes the difference up"""
    ck, sc = ck.copy(), sc.copy(); R = still(ck, sc); C, L = ck.copy(), np.log(sc); l = L.copy()
    for k, (a, b) in enumerate(R[1:], 1):
        p, q = R[k - 1]
        if np.hypot(*(C[a] - ck[q])) * sc[q] < 26 and abs(L[a] - l[q]) < .015: ck[q:b + 1] = ck[q]; l[q:b + 1] = l[q]
        else: u = np.linspace(0, 1, a - q + 1); u = 1 - u * u * (3 - 2 * u); ck[q:a + 1] = C[q:a + 1] + u[:, None] * (ck[q] - C[q]); l[q:a + 1] = L[q:a + 1] + u * (l[q] - L[q])
    if R: a = R[-1][1]; n = len(sc) - a; u = np.linspace(0, 1, max(2, n))[:n]; u = 1 - u * u * (3 - 2 * u); ck[a:] = C[a:] + u[:, None] * (ck[a] - C[a]); l[a:] = L[a:] + u * (l[a] - L[a])
    return ck, np.exp(l)
def calm(ck, sc):
    """the wobbles out"""
    ck, sc = hold(ck, sc); R = still(ck, sc); pins = sorted({0, len(sc) - 1, *[k for r in R for k in r]}); l = iron(np.log(sc), np.full(len(sc), 700.), pins); s = np.exp(l); return np.stack([iron(ck[:, i], sc, pins) for i in (0, 1)], 1), s
def soft(ck, sc, rot, sg=SOFT): return gf(ck, sg, axis=0, mode='nearest'), np.exp(gf(np.log(sc), sg, mode='nearest')), gf(rot, sg, mode='nearest')
