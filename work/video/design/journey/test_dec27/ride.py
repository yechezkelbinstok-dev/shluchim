# ride.py PKL CLIP: where he and a town stand in the picture along a stretch
import sys, os, numpy as np; sys.path.insert(0, os.getcwd()); import film
film.at.Atlas = lambda a: None; film.Film.plan = lambda s: None; film.FRONTS = {}; film.co.PUSH = []
c, a, b, st = sys.argv[1], *map(int, sys.argv[2:5]); F = film.Film(c); T = {t[0]: np.array(t[1:3], float) for t in F.T}
def px(p, f): t = F.cam[f, 3]; d = (p - F.ck[f]) * F.sc[f]; return np.round([960 + np.cos(t) * d[0] - np.sin(t) * d[1], 540 + np.sin(t) * d[0] + np.cos(t) * d[1]]).astype(int).tolist()
v = np.hypot(*np.diff(F.ck, axis=0).T) * F.sc[:-1] * 60; z = np.diff(np.log(F.sc)) * 6000
for f in range(a, b, st): h = np.array([np.interp(F.dist[f], F.pd, F.path[:, k]) for k in (0, 1)]); print(f, '%.2f' % F.sc[f], 'he', px(h, f), *[(n[:4], px(T[n], f)) for n in sys.argv[5:]], 'pan %.0f zoom %.0f' % (v[f], z[f]))
