# mend.py PART OLDCAMDIR [write]: after a change of the camera: every name that now comes or goes inside the picture, where under the old camera it did not (OLDCAMDIR/cams{PART}.pkl), stays at its place on the map till it is out of the picture, or reaches the next time it stands at the same place. What cannot be mended so (its next place is another one, and both are on the picture) is listed: "by hand".
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co, names_plan as NP
p = sys.argv[1]; S = NP.Part(int(p)); day = S.day; Z = dict(np.load(lw.FILE(p))); fr = Z['fr']; n0 = Z['n0']; at = lambda m: (lambda k: f"{Z['clips'][k]}:{fr[m] - int(n0[k])}")(int(np.searchsorted(n0, fr[m], 'right')) - 1)
cams = lambda d: np.stack(pickle.load(open(f'{d}/cams{p}.pkl', 'rb'))[0], 1).astype(float)[fr]; New, Old = cams('/dev/shm'), cams(sys.argv[2]); WW = pickle.load(open(f'/dev/shm/cams{p}.pkl', 'rb'))[2]; done = hand = 0
def edge(C, P, w, h): dx, dy = P[..., 0] - C[:, 0], P[..., 1] - C[:, 1]; r, s = C[:, 3], C[:, 2]; X, Y = 960 + s * (np.cos(r) * dx - np.sin(r) * dy), 540 + s * (np.sin(r) * dx + np.cos(r) * dy); return np.minimum(np.minimum(X + w / 2, 1920 - X + w / 2), np.minimum(Y + h / 2, 1080 - Y + h / 2))      # (0: just out of the picture)
for i, q in enumerate(co.NAMES):
    k = f'{q[2]}|{q[0]}'.replace('\n', '~')
    if 'w' + k not in Z: continue
    W = Z['w' + k]; up = Z['u' + k].astype(bool) & ~Z['c' + k].astype(bool); w, h = WW[i], q[5] * 1.35 * len(co.lines(q[2])); ok = (day >= q[0]) & (day < q[1])
    for turn in range(6):
        d = np.diff(np.r_[0, up.astype(int), 0]); R = list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])); did = False
        for j, (a, b) in enumerate(R):
            for way, m in ((-1, a), (1, b - 1)):
                e, eo = edge(New, W[m][None], w, h), edge(Old, W[m][None], w, h)
                if e[m] < 14 or eo[m] > 40 and abs(eo[m] - e[m]) < 1e9 and eo[max(0, min(len(fr) - 1, m + way))] > 40 and np.abs(Old[m] - New[m])[:2].max() * New[m, 2] < 2: continue
                if not 1 < m < len(fr) - 2: continue
                n = m; ee = edge(New, W, w, h)
                while 0 < n + way < len(fr) - 1 and ok[n + way] and (not up[n + way] or ee[n + way] <= 0) and e[n + way] > 0: n += way      # (another place of the same name that is out of the picture just then gives way)
                nx = n + way; same = 0 <= nx < len(fr) and up[nx] and np.hypot(*(W[nx] - W[m])) * New[nx, 2] < 3; end = not ok[nx]; free = e[nx] <= 0
                if n == m and not same: 
                    if e[m] > 40 and turn == 0 and not end: hand += 1; print(f"{q[2]!r:26s} {at(m):24s} {'comes' if way < 0 else 'goes '} {e[m]:4.0f} px in: next place is another one" )
                    continue
                if not (same or free or end):
                    if turn == 0: hand += 1; print(f"{q[2]!r:26s} {at(m):24s} {'comes' if way < 0 else 'goes '} {e[m]:4.0f} px in: by hand, meets another place at {at(nx)}")
                    continue
                s = slice(min(m, n), max(m, n) + 1); W[s] = W[m]; up[s] = True; Z['u' + k][s] = True; Z['c' + k][s] = False; done += 1; did = True; print(f"{q[2]!r:26s} {at(m):24s} {'from' if way < 0 else 'to  '} {at(n):24s} {abs(n - m) / 10:.1f} s {'joined' if same else 'to its date' if end else ''}"); break
            if did: break
        if not did: break
    Z['w' + k] = W
print('part', p, 'mended', done, 'by hand', hand)
if 'write' in sys.argv: np.savez_compressed(lw.FILE(p), **Z)
