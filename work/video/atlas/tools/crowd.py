# Two names side by side that read as one ("GERMANY Posen"): on one line, close, and no dot between them.   python3 crowd.py CODEDIR CLIPS [px]
import sys; sys.path.insert(0, sys.argv[1]); import film, numpy as np
film.at.Atlas = lambda a: None; film.FRONTS = {}; NEAR = float(sys.argv[3]) if len(sys.argv) > 3 else 24
for clip in sys.argv[2].split(','):
    F = film.Film(clip); N = len(F.date); H = {}
    for f in range(0, N, 20):
        v = F.view(f); B = []
        for i, R in F.PC.items():
            if any(a <= f < b for a, b, *_ in R):
                _, _, t, x, y, sz, ls = F.N[i]; X, Y = v(np.array([[x, y]], float))[0]; q = t.split('\n'); w = max(F.w(u, 'm', sz, ls) for u in q) - ls; h = sz * .72 + (len(q) - 1) * sz * 1.35; B.append((t.replace('\n', ' '), X - w / 2, Y - h / 2, X + w / 2, Y + h / 2, None))
        nl = len(B)
        for i, R in F.P.items():
            r = next((r for r in R if r[0] <= f < r[1]), None)
            if r is None: continue
            t = F.T[i]; X, Y = v(np.array([[t[1], t[2]]], float))[0]; b = [float(np.ravel(u)[0]) for u in F.boxes(t[0], r[3], np.array([X]), np.array([Y]))[r[2]]]; m = (b[1] + b[3]) / 2; h = F.ST[r[3].rstrip('+')][1] * .72; B.append((t[0], b[0], m - h / 2, b[2], m + h / 2, X))
        for j, a in enumerate(B):
            if a[3] < 0 or a[1] > 1920 or a[4] < 0 or a[2] > 1080: continue
            for c in B[max(j + 1, nl if j < nl else 0):] if j < nl else B[j + 1:]:
                l, r = (a, c) if a[1] + a[3] < c[1] + c[3] else (c, a); g = r[1] - l[3]; o = min(l[4], r[4]) - max(l[2], r[2])
                if g > (NEAR if j < nl else NEAR * .5) or o < .5 * min(l[4] - l[2], r[4] - r[2]): continue
                if any(d is not None and l[3] - 4 < d < r[1] + 4 for d in (l[5], r[5])): continue
                H.setdefault((l[0], r[0]), []).append((f, g))
    for (l, r), L in H.items():
        s = []
        for q in L + [(10 ** 9, 0)]:
            if s and q[0] - s[-1][0] > 40:
                if s[-1][0] - s[0][0] >= 60: print(clip, l, '|', r, s[0][0], '-', s[-1][0], f'{(s[-1][0] - s[0][0]) / 60:.1f}s', 'gap', round(min(z[1] for z in s)), flush=True)
                s = []
            s.append(q)
