# fades.py PART [WAYS.npz] [plan] [all]: every time a country's name fades in or out where one can see it (note 285): more than a quarter of it is in the picture in the middle of the fade. Left out: a land that begins or ends that very day, and a name that gives way to another in the same place
import sys, os, json, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co
part = int(sys.argv[1]); J = json.load(open(f'{lw.HERE}/names_plan/part{part}.json')); z = np.load(next((v for v in sys.argv[2:] if v.endswith('.npz')), lw.FILE(part))); fr = z['fr']; n0 = z['n0']; C = [str(c) for c in z['clips']]; CAM, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb')); x, y, sc, r = (CAM[j][fr] for j in range(4)); vel = np.r_[0, np.hypot(np.diff(x), np.diff(y)) * sc[1:] * 10] + np.r_[0, np.abs(np.diff(np.log(sc)))] * 5000; at = lambda m: (lambda k: f'{C[k]}:{fr[m] - int(n0[k])}')(max(0, int(np.searchsorted(n0, fr[m], 'right')) - 1)); S = []
for i, q in enumerate(co.NAMES):
    k = f'{q[2]}|{q[0]}'.replace('\n', '~')
    if 'w' + k not in z.files: continue
    up = z['u' + k] & ~z['c' + k]
    if 'plan' in sys.argv: up = np.zeros(len(fr), bool); [up.__setitem__((fr >= a_) & (fr < b_), True) for v in J['lands'].values() if v['name'] == q[2] and v['d'][0] == q[0] for a_, b_, *_ in v['on']]
    W = z['w' + k]; w = WW[i]; h = NN[i][5] * 1.2 * len(co.lines(q[2])); a, b = np.cos(r) * sc, np.sin(r) * sc; dx, dy = W[:, 0] - x, W[:, 1] - y; X, Y = 960 + a * dx - b * dy, 540 + b * dx + a * dy
    see = np.clip(np.minimum(X + w / 2, 1920) - np.maximum(X - w / 2, 0), 0, None) / w * np.clip(np.minimum(Y + h / 2, 1080) - np.maximum(Y - h / 2, 0), 0, None) / h; d = np.diff(np.r_[0, up.astype(int), 0])
    for a_, b_ in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]): S.append((i, q[2], a_, b_, X, Y, see))
L = []; M = len(fr)
for i, n, a, b, X, Y, see in S:
    for m, mid, what in ((a, min(a + 6, M - 1), 'comes'), (b, max(b - 7, 0), 'goes')):
        if m <= 1 or m >= M - 1 or see[mid] < .25 or see[a if what == 'comes' else min(b, M - 1)] <= .12: continue      # (what is out of the picture just then does not fade)
        o = [s for s in S if s[0] != i and abs((s[3] if what == 'comes' else s[2]) - m) < 16 and np.hypot(s[4][mid] - X[mid], s[5][mid] - Y[mid]) < 40]
        L.append((m, n.replace('\n', ' '), what, see[mid], vel[max(0, m - 3):m + 4].max(), X[mid], Y[mid], 'same place' if o else ''))
L.sort(); bad = [q for q in L if not q[7]]
if 'all' in sys.argv: [print(f'{at(q[0]):24s} {q[1]:24s} {q[2]:6s} {q[3] * 100:3.0f} % of it seen, camera {q[4]:4.0f}, at {q[5]:5.0f}, {q[6]:5.0f} {q[7]}') for q in L]
print('part', part, 'fades one can see:', len(bad), '| camera moving', sum(q[4] > 10 for q in bad), '| standing', sum(q[4] <= 10 for q in bad), '| one name for another in the same place', len(L) - len(bad))
