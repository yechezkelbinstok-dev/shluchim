# offland.py PART LOOKS.pkl WAYS.npz... [plan]: how much of each country's name (where more than half of it is seen) lies off its own land: over the sea, a lake or a neighbour (notes 263, 274); the longest and worst of them
import sys, os, pickle, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); CAM, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb')); J = json.load(open(f'{lw.HERE}/names_plan/part{part}.json')) if 'plan' in sys.argv else None
for f in [v for v in sys.argv[3:] if v != 'plan']:
    z = np.load(f); fr = z['fr']; n0 = z['n0']; C = [str(c) for c in z['clips']]; K = np.arange(0, len(fr), lw.EACH)[:len(R)]; x, y, sc, r_ = (CAM[j][fr[K]] for j in range(4)); L = []; T = 0
    for i, q in enumerate(co.NAMES):
        k_ = f'{q[2]}|{q[0]}'.replace('\n', '~')
        if 'u' + k_ not in z.files: continue
        u = z['u' + k_] & ~z['c' + k_]
        if J: u = np.zeros(len(fr), bool); [u.__setitem__((fr >= a_ + 36) & (fr < b_ - 36), True) for v in J['lands'].values() if v['name'] == q[2] and v['d'][0] == q[0] for a_, b_, *_ in v['on']]
        W = z['w' + k_][K]; a, b = np.cos(r_) * sc, np.sin(r_) * sc; X, Y = 960 + a * (W[:, 0] - x) - b * (W[:, 1] - y), 540 + b * (W[:, 0] - x) + a * (W[:, 1] - y); e = np.zeros(len(K)); w, h = WW[i], NN[i][5] * 1.0 * (1 + q[2].count('\n'))
        for k in np.nonzero(u[K])[0]:
            if i not in R[k]: e[k] = 1 if 0 < X[k] < 1920 and 0 < Y[k] < 1080 else 0; continue
            o = R[k][i][1] / 255.; gx = np.linspace(X[k] - w / 2, X[k] + w / 2, 25); gy = np.linspace(Y[k] - h / 2, Y[k] + h / 2, 3); gx, gy = np.meshgrid(gx, gy); s = (gx > 2) & (gx < 1918) & (gy > 2) & (gy < 1078)
            if s.sum() > 37: e[k] = 1 - o[np.clip((gy[s] // 20).astype(int), 0, 53), np.clip((gx[s] // 20).astype(int), 0, 95)].mean()
        bad = e > .12; T += bad.sum() * .3; d = np.diff(np.r_[0, bad.astype(int), 0])
        for s, t in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            if t - s >= 3: g = fr[K[s]]; j = int(np.searchsorted(n0, g, 'right')) - 1; m = (s + t) // 2; L.append((e[s:t].sum() * .3, (t - s) * .3, q[2].replace('\n', ' '), f'{C[j]}:{g - int(n0[j])}', e[s:t].max(), X[m], Y[m]))
    L.sort(reverse=True); print(os.path.basename(f), 'off its own land', round(T), 's,', len(L), 'times'); [print(f'   {n:24s} {w:24s} {d:5.1f} s, at most {e * 100:3.0f} %, at {X:.0f}, {Y:.0f}') for _, d, n, w, e, X, Y in L[:40]]
