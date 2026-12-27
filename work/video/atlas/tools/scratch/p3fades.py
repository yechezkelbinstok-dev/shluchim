# p3fades.py: Part 3: every time a country's name fades in or out where one can see it (note 285), and every slide over the land
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, part3 as p3, part3_names as pn
P = p3.Part3(); N = P.planned(); cam = np.array([P.cam[f] for f in range(P.n)]); L = []; day = lambda f: str(np.datetime64('1970-01-01') + int(P.t[f])); W = []; up = 0; grow = []
for q in N:
    for a, b, x, y in q['on']:
        up += (min(b, P.n) - max(a, 0)) / 60
        for f, z, what in ((a, x, 'comes'), (b, y, 'goes')):
            if z == 2: grow.append((f, q['t'].replace('\n', ' '), what)); continue
            if z and 0 < f < P.n: g = min(P.n - 1, max(0, f + (20 if what == 'comes' else -20))); c = cam[g]; p = [np.interp(g, q['fr'], q['w'][:, j]) for j in (0, 1)]; v = np.hypot(*(cam[min(P.n - 1, g + 6)][:2] - cam[g - 6][:2])) * c[2] / 12 * 60 + abs(np.log(cam[min(P.n - 1, g + 6)][2] / cam[g - 6][2])) / 12 * 60 * 500; L.append((f, q['t'].replace('\n', ' '), what, round(960 + (p[0] - c[0]) * c[2]), round(540 + (p[1] - c[1]) * c[2]), round(float(v)), day(f)))
        m = np.nonzero((q['fr'] >= a) & (q['fr'] < b))[0]; d = np.hypot(*np.diff(q['w'][m], axis=0).T) * cam[np.minimum(q['fr'][m][1:], P.n - 1), 2] if len(m) > 1 else np.zeros(1); d[d > 60] = 0
        if d.sum() > 12: W.append((int(q['fr'][m[int(np.argmax(d))]]), q['t'].replace('\n', ' '), round(float(d.sum()))))
for l in sorted(L): print(*l)
print('grow with the zoom', len(grow)); print('slides', sorted(W)); print('part 3 fades one can see', len(L), 'camera moving', sum(l[5] > 10 for l in L), '| up', round(up), 's')
