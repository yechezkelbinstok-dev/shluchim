# shoot.py PART: names that shoot across the picture or jump in it, measured on what the film really draws (film.py's own places, every frame, and the plan of names_plan/partN.json): the name moves over its land by more than LEAST px from one frame to the next while any of it is on the picture
import sys, os, pickle, json, types; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np
part = sys.argv[1]; LEAST = float(sys.argv[2]) if len(sys.argv) > 2 else 2.; H = os.path.dirname(os.path.abspath(__file__)) + '/../../names_plan/'; n = 0
def look(k, at, f, q, C, w, h, up):
    global n
    dx, dy = (q - C[:, :2]).T; r, s = C[:, 3], C[:, 2]; X, Y = 960 + s * (np.cos(r) * dx - np.sin(r) * dy), 540 + s * (np.sin(r) * dx + np.cos(r) * dy); see = up & (X > -w / 2) & (X < 1920 + w / 2) & (Y > -h / 2) & (Y < 1080 + h / 2); g = np.r_[0, np.hypot(*np.diff(q, axis=0).T)] * s; g[g < LEAST] = 0; bad = (g > 0) & see & np.r_[False, see[:-1]] | (np.r_[False, (np.hypot(*np.diff(q, axis=0).T) * s[1:] > LEAST)] & (see | np.r_[False, see[:-1]])); i = np.nonzero(bad)[0]
    for m in (np.split(i, np.nonzero(np.diff(i) > 8)[0] + 1) if len(i) else ()): n += 1; print(f'{k:28s} {at(f[m[0]]):24s} {len(m)} frames, {g[m].sum():6.0f} px: ({X[m[0] - 1]:.0f},{Y[m[0] - 1]:.0f}) -> ({X[m[-1]]:.0f},{Y[m[-1]]:.0f}), name {w:.0f} wide')
if part == '3':
    import part3 as p3, part3_names as pn; P = p3.Part3(); C = np.array([list(P.cam[f][:3]) + [0.] for f in range(P.n)], float); f = np.arange(P.n)
    for q in P.planned():
        up = np.zeros(P.n, bool); [up.__setitem__(slice(max(0, a), max(0, b)), True) for a, b, *_ in q['on']]; w = np.stack([np.interp(f, q['fr'], q['w'][:, j]) for j in (0, 1)], 1); z = float(np.max(q['room'])); look(f"{q['o']}|{q['t']}".replace('\n', ' '), str, f, w, C, 120, 30, up)
else:
    import landways as lw, countries as co; cc, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb')); C = np.stack(cc, 1).astype(float); Z = np.load(H + f'ways{part}.npz'); J = json.load(open(H + f'part{part}.json')); n0 = Z['n0']; cl = [str(q) for q in Z['clips']]; at = lambda f: (lambda k: f'{cl[k]}:{f - int(n0[k])}')(int(np.searchsorted(n0, f, 'right')) - 1); M = {}
    for k, c in enumerate(cl):
        a, b = int(n0[k]), int(n0[k + 1])
        for i, p in lw.moving(types.SimpleNamespace(clip=c, date=range(b - a), sc=C[a:b, 2])).items(): M.setdefault(i, np.full((int(n0[-1]), 2), np.nan))[a:b] = p
    f = np.arange(int(n0[-1]))
    for i, v in J['lands'].items():
        i = int(i)
        if i not in M: continue
        up = np.zeros(len(f), bool); [up.__setitem__(slice(max(0, a), max(0, b)), True) for a, b, *_ in v['on']]; look(v['name'].replace('\n', ' '), at, f, M[i], C, WW[i], NN[i][5] * 1.35 * len(co.lines(v['name'])), up)
print('part', part, n)
