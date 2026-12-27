# views3.py LOOK.pkl [SHARE]: Part 3: in every view that stands still, which countries' names are up and which are missing though their land has room for one (LOOK3=LOOK.pkl python3 part3_names.py writes it)
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, part3 as p3, part3_names as pn
fr, v, ST, _ = pickle.load(open(sys.argv[1], 'rb')); sh = float(sys.argv[2]) if len(sys.argv) > 2 else .01; P = p3.Part3(); N = {(q['o'], q['t']): q for q in P.planned()}; st = v < 8; d = np.diff(np.r_[0, st.astype(int), 0]); tot = 0
at = {k: {j: (a, c, r) for j, a, c, r in L} for k, L in ST.items()}
for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
    if b - a < 5: continue
    m = (a + b) // 2; up, no = [], []
    for k in ST:
        if m not in at[k]: continue
        s_, c, r = at[k][m]; f = int(fr[m]); q = N.get(k); on = q and any(x <= f < y for x, y, _, _ in q['on'])
        if on: up.append(k[1].replace('\n', ' '))
        elif s_ >= sh and r > 1.6: no.append(f"{k[1]}".replace('\n', ' ') + f' {s_ * 100:.0f}% c{c:.1f}'); tot += (b - a) * .3
    print(fr[a], fr[b - 1], f'{P.cam[int(fr[m])][2]:.3f}', 'UP', ', '.join(up), '| MISSING', ', '.join(no))
print('missing, name-seconds', round(tot))
