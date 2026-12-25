# unsaid.py PART LOOKS.pkl WAYS.npz... [plan]: every stretch of 4 s or more in which a country has room for its name and does not have it (from the looks that landways.py keeps with LOOKS=FILE)
import sys, os, pickle, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); CAM, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb')); J = json.load(open(f'{lw.HERE}/names_plan/part{part}.json')) if 'plan' in sys.argv else None; best = {}
for i in {i for r in R for i in r}: h = NN[i][5] * 1.35 * len(co.NAMES[i][2].split('\n')) - NN[i][5] * .2; E = lw.edge(WW[i], h, -WW[i] / 2); best[i] = np.array([(r[i][0] + 30 * E).min() if i in r else 99. for r in R]), np.array([r[i][1].sum() / 255. * 400 / (WW[i] * h) if i in r else 0. for r in R])
for f in [v for v in sys.argv[3:] if v != 'plan']:
    z = np.load(f); fr = z['fr']; n0 = z['n0']; C = [str(c) for c in z['clips']]; T = 0; L = []
    for i, (b, room) in best.items():
        q = co.NAMES[i]; k = f'{q[2]}|{q[0]}'.replace('\n', '~'); u = z['u' + k] & ~z['c' + k] if 'u' + k in z.files else np.zeros(len(fr), bool)
        if J: u = np.zeros(len(fr), bool); [u.__setitem__((fr >= a_) & (fr < b_), True) for v in J['lands'].values() if v['name'] == q[2] and v['d'][0] == q[0] for a_, b_, *_ in v['on']]
        m = (b < 1.3) & (room > 2.5) & ~u[np.arange(len(b)) * lw.EACH]; d = np.diff(np.r_[0, m.astype(int), 0])
        for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            if e - s >= 13: g = fr[s * lw.EACH]; j = int(np.searchsorted(n0, g, 'right')) - 1; T += (e - s) * lw.EACH / 10; L.append(((e - s) * lw.EACH / 10, q[2].replace('\n', ' '), f'{C[j]}:{g - int(n0[j])}'))
    L.sort(reverse=True); print(os.path.basename(f), len(L), 'times,', round(T), 's in all:', ' | '.join(f'{n} {w} {d:.0f}s' for d, n, w in L[:16]))
