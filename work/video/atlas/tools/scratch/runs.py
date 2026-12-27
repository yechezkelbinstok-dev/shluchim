# runs.py PART "NAME|YEAR@clip:A-B@clip:F,F,F" ...: the runs of a name between two frames (from, to, and where it stands at the begin and end of each), and where its places would be in the views F
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw
p = sys.argv[1]; Z = np.load(lw.FILE(p)); fr = Z['fr']; n0 = Z['n0']; cl = [str(c) for c in Z['clips']]; C = np.stack(pickle.load(open(f'/dev/shm/cams{p}.pkl', 'rb'))[0], 1).astype(float)[fr]
def px(P, m): cx, cy, s, r = C[m]; dx, dy = P - (cx, cy); return f'({960 + s * (np.cos(r) * dx - np.sin(r) * dy):.0f},{540 + s * (np.sin(r) * dx + np.cos(r) * dy):.0f})'
for t in sys.argv[2:]:
    q = t.split('@'); c, r = q[1].split(':'); a, b = (int(np.searchsorted(fr, n0[cl.index(c)] + int(v))) for v in r.split('-')); F = [int(v) for v in q[2].split(':')[1].split(',')] if len(q) > 2 else []; M = [int(np.searchsorted(fr, n0[cl.index(c)] + v)) for v in F]
    for k in [z[1:] for z in Z if z[0] == 'w' and z[1:].startswith(q[0])]:
        W, U = Z['w' + k], Z['u' + k].astype(bool) & ~Z['c' + k].astype(bool); print('==', k, q[1]); i = a
        while i <= b:
            if not U[i]: i += 1; continue
            j = i
            while j < b and U[j + 1] and np.hypot(*(W[j + 1] - W[i])) * C[j, 2] < 4: j += 1
            f = lambda m: int(fr[m] - n0[cl.index(c)]); print(f'   {f(i)}-{f(j)}: {px(W[i], i)} to {px(W[i], j)}', ' '.join(f'@{v}{px(W[i], m)}' for v, m in zip(F, M))); i = j + 1
