# offmid.py PART LOOKS.pkl WAYS.npz... [plan]: in pictures that stand, how far each country's name is from the middle of what one sees of its land, in the land's own half-widths (notes 263, 275); the longest and worst of them
import sys, os, pickle, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); CAM, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb')); J = json.load(open(f'{lw.HERE}/names_plan/part{part}.json')) if 'plan' in sys.argv else None
yy, xx = np.mgrid[0:54, 0:96]; mid = {}
for k, r in enumerate(R):
    for i in r:
        o = r[i][1] / 255.; n = o.sum()
        if n > 8: cx, cy = (o * xx).sum() / n, (o * yy).sum() / n; mid[k, i] = cx * 20 + 10, cy * 20 + 10, np.sqrt((o * (xx - cx) ** 2).sum() / n) * 20 + 40, np.sqrt((o * (yy - cy) ** 2).sum() / n) * 20 + 40, n, r[i][0]
for f in [v for v in sys.argv[3:] if v != 'plan']:
    z = np.load(f); fr = z['fr']; n0 = z['n0']; C = [str(c) for c in z['clips']]; K = np.arange(0, len(fr), lw.EACH)[:len(R)]; x, y, sc, r_ = (CAM[j][fr[K]] for j in range(4)); st = np.r_[True, (np.abs(np.diff(x)) + np.abs(np.diff(y))) * sc[1:] + np.abs(np.diff(np.log(sc))) * 900 < 1.2]; L = []; T = 0
    for i in {i for _, i in mid}:
        q = co.NAMES[i]; k_ = f'{q[2]}|{q[0]}'.replace('\n', '~')
        if 'u' + k_ not in z.files: continue
        u = z['u' + k_] & ~z['c' + k_]
        if J: u = np.zeros(len(fr), bool); [u.__setitem__((fr >= a_) & (fr < b_), True) for v in J['lands'].values() if v['name'] == q[2] and v['d'][0] == q[0] for a_, b_, *_ in v['on']]
        W = z['w' + k_][K]; a, b = np.cos(r_) * sc, np.sin(r_) * sc; X, Y = 960 + a * (W[:, 0] - x) - b * (W[:, 1] - y), 540 + b * (W[:, 0] - x) + a * (W[:, 1] - y); e = np.zeros(len(K))
        for k in np.nonzero(st & u[K])[0]:
            if (k, i) in mid: cx, cy, sx, sy, n, c = mid[k, i]; e[k] = np.hypot((X[k] - cx) / sx, (Y[k] - cy) / sy)
        bad = e > 1.; T += bad.sum() * .3; d = np.diff(np.r_[0, bad.astype(int), 0])
        for s, t in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            if t - s >= 12: g = fr[K[s]]; j = int(np.searchsorted(n0, g, 'right')) - 1; m = (s + t) // 2; L.append(((e[s:t] - 1).sum() * .3, (t - s) * .3, q[2].replace('\n', ' '), f'{C[j]}:{g - int(n0[j])}', e[s:t].max(), X[m], Y[m], *mid.get((m, i), (0, 0))[:2]))
    L.sort(reverse=True); print(os.path.basename(f), 'far from the middle', round(T), 's,', len(L), 'times'); [print(f'   {n:24s} {w:24s} {d:5.1f} s, off {e:.1f}, at {X:.0f}, {Y:.0f}, middle {cx:.0f}, {cy:.0f}') for _, d, n, w, e, X, Y, cx, cy in L[:22]]
