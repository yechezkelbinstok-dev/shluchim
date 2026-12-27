# regret.py PART FILE [N]: where a country's name stands beside the best place there is at that moment (after REGRET=FILE python3 landways.py PART): the longest and worst while the camera stands or goes slowly
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, countries as co, names_plan as NP
R = pickle.load(open(sys.argv[2], 'rb')); S = NP.Part(int(sys.argv[1])); P = []; tot = np.zeros(3)
for i, (K, v, c, m, at, best, on, nd) in R.items():
    d = np.where(on, c - m, 2.5 * nd); d = np.where(v < 25, d, 0); q = d > .7; tot += np.array([(v < 25).sum(), (q & on).sum(), (q & ~on).sum()]) * 6 / 60
    z = np.diff(np.r_[0, q.astype(int), 0])
    for a, b in zip(np.nonzero(z == 1)[0], np.nonzero(z == -1)[0]):
        j = a + int(np.argmax(d[a:b])); m_ = K[j]; f = int(S.fr[m_]); k = int(S.ci[m_]); t = (b - a) * .1
        if t > .9: P.append((d[a:b].sum() * .1, f'{t:6.1f} s  {co.NAMES[i][2]!r:26} {S.F[k].clip}:{f - int(S.n0[k])}  ' + (f'costs {c[j]:.1f}, best {m[j]:.1f}: at {at[j][0]:.0f},{at[j][1]:.0f}, better {best[j][0]:.0f},{best[j][1]:.0f}' if on[j] else f'NOT THERE, could be at {best[j][0]:.0f},{best[j][1]:.0f} (wanted {nd[j]:.1f})')))
print('part', sys.argv[1], 'standing names', round(tot[0]), 's | clearly not at the best place', round(tot[1]), 's | missing', round(tot[2]), 's')
for _, t in sorted(P, reverse=True)[:int(sys.argv[3]) if len(sys.argv) > 3 else 40]: print(' ', t)
