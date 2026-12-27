# cams.py PART: writes /dev/shm/cams{PART}.pkl, the camera of every frame of the part ([cx, cy, scale, turn], NAMES, the names' widths), which shoot.py, halfcut.py, capcross.py and the others read. Run again whenever the camera has changed.
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, film, countries as co, landways as lw
film.at.Atlas = lambda a: None; film.co.PUSH = []; film.FRONTS = {}; film.Film.plan = lambda s: None
p = sys.argv[1]; Fs = [film.Film(str(c)) for c in np.load(lw.FILE(p))['clips']]; F0 = Fs[0]
pickle.dump(([np.concatenate([F.cam[:, j] if j == 3 else F.ck[:, j] if j < 2 else F.sc for F in Fs]) for j in range(4)], F0.N, [max(F0.w(v, 'm', q[5], q[6]) for v in co.lines(q[2])) for q in F0.N]), open(f'/dev/shm/cams{p}.pkl', 'wb')); print('cams', p, sum(len(F.sc) for F in Fs))
