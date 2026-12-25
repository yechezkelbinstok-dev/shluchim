# whygone.py PART: where the plan of the names (names_plan/partN.json) takes a country's name away inside the picture though its way (waysN.npz) goes on: with whom it would have met there
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, json, names_plan as NP, landways as lw
part = int(sys.argv[1]); S = NP.Part(part); J = json.load(open(f'{lw.HERE}/names_plan/part{part}.json')); fr = S.fr; I = S.items
def up(v): u = np.zeros(S.M, bool); [u.__setitem__((fr >= a) & (fr < b), True) for a, b, *_ in v['on']]; return u
U = {}
for j, q in enumerate(I):
    v = J['lands'].get(str(q['i'])) if q['land'] else J['towns'].get(q['name']); U[j] = (up(v), 0 if q['land'] else v['side']) if v else (np.zeros(S.M, bool), 0)
def box(j, m): q = I[j]; b = q['B'][q['bi'][m], U[j][1]]; return q['X'][m] + b[0], q['Y'][m] + b[1], q['X'][m] + b[2], q['Y'][m] + b[3]
hit = lambda p, q, g=4: p[0] - g < q[2] and q[0] - g < p[2] and p[1] - g < q[3] and q[1] - g < p[3]
for j, q in enumerate(I):
    if not q['land']: continue
    miss = q['ok'] & q['on'] & ~U[j][0]; d = np.diff(np.r_[0, miss.astype(int), 0]); vis = lambda m: (lambda b: b[0] < 1900 and b[2] > 20 and b[1] < 1070 and b[3] > 10)(box(j, m))
    for a, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
        ms = [m for m in range(a, e) if vis(m)]
        if len(ms) < 6: continue
        w = {}
        for m in ms:
            b = box(j, m); t = S.title[m]; c = S.cap[m]
            if hit(b, t, 6): w['date'] = w.get('date', 0) + 1
            if c[0] > -1e5 and hit(b, c, 6): w['caption'] = w.get('caption', 0) + 1
            for k in range(len(I)):
                if k != j and U[k][0][m] and hit(b, box(k, m)): w[I[k]['name']] = w.get(I[k]['name'], 0) + 1
        k = int(S.ci[ms[0]]); print(f"{S.F[k].clip}:{fr[ms[0]] - int(S.n0[k])}", q['name'].replace('\n', ' '), f'{len(ms) / 10:.1f} s', 'edge' if min(box(j, ms[0])[0], 1920 - box(j, ms[0])[2], box(j, ms[0])[1], 1080 - box(j, ms[0])[3]) < 60 else '', dict(sorted(w.items(), key=lambda v: -v[1])[:4]))
