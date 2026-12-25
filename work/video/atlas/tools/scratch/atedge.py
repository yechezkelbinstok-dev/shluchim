# atedge.py PART WAYS.npz... [plan: as names_plan has them in the end]: seconds in which a country's name stands close to the picture's edge while the camera stands (needs the cameras calmness.py keeps), and the longest of them
import sys, pickle, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co
part = int(sys.argv[1]); CAM, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb'))
import json; J = json.load(open(f'{lw.HERE}/names_plan/part{part}.json')) if 'plan' in sys.argv else None
for f in [v for v in sys.argv[2:] if v != 'plan']:
    z = np.load(f); fr = z['fr']; n0 = z['n0']; C = [str(c) for c in z['clips']]; x, y, sc, r = (CAM[j][fr] for j in range(4)); T = 0; L = []
    st = np.r_[True, (np.abs(np.diff(x)) + np.abs(np.diff(y))) * sc[1:] + np.abs(np.diff(np.log(sc))) * 900 < .4]
    for i, q in enumerate(co.NAMES):
        k = f'{q[2]}|{q[0]}'.replace('\n', '~')
        if 'w' + k not in z.files: continue
        W = z['w' + k]; up = z['u' + k] & ~z['c' + k]
        if J: up = np.zeros(len(fr), bool); [up.__setitem__((fr >= a_) & (fr < b_), True) for v in J['lands'].values() if v['name'] == q[2] and v['d'][0] == q[0] for a_, b_, *_ in v['on']]
        w, h = WW[i], NN[i][5] * 1.35 * len(q[2].split('\n')); a, b = np.cos(r) * sc, np.sin(r) * sc; dx, dy = W[:, 0] - x, W[:, 1] - y; X, Y = 960 + a * dx - b * dy, 540 + b * dx + a * dy
        e = np.minimum(np.minimum(X - w / 2, 1920 - X - w / 2) / 90, np.minimum(Y - h / 2, 1080 - Y - h / 2) / 60); bad = up & st & (e < 1); e_ = np.diff(np.r_[0, bad.astype(int), 0]); T += bad.sum() / 10
        L += [((t - s) / 10, q[2], fr[s], X[s], Y[s]) for s, t in zip(np.nonzero(e_ == 1)[0], np.nonzero(e_ == -1)[0]) if t - s > 25]
    L.sort(reverse=True); print(os.path.basename(f), 'at the edge while the camera stands', round(T), 's,', len(L), 'times 2.5 s or more')
    for d, n, g, X_, Y_ in L[:14]: j = int(np.searchsorted(n0, g, 'right')) - 1; print(f'   {d:5.1f} s {n!r:26} {C[j]}:{g - int(n0[j])}  at {X_:.0f}, {Y_:.0f}')
