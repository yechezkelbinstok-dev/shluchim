# slip.py PART [write]: where a country's name goes from one place of its land to the next while one of the two is on the picture (shoot.py finds them; it happens when the camera has changed since the ways were made), the change is put at a look where neither place is on the picture, so that the name goes out at the edge and comes in at the edge
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co
p = sys.argv[1]; Z = dict(np.load(lw.FILE(p))); cc, NN, WW = pickle.load(open(f'/dev/shm/cams{p}.pkl', 'rb')); C = np.stack(cc, 1).astype(float)[Z['fr']]; r, s = C[:, 3], C[:, 2]; n0 = Z['n0']; at = lambda f: (lambda k: f"{Z['clips'][k]}:{f - int(n0[k])}")(int(np.searchsorted(n0, f, 'right')) - 1)
size = {f'{q[2]}|{q[0]}'.replace('\n', '~'): (WW[i], q[5] * 1.35 * len(co.lines(q[2]))) for i, q in enumerate(co.NAMES)}
def see(k, P): dx, dy = P[0] - C[:, 0], P[1] - C[:, 1]; w, h = size[k]; X, Y = 960 + s * (np.cos(r) * dx - np.sin(r) * dy), 540 + s * (np.sin(r) * dx + np.cos(r) * dy); return (np.abs(X - 960) < 960 + w / 2 + 6) & (np.abs(Y - 540) < 540 + h / 2 + 6)
n = 0
for key in [k[1:] for k in Z if k[0] == 'w']:
    if key not in size: continue
    W = Z['w' + key]; U = Z['u' + key].astype(bool)
    for j in np.nonzero((np.hypot(*np.diff(W, axis=0).T) * s[1:] > 24) & U[1:] & U[:-1])[0] + 1:
        A, B = W[j - 1].copy(), W[j].copy(); a, b = see(key, A), see(key, B)
        if not (a[j - 1] or a[j] or b[j] or b[j - 1]): continue
        best = None
        for d in range(1, 120):      # (looks, a tenth of a second each)
            for k in (j - d, j + d):
                if not 1 < k < len(W) - 1 or best is not None: continue
                lo, hi = min(j, k), max(j, k); same = np.hypot(*(W[lo:hi] - (A if k < j else B)).T).max() * s[j] < 3
                if same and not a[k - 1:k + 1].any() and not b[k - 1:k + 1].any() and not (a[k:j].any() if k < j else b[j:k].any()): best = k
            if best: break
        n += 1; print(f"{key.split('|')[0]:24s} {at(int(Z['fr'][j])):24s} seen before {a[j-1]} after {b[j]} ->", at(int(Z['fr'][best])) if best else 'no such look')
        if best: W[min(j, best):max(j, best)] = B if best < j else A
    Z['w' + key] = W
if 'write' in sys.argv: np.savez_compressed(lw.FILE(p), **Z)
print('part', p, n)
