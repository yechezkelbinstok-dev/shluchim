# calmness.py PART [WAYS.npz] [all] [plan: as names_plan/part{PART}.json has them in the end]: how the countries' names behave by their ways alone (names_plan/ways{PART}.npz): every slide over the land, every coming and going in the middle of the picture, how long each is away, and where it stands in the views that stand still (note 283)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, film, countries as co
part = int(sys.argv[1]); al = 'all' in sys.argv; import json; J = json.load(open(f'{lw.HERE}/names_plan/part{part}.json')); z = np.load(next((v for v in sys.argv[2:] if v.endswith('.npz')), lw.FILE(part))); fr = z['fr']; n0 = z['n0']; C = [str(c) for c in z['clips']]; import pickle; KEEP = os.environ.get('CAMS', '/dev/shm') + f'/cams{part}.pkl'      # (the camera and the names' widths are slow to load: kept there; delete it when a camera changes)
if not os.path.exists(KEEP):
    Fs = [film.Film(c) for c in C]; F0 = Fs[0]; pickle.dump(([np.concatenate([F.cam[:, j] if j == 3 else F.ck[:, j] if j < 2 else F.sc for F in Fs]) for j in range(4)], F0.N, [max(F0.w(v, 'm', q[5], q[6]) for v in q[2].split('\n')) for q in F0.N]), open(KEEP, 'wb'))
CAM, NN, WW = pickle.load(open(KEEP, 'rb')); cam = lambda j: CAM[j]
x, y, sc, r = (cam(j)[fr] for j in (0, 1, 2, 3)); vel = np.r_[0, np.hypot(np.diff(x), np.diff(y)) * sc[1:] * 10]; at = lambda m: (lambda k: f'{C[k]}:{fr[m] - int(n0[k])}')(int(np.searchsorted(n0, fr[m], 'right')) - 1); tot = [0, 0., 0, 0., 0., 0.]; L = []
sp = lambda b: (lambda e: list(zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0])))(np.diff(np.r_[0, b.astype(int), 0]))
for i, q in enumerate(co.NAMES):
    k = f'{q[2]}|{q[0]}'.replace('\n', '~')
    if 'w' + k not in z.files: continue
    W = z['w' + k]; up = z['u' + k] & ~z['c' + k]
    if 'plan' in sys.argv: up = np.zeros(len(fr), bool); [up.__setitem__((fr >= a_) & (fr < b_), True) for v in J['lands'].values() if v['name'] == q[2] and v['d'][0] == q[0] for a_, b_, *_ in v['on']]
    t = q[2].split('\n'); p = NN[i]; w = WW[i]; h = p[5] * 1.35 * len(t); a, b = np.cos(r) * sc, np.sin(r) * sc; dx, dy = W[:, 0] - x, W[:, 1] - y; X, Y = 960 + a * dx - b * dy, 540 + b * dx + a * dy
    e = np.minimum(np.minimum(X - w / 2, 1920 - X - w / 2), np.minimum(Y - h / 2, 1080 - Y - h / 2)); see = up & (e > -h); tot[5] += see.sum() / 10; g = np.r_[0, np.hypot(*np.diff(W, axis=0).T) * sc[1:]] * 10 * see; g[g > 480] = 0; m = np.convolve(g > 5, np.ones(15), 'same') > 0
    for s0, s1 in sp(m):
        d = g[s0:s1].sum() / 10
        if d > 12: tot[0] += 1; tot[1] += d; L.append((s0, f'slides {d:5.0f} px in {(s1 - s0) / 10 - 1.4:4.1f} s, at most {g[s0:s1].max():4.0f} px/s, camera {vel[s0:s1].max():4.0f}', q[2]))
    S = sp(up)
    for j, (s0, s1) in enumerate(S):
        for m_, what in ((s0, 'comes'), (s1 - 1, 'goes')):
            if 1 < m_ < len(fr) - 2 and e[m_] > (110 if vel[max(0, m_ - 3):m_ + 4].max() > 60 else 20): tot[2] += 1; L.append((m_, f'{what} in the picture, {e[m_]:4.0f} px from its edge, camera {vel[max(0, m_ - 3):m_ + 4].max():4.0f}, {at(m_)}', q[2]))
        if j: tot[3] += (s0 - S[j - 1][1]) / 10; (s0 - S[j - 1][1] > 60) and L.append((S[j - 1][1], f'away {(s0 - S[j - 1][1]) / 10:5.1f} s', q[2]))
if al: [print(f'{at(m):24s} {n:26s} {t}'.replace('\n', ' ')) for m, t, n in sorted(L)]
print('part', part, 'slides', tot[0], round(tot[1]), 'px | come or go inside', tot[2], '| between two places away', round(tot[3]), 's | up', round(tot[5]), 's')
