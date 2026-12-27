# place.py PART "NAME|YEAR@clip:A-clip:B@clip:F=x,y" ... : the name stands from A to B (looks) at the one place on the land that is at x,y (px) in the view at F, and is up; "...@clip:A-clip:B=off": it is not up; "...@clip:A-clip:B@clip:F=same": at the place where it stands at F. Writes names_plan/ways{PART}.npz.
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw
p = sys.argv[1]; Z = dict(np.load(lw.FILE(p))); fr = Z['fr']; n0 = Z['n0']; cl = [str(c) for c in Z['clips']]; C = np.stack(pickle.load(open(f'/dev/shm/cams{p}.pkl', 'rb'))[0], 1).astype(float)[fr]
def look(t): c, f = t.split(':'); return int(np.searchsorted(fr, int(n0[cl.index(c)]) + int(f)))
import film, countries as co; day = None
def days():
    global day
    if day is None: import names_plan as NP; day = NP.Part(int(p)).day
    return day
for t in sys.argv[2:]:
    q = t.split('@')
    if q[0] == '*':      # (every name as it stands, or does not stand, at that look, within its own dates)
        a, b = (look(v) for v in q[1].split('-')); m = look(q[2].split('=')[0]); d = days()
        for n in co.NAMES:
            k = f'{n[2]}|{n[0]}'.replace('\n', '~')
            if 'w' + k not in Z or not n[0] <= d[m] < n[1]: continue
            r_ = np.arange(a, b + 1); r_ = r_[(d[a:b + 1] >= n[0]) & (d[a:b + 1] < n[1])]; Z['w' + k][r_] = Z['w' + k][m]; Z['u' + k][r_] = Z['u' + k][m]; Z['c' + k][r_] = Z['c' + k][m]
        print('ok', t); continue
    k = next(z[1:] for z in Z if z[0] == 'w' and z[1:].startswith(q[0].replace(' ', ' '))); off = q[1].endswith('=off'); a, b = (look(v) for v in q[1].replace('=off', '').split('-')); W, U, X = Z['w' + k], Z['u' + k].astype(bool), Z['c' + k].astype(bool)
    if off: U[a:b + 1] = False
    else:
        at, v = q[2].split('='); m = look(at); cx, cy, s, r = C[m]
        if v == 'same': P = W[m].copy()
        else: x, y = map(float, v.split(',')); x, y = (x - 960) / s, (y - 540) / s; P = np.array((cx + np.cos(r) * x + np.sin(r) * y, cy - np.sin(r) * x + np.cos(r) * y))
        W[a:b + 1] = P; U[a:b + 1] = True; X[a:b + 1] = False
    Z['w' + k], Z['u' + k], Z['c' + k] = W, U, X; print('ok', t)
np.savez_compressed(lw.FILE(p), **Z)
