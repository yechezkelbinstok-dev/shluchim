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

def ease1(t, a=.38):
    """a move that starts softly, goes evenly and stops softly; a: the part of it that is the start (and the same for the stop)"""
    t = np.clip(t, 0, 1); up = lambda x: a * (np.clip(x / a, 0, 1) ** 3 - np.clip(x / a, 0, 1) ** 4 / 2); return (up(t) + np.clip(t - a, 0, 1 - 2 * a) + a / 2 - up(1 - np.maximum(t, 1 - a))) / (1 - a) if a < .5 else t * t * (3 - 2 * t)
def ease2(t, a=.2):
    """a move that starts at once and comes to rest long and softly (a: the part of it in which it gets going)"""
    x = np.linspace(0, 1, 2001); u = np.clip(x / a, 0, 1); v = np.where(x < a, u * u * (3 - 2 * u), (np.cos(np.pi * np.clip((x - a) / (1 - a), 0, 1)) + 1) / 2); q = np.r_[0, np.cumsum((v[1:] + v[:-1]) / 2)]; return np.interp(np.clip(t, 0, 1), x, q / q[-1])
def glide(ck, sc, rot, R, holds=(), skip=(), straight=(), thru=(), least=(), rest=(), trip=(), into=(), see_=(), top=285.):
    """the camera from one standing view to the next (note 293): one move, one zoom. ck, sc, rot: its old way; R: the standing views [(from, to, x, y, k)]: the picture moved by x, y px and made k times as large.
    Between two views the zoom goes one way only, with one soft start and one soft stop, and the place moves with the zoom, so that everything flows to or from one point. On a long trip, where the old way went far out to show the whole of it, it goes out once and in once.
    holds: by hand, (from, to, frame): it stands from the one to the other as the view at that frame stands; skip: views (their first frame) at which it does not stop. straight: frames of moves that do not go out first: it goes along with him. least: (frame, scale, from, to): the move at that frame goes no farther out than that scale, and the place moves between those two frames, along with him. top: px a second"""
    n = len(sc); l = np.log(sc); C, L, r = ck.copy(), l.copy(), rot.copy(); see = {}
    def put(x, y, k, f): q = l[f] + np.log(k); s = np.exp(q); dx, dy = -x / s, -y / s; t = rot[f]; return ck[f] + np.array([np.cos(t) * dx + np.sin(t) * dy, -np.sin(t) * dx + np.cos(t) * dy]), float(q), float(t)
    V = [(int(a), int(b), put(x, y, k, (int(a) + int(b)) // 2), k) for a, b, x, y, k in R if a not in skip]
    old = [(int(a), int(b), put(x, y, k, (int(a) + int(b)) // 2), k) for a, b, x, y, k in R]
    for a, b, f in holds: w = next(v for v in V + old if v[0] <= f <= v[1]); V = [v for v in V if v[1] < a or v[0] > b] + [(a, b, w[2], w[3])]
    mine = set()
    for a, b, z, p, X, Y in see_:                                          # (by hand, note 308: from, to, px a km, a place on the map and where on the picture it stands: what the scene is about, as close as it can be; between two of these the zoom goes one way only)
        t = float(rot[(a + b) // 2]); dx, dy = (X - 960) / z, (Y - 540) / z; q = np.asarray(p, float) - np.array([np.cos(t) * dx + np.sin(t) * dy, -np.sin(t) * dx + np.cos(t) * dy]); V = [v for v in V if v[1] < a or v[0] > b] + [(a, b, (q, float(np.log(z)), t), 1.)]; mine.add(a)
    V.sort(key=lambda v: v[0]); info = []
    if V[0][0] < 30: V[0] = (0, *V[0][1:])
    if V[-1][1] > n - 30: V[-1] = (V[-1][0], n - 1, *V[-1][2:])
    for a, b, v, _ in V: C[a:b + 1] = v[0]; L[a:b + 1] = v[1]; r[a:b + 1] = v[2]
    if V[0][0] > 0: a, v, k = V[0][0], V[0][2], V[0][3]; d = (v[0] - ck[a]) * np.exp(v[1]); L[:a] = l[:a] + np.log(k); C[:a] = ck[:a] + d / np.exp(L[:a])[:, None]
    if V[-1][1] < n - 1: b, v, k = V[-1][1], V[-1][2], V[-1][3]; d = (v[0] - ck[b]) * np.exp(v[1]); L[b:] = l[b:] + np.log(k); C[b:] = ck[b:] + d / np.exp(L[b:])[:, None]
    for (a_, a, A, ka), (b, _, B, kb) in zip(V, V[1:]):
        f = np.arange(a, b + 1); u = (f - a) / max(1, b - a); T = max(1, b - a) / 60; k = np.log(ka) + (np.log(kb) - np.log(ka)) * u; low = l[a:b + 1].min(); bot = max(float((l[a:b + 1] + k).min()), float(low)); lo = min(A[1], B[1])
        go = next((q for q in least if a < q[0] < b), None)
        if go: bot = max(bot, float(np.log(go[1])))
        tr = next((q for q in trip if a < q[0] < b), None)
        if tr:                                                             # (trip, by hand: (frame, out by, in from, scale, x, y): back till the whole way is seen, a short look, and in on where he comes to, while he comes to it; each half flows from or to one point. x, y: the view between, px off the middle of the two)
            _, p, q, w, x, y = tr; p, q = p - a, q - a; m = len(f) - 1; w = np.log(w); H = (A[0] + B[0]) / 2 - np.array([x, y]) / np.exp(w); e1, e2 = ease1(np.arange(m + 1) / p, .45), ease1((np.arange(m + 1) - q) / (m - q), .45); z = A[1] + (w - A[1]) * e1 + (B[1] - w) * e2; L[f] = z
            h = lambda s0, s1, zz: ((1 / np.exp(s0) - 1 / np.exp(zz)) / (1 / np.exp(s0) - 1 / np.exp(s1)))[:, None]; n0 = np.arange(m + 1) < (p + q) / 2; C[f] = np.where(n0[:, None], A[0] + (H - A[0]) * h(A[1], w, z), H + (B[0] - H) * h(w, B[1], z)); r[f] = A[2] + (B[2] - A[2]) * ease1(u); info.append((a, b, 'trip')); continue
        if lo - bot > .15 and not any(a < m < b for m in straight) and not (a_ in mine and b in mine):      # (out and in again: the old way between, so that he stays in the picture; each half one soft zoom)
            flat = np.nonzero(l[a:b + 1] < low + .02)[0]; p, q = max(1, int(flat[0])), int(flat[-1]); m = len(f) - 1; e1, e2 = ease1(np.arange(m + 1) / p), ease1((np.arange(m + 1) - q) / max(1, m - q)); z = A[1] + (bot - A[1]) * e1 + (B[1] - bot) * e2
            t = [(m0, np.log(sc0)) for m0, sc0 in thru if a < m0 < a + p]      # (by hand: how far out it has to be, and by when; two points of one size: it follows him at that size)
            if t: from scipy.interpolate import PchipInterpolator as pi; z[:p + 1] = gf(np.pad(pi([a, *[q[0] for q in t], a + p], [A[1], *[q[1] for q in t], bot])(f[:p + 1]), 90, 'edge'), 30)[90:-90]
            if go: w = ease1((f - go[2]) / (go[3] - go[2]), .4)[:, None]; L[f] = z; C[f] = A[0] + (B[0] - A[0]) * w; r[f] = A[2] + (B[2] - A[2]) * w[:, 0]; info.append((a, b, 'out and in', float(np.exp(bot)))); continue
            v, y = (A[0] - ck[a]) * np.exp(A[1]), (B[0] - ck[b]) * np.exp(B[1]); g = ease1(u)[:, None]; L[f] = z; C[f] = ck[f] + (v * (1 - g) + y * g) / np.exp(z)[:, None]; r[f] = rot[f]; info.append((a, b, 'out and in', float(np.exp(bot)))); continue
        s0, s1 = np.exp(A[1]), np.exp(B[1]); D = float(np.hypot(*(B[0] - A[0]))) * min(s0, s1) + abs(A[1] - B[1]) * 420; e = ease2(u) if any(a < m < b for m in rest) else ease1(u, float(np.clip(1 - D / T / top, .16, .42))); q = A[1] + (B[1] - A[1]) * e
        g = e if abs(A[1] - B[1]) < .02 else (1 / s0 - 1 / np.exp(q)) / (1 / s0 - 1 / s1); L[f] = q; C[f] = A[0] + (B[0] - A[0]) * g[:, None]; r[f] = A[2] + (B[2] - A[2]) * e; info.append((a, b, 'one'))
    for q, b in into:                                                      # (into, by hand: from the one frame to the other straight in on where he comes to, one soft zoom to one point: the town he sails to never drifts off to the picture's edge on the way)
        f = np.arange(q, b + 1); e = ease1((f - q) / (b - q), .45); z = L[q] + (L[b] - L[q]) * e; h = (1 / np.exp(L[q]) - 1 / np.exp(z)) / (1 / np.exp(L[q]) - 1 / np.exp(L[b])); X = C[q] + (C[b] - C[q]) * h[:, None]
        w = ease1((f - q) / 80., .5)[:, None]; C[f] = C[f] * (1 - w) + X * w; L[f] = L[f] * (1 - w[:, 0]) + z * w[:, 0]
    for a, b, *_ in see_:                                                  # (a view of a moment only: the camera does not stop there, one move flows into the next)
        if b - a < 6: f = np.arange(a - 80, b + 81); w = np.clip(np.minimum(f - f[0], f[-1] - f) / 45., 0, 1); w = (w * w * (3 - 2 * w))[:, None]; C[f] = C[f] * (1 - w) + gf(C, 26, axis=0, mode='nearest')[f] * w
    return soft(C, np.exp(L), r, 9.) + (info,)
