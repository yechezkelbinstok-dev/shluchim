# halfcut.py PART [SECONDS 1]: names that stand cut by the picture's edge for longer than SECONDS, whether the camera moves or not, on what the film really draws (two-line names measured as two lines): how long, how much of the name is seen, how fast the camera goes
import sys, os, pickle, json, types; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np
part = sys.argv[1]; SEC = float(sys.argv[2]) if len(sys.argv) > 2 else 1.; H = os.path.dirname(os.path.abspath(__file__)) + '/../../names_plan/'
import landways as lw, countries as co; cc, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb')); C = np.stack(cc, 1).astype(float); Z = np.load(H + f'ways{part}.npz'); J = json.load(open(H + f'part{part}.json')); n0 = Z['n0']; cl = [str(q) for q in Z['clips']]; at = lambda f: (lambda k: f'{cl[k]}:{f - int(n0[k])}')(int(np.searchsorted(n0, f, 'right')) - 1); M = {}; L = []
for k, c in enumerate(cl):
    a, b = int(n0[k]), int(n0[k + 1])
    for i, p in lw.moving(types.SimpleNamespace(clip=c, date=range(b - a), sc=C[a:b, 2])).items(): M.setdefault(i, np.full((int(n0[-1]), 2), np.nan))[a:b] = p
f = np.arange(int(n0[-1])); vel = np.r_[0, np.hypot(np.diff(C[:, 0]), np.diff(C[:, 1])) * C[1:, 2] * 60]
for i, v in J['lands'].items():
    i = int(i)
    if i not in M: continue
    up = np.zeros(len(f), bool); [up.__setitem__(slice(max(0, a), max(0, b)), True) for a, b, *_ in v['on']]; n = len(co.lines(v['name'])); w = WW[i]; h = NN[i][5] * (1.35 * (n - 1) + .72)
    dx, dy = (M[i] - C[:, :2]).T; r, s = C[:, 3], C[:, 2]; X, Y = 960 + s * (np.cos(r) * dx - np.sin(r) * dy), 540 + s * (np.sin(r) * dx + np.cos(r) * dy)
    g = np.clip(np.minimum(X + w / 2, 1920) - np.maximum(X - w / 2, 0), 0, w) / w * np.clip(np.minimum(Y + h / 2, 1080) - np.maximum(Y - h / 2, 0), 0, h) / h; b = up & (g > .04) & (g < .97); e = np.diff(np.r_[0, b.astype(int), 0])
    for a, z in zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0]):
        if z - a >= SEC * 60: m = (a + z) // 2; L.append(((z - a) / 60, f"{v['name']!r:28s} {at(a)}-{at(z - 1).split(':')[1]} {(z - a) / 60:4.1f} s, seen {g[a:z].mean():.0%}, at ({X[m]:.0f},{Y[m]:.0f}), camera {vel[a:z].mean():.0f} px/s"))
for t, q in sorted(L, reverse=True): print(q)
print('part', part, len(L), 'names cut, together', round(sum(l[0] for l in L)), 's')
