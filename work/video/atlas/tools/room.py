# Room for the countries' names: where the camera stands still, the smallest shift of it (and, if that is not enough, a view a hair wider) that keeps every
# country's name off the picture's edge. (The owner, note 44: never United States in the corner; the same was so of other names.)
#   room.py CODEDIR OUT.json CLIPS       adds to what OUT.json has; film.py reads it as room.json and moves with the camera's own moves
import sys, json, os; sys.path.insert(0, sys.argv[1]); import film, numpy as np
film.at.Atlas = lambda a: None; film.FRONTS = {}; MX, MY = 72, 60
out = json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
def holds(F):
    """the stretches where the camera stands: [(from, to)]"""
    v = np.r_[0, np.hypot(*np.diff(F.ck, axis=0).T) * F.sc[1:] + np.abs(np.diff(np.log(F.sc))) * 960]; q = np.r_[0, (v < .25).astype(int), 0]; d = np.diff(q)
    return [(int(a), int(b) - 1) for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]) if b - a >= 40]
def boxes(F, a, b):
    """each country's name that is up for a while between two frames: its box on the picture as [centre x, y, half width, half height]"""
    o = {}
    for i, R in F.PC.items():
        for r in R:
            t = min(b, r[1]) - max(a, r[0])
            if t < 30: continue
            f = (max(a, r[0]) + min(b, r[1])) // 2; _, _, t, x, y, sz, ls = F.N[i][:7]; al = F.N[i][7] if len(F.N[i]) > 7 else 'c'; X, Y = F.view(f)(np.array([[x, y]], float))[0]; q = t.split('\n'); w = max(F.w(u, 'm', sz, ls) for u in q) / 2; X += {'l': w, 'r': -w}.get(al, 0); h = (sz * .8 + (len(q) - 1) * sz * 1.35) / 2
            if -w < X < 1920 + w and -h < Y < 1080 + h: o[i] = (t.replace('\n', ' '), float(X), float(Y), w, h)
    return o
def solve(B):
    for k in np.arange(1, .859, -.01):
        lx = max([MX + w - (960 + k * (x - 960)) for _, x, y, w, h in B] + [-1e9]); hx = min([1920 - MX - w - (960 + k * (x - 960)) for _, x, y, w, h in B] + [1e9])
        ly = max([MY + h - (540 + k * (y - 540)) for _, x, y, w, h in B] + [-1e9]); hy = min([1080 - MY - h - (540 + k * (y - 540)) for _, x, y, w, h in B] + [1e9])
        if lx <= hx and ly <= hy: return float(np.clip(0, lx, hx)), float(np.clip(0, ly, hy)), float(k)
    return None
if __name__ == '__main__':
    for clip in sys.argv[3].split(','):
        F = film.Film(clip); H = holds(F); old = {(a, b): v for a, b, *v in out.get(clip, [])}; G = []
        for a, b in H:                                                 # (the same view again: the same place for the camera)
            m = (a + b) // 2; g = next((g for g in G if np.hypot(*(F.ck[g[0]] - F.ck[m])) * F.sc[m] < 6 and abs(np.log(F.sc[g[0]] / F.sc[m])) < .008), None)
            if g: g[1].append((a, b))
            else: G.append([m, [(a, b)]])
        R = []
        for m, L in G:
            B = {}
            for a, b in L: B.update(boxes(F, a, b))
            z = solve(list(B.values()))
            if z is None: print(clip, L, 'NO ROOM', B); z = (0, 0, 1.)
            if z != (0, 0, 1.): print(clip, L, F.DS[m][1], 'shift', round(z[0]), round(z[1]), 'wider', round(1 / z[2], 2), [(n, round(min(x - w, 1920 - x - w, y - h, 1080 - y - h))) for n, x, y, w, h in B.values() if min(x - w - MX, 1920 - MX - x - w, y - h - MY, 1080 - MY - y - h) < 0], flush=True)
            R += [[a, b, *(round(v, 4) for v in z)] for a, b in L]
        out[clip] = sorted(R); json.dump(out, open(sys.argv[2], 'w'))
