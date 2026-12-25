# p3calm.py [FILE.npz] [all]: calmness.py for Part 3 (names_plan/part3.npz): slides over the land, comings and goings in the middle of the picture
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, part3 as p3, part3_names as pn
P = p3.Part3(); z = np.load(next((v for v in sys.argv[1:] if v.endswith('.npz')), pn.FILE)); fr = z['fr']; cam = np.array([P.cam[f] for f in fr], float); x, y, sc = cam.T; vel = np.r_[0, np.hypot(np.hypot(np.diff(x), np.diff(y)) * sc[1:] * 10, np.abs(np.diff(np.log(sc))) * 5000)]; L = []; t = [0, 0., 0, 0, 0.]
sp = lambda b: (lambda e: list(zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0])))(np.diff(np.r_[0, b.astype(int), 0]))
for k in z.files:
    if k[0] != 'w': continue
    k = k[1:]; W = z['w' + k]; up = z['u' + k]; o, n = k.split('|'); rm = z['r' + k].max(); s = np.array([float(pn.size(o, rm, c)) for c in sc]); w1, h1 = z['h' + k]; w = w1 * s; h = s * 1.4; X, Y = 960 + (W[:, 0] - x) * sc, 540 + (W[:, 1] - y) * sc; e = np.minimum(np.minimum(X - w / 2, 1920 - X - w / 2), np.minimum(Y - h / 2, 1080 - Y - h / 2)); see = up & (e > -h); t[4] += see.sum() / 10
    g = np.r_[0, np.hypot(*np.diff(W, axis=0).T) * sc[1:]] * 10 * see; g[g > 600] = 0
    for a, b in sp(np.convolve(g > 5, np.ones(15), 'same') > 0):
        d = g[a:b].sum() / 10
        if d > 12: t[0] += 1; t[1] += d; L.append((a, f'slides {d:5.0f} px in {(b - a) / 10 - 1.4:4.1f} s, at most {g[a:b].max():4.0f} px/s, camera {vel[a:b].max():4.0f}', n))
    for a, b in sp(up):
        for m, what in ((a, 'comes'), (b - 1, 'goes')):
            if 1 < m < len(fr) - 2 and e[m] > 60: v = vel[max(0, m - 3):m + 4].max(); q = v < 40; t[2 + (not q)] += 1; L.append((m, f'{what} {"STANDING" if q else "moving"}, {e[m]:4.0f} px from its edge, camera {v:4.0f}', n))
if 'all' in sys.argv: [print(f'{fr[m]:6d} {n:24s} {v}') for m, v, n in sorted(L)]
print('part 3 slides', t[0], round(t[1]), 'px | come or go inside, camera standing', t[2], 'moving', t[3], '| up', round(t[4]), 's')
