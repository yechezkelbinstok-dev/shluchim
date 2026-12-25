# unnamed.py CODEDIR PART [SHARE]: every stretch of the finished plan in which a land fills more than SHARE of the picture and has no name on it, whatever the reason.
# It asks the map as it is drawn (states, armies), not landways' own list of whose land is whose: RUSSIAN EMPIRE was off for 7 s in 1916-17 because that list was wrong, and the measuring used the same list.
import sys, os; C = sys.argv[1]; sys.path.insert(0, C); os.environ['NOWAYS'] = '1'
import json, collections, numpy as np, cv2, names_plan as NP, landways as lw, countries as co, warnames, civil, film
p = int(sys.argv[2]); SH = float((sys.argv[3:] or [.12])[0]); W0 = dict(film.FRONTS); S = NP.Part(p); L = lw.Land(S); Q = lw.Q; z = np.load(f'{C}/names_plan/ways{p}.npz'); J = json.load(open(f'{C}/names_plan/part{p}.json')); mv = [warnames.moving(F) for F in S.F]; run = {}; out = []
CI = [civil.Front(np.asarray(F.date, float), F.clip) if F.area == 'east' else None for F in S.F]
for m in range(0, len(S.fr), 10):
    f = int(S.fr[m]); ci = int(S.ci[m]); F = S.F[ci]; lf = f - int(S.n0[ci]); day = S.day[m]; k = L.lod(S.sc[f]); M = L.mat(m); dry = L.fill(L.near('land', m), M) & (1 - L.fill(L.near('lakes', m, 200.), M)); I = np.zeros(dry.shape, np.uint8); N = {}
    def id_(n): return N.setdefault(n, len(N) + 1)
    for n, g in L.states(day, k) or []: I[L.fill(g, M) > 0] = id_(lw.whose(n, day))
    G = CI[ci]
    if G is not None and G.W is not None and civil.A0 <= G.t[lf] < civil.Z0:
        for _, pa, w, *_ in G.at(lf): I[(L.path(pa, m) & L.border(G, w, m)) > 0] = id_({'Red': 'Soviet', 'Old': 'Russian Empire', 'Galicia': 'Russian Empire'}.get(w.split()[0], w.split()[0]))
    I *= dry; has = set()
    for i, q in J['lands'].items():
        if not any(a - 20 <= f < b + 20 for a, b, *_ in q['on']): continue
        c = co.NAMES[int(i)]; w = f'w{c[2]}|{c[0]}'.replace('\n', '~'); xy = z[w][m] if w in z.files else mv[ci][int(i)][lf] if int(i) in mv[ci] else np.ravel(lw.pc.ll2(*c[3:5], F.area)); x, y = M[:, :2] @ np.asarray(xy, float) + M[:, 2]; x, y = int(round(x)), int(round(y))
        for dx in (-12, 0, 12):
            if 0 <= y < I.shape[0] and 0 <= x + dx < I.shape[1]: has.add(int(I[y, x + dx]))
    now = {}
    for n, j in N.items():
        a = float((I == j).sum()) / I.size
        if a > SH and j not in has: now[n] = a
    for n, a in now.items(): r = run.setdefault(n, [f, f, a]); r[1] = f; r[2] = max(r[2], a)
    for n in list(run):
        if n not in now: out.append((n, *run.pop(n)))
out += [(n, *r) for n, r in run.items()]; at = lambda f: next(f'{S.F[c].clip}:{f - int(S.n0[c])}' for c in range(len(S.F) - 1, -1, -1) if f >= int(S.n0[c])); day = lambda f: S.day[int(np.searchsorted(S.fr, f))]
for n, a, b, s in sorted(out, key=lambda r: r[1] - r[2]):
    if b - a >= 60: print(f'{(b - a) / 60:5.1f} s  {n:24s} {at(a):26s} to {at(b):26s} {day(a)} to {day(b)}  up to {s * 100:.0f}% of the picture')
print('CHECKED')
