# seen.py CLIP W H "NAME@FRAME:x,y" ...: from which frame to which any of a name W px wide and H high is on the picture, when it stands on the land at x, y of the picture at FRAME; and how far apart two of them are. The same name must be gone 40 frames before it comes in elsewhere
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, film
film.at.Atlas = lambda a: None; film.co.PUSH = []; film.FRONTS = {}; film.Film.plan = lambda s: None
F = film.Film(sys.argv[1]); w, h = float(sys.argv[2]), float(sys.argv[3]); n = len(F.sc); a, b = np.cos(F.cam[:, 3]) * F.sc, np.sin(F.cam[:, 3]) * F.sc
for t in sys.argv[4:]:
    m, q = t.split('@'); f, q = q.split(':'); f = int(f); x, y = map(float, q.split(',')); r = a[f] ** 2 + b[f] ** 2; p = F.ck[f] + np.array([(a[f] * (x - 960) + b[f] * (y - 540)) / r, (-b[f] * (x - 960) + a[f] * (y - 540)) / r]); d = p - F.ck[:n]
    X, Y = 960 + a * d[:, 0] - b * d[:, 1], 540 + b * d[:, 0] + a * d[:, 1]; on = (X > -w / 2) & (X < 1920 + w / 2) & (Y > -h / 2) & (Y < 1080 + h / 2); e = np.diff(np.r_[0, on.astype(int), 0]); print(f'{m:6s}', ' '.join(f'{i}-{j}' + (f' (in {X[i]:.0f},{Y[i]:.0f} out {X[j - 1]:.0f},{Y[j - 1]:.0f})' if j - i > 1 else '') for i, j in zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0])))
