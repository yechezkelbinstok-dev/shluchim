# capcross3.py OWN3.pkl [SECONDS .4]: Part 3: every time a country's name lies in the letters of a caption or under the date
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, part3 as p3
fr, R = pickle.load(open(sys.argv[1], 'rb')); least = float(sys.argv[2]) if len(sys.argv) > 2 else .4; P = p3.Part3(); N = P.planned(); cam = np.array([P.cam[f][:3] for f in range(P.n)], float); Z = {}
for r in R:
    for k, (own, mid, w, h) in r.items(): Z.setdefault(k, (w, h))
F = np.arange(0, P.n, 6); L = []
for q in N:
    w, h = Z.get((q['o'], q['t']), (150, 24)); up = np.zeros(len(F), bool)
    for a, b, *_ in q['on']: up |= (F >= a) & (F < b)
    if not up.any(): continue
    x = 960 + (np.interp(F, q['fr'], q['w'][:, 0]) - cam[F, 0]) * cam[F, 2]; y = 540 + (np.interp(F, q['fr'], q['w'][:, 1]) - cam[F, 1]) * cam[F, 2]
    for c in P.caps:
        W, l = P.cap_lines(c); m = up & (F >= c['f0'] + 6) & (F < c['f1'] - 6); t = 1016 - (len(l) - 1) * 56 - 30; dx = np.minimum(x + w / 2, 960 + W / 2) - np.maximum(x - w / 2, 960 - W / 2); dy = np.minimum(y + h / 2 - 3, 1026) - np.maximum(y - h / 2 + 3, t); hit = m & (dx > 3) & (dy > 2)
        if hit.sum() * .1 >= least: j = np.nonzero(hit)[0]; k = j[len(j) // 2]; L.append((hit.sum() * .1, q['t'].replace('\n', ' '), int(F[j[0]]), int(F[j[-1]]), round(x[k]), round(y[k]), round(dx[k]), round(dy[k]), 'whole under' if dx[k] >= w - 2 else 'CUT', c['text'][:50]))
    dw = np.array([max(p3.fm.width(P.DS[f][0], 'h', 64), p3.fm.width(P.DS[f][1], 'r', 30)) for f in F]) if hasattr(p3.fm, 'width') else 330.
    dx = np.minimum(x + w / 2, 64 + dw) - np.maximum(x - w / 2, 64); dy = np.minimum(y + h / 2, 158) - np.maximum(y - h / 2, 58); hit = up & (dx > 3) & (dy > 3)
    if hit.sum() * .1 >= least: j = np.nonzero(hit)[0]; k = j[len(j) // 2]; L.append((hit.sum() * .1, q['t'].replace('\n', ' '), int(F[j[0]]), int(F[j[-1]]), round(x[k]), round(y[k]), round(dx[k]), round(dy[k]), 'DATE', ''))
for l in sorted(L, reverse=True): print(f'{l[0]:5.1f} s', *l[1:])
print(len(L), 'times', round(sum(l[0] for l in L)), 's')
