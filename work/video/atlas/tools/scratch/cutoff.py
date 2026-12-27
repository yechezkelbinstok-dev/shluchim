# cutoff.py PART WAYS.npz: country names that the edge of the picture cuts while the camera stands (or that touch it: less than 8 px), with the seconds
import sys, os; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP, countries as co
part = int(sys.argv[1]); z = np.load(sys.argv[2]); S = NP.Part(part); n0 = [int(v) for v in S.n0]; vel = np.hypot(S.pan, np.abs(S.zoom) * 500); fr = z['fr']; at = lambda f: (lambda h: f'{S.clips[h]}:{int(f) - n0[h]}')(int(np.searchsorted(n0, f, 'right')) - 1); A, B, ck = np.cos(S.rot[fr]) * S.sc[fr], np.sin(S.rot[fr]) * S.sc[fr], S.ck[fr]; still = np.array([vel[min(int(np.searchsorted(S.fr, f)), len(vel) - 1)] < 4 for f in fr]); T = []
for q in co.NAMES:
    k = f'{q[2]}|{q[0]}'.replace('\n', '~')
    if 'u' + k not in z.files: continue
    L = (q[7] if len(q) > 7 else q[2]).split('\n'); w = max(S.F[0].w(l, 'm', q[5], q[6]) for l in L) / 2; h = len(L) * q[5] * 1.2 / 2 - q[5] * .2; d = z['w' + k] - ck; x, y = 960 + A * d[:, 0] - B * d[:, 1], 540 + B * d[:, 0] + A * d[:, 1]
    if len(q) > 7: x = x + w - S.F[0].w(q[2], 'm', q[5], q[6]) / 2
    cut = z['u' + k].astype(bool) & still & (x + w > 0) & (x - w < 1920) & (y + h > 0) & (y - h < 1080) & ((x - w < 8) | (x + w > 1912) | (y - h < 6) | (y + h > 1074)); e = np.diff(np.r_[0, cut.astype(int), 0])
    for i, j in zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0]):
        if j - i >= 6: T.append((j - i, f'{(j - i) * .1:5.1f}s {k:<34} {at(fr[i])} to {at(fr[j - 1])}: ({x[i]:.0f},{y[i]:.0f}) half width {w:.0f}'))
for _, t in sorted(T, reverse=True): print(t)
