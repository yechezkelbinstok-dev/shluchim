# views.py PART LOOKS.pkl WAYS.npz [SHARE]: every view in which the camera stands (a second and more): each land that fills SHARE of the picture or more, where its name stands, and where the middle of what one sees of it is; '!' no name, '~' near the picture's edge
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP, countries as co, landways as lw
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); z = np.load(sys.argv[3]); sh = float(sys.argv[4]) if len(sys.argv) > 4 else .1; S = NP.Part(part); vel = np.hypot(S.pan, np.abs(S.zoom) * 500); K = np.arange(0, S.M, lw.EACH); n0 = [int(v) for v in S.n0]
st = vel[K] < 4; d = np.diff(np.r_[0, st.astype(int), 0]); tot = 0
for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
    if (e - s) * lw.EACH < 10: continue
    cut = [s] + [k for k in range(s + 1, e) if any(n0[j] == S.fr[K[k]] // 1 for j in range(len(n0)))] + [e]
    for a, b in zip(cut, cut[1:]):
        k = (a + b) // 2; m = K[k]; q = S.fr[m]; j = int(np.searchsorted(n0, q, 'right')) - 1; o = []
        for i, r in R[k].items():
            own = r[1] / 255.; f = own.mean()
            if f < sh: continue
            n = co.NAMES[i][2].replace('\n', ' '); key = f'{co.NAMES[i][2]}|{co.NAMES[i][0]}'.replace('\n', '~'); yy, xx = np.nonzero(own > .4); c = (xx.mean() * 20 + 10, yy.mean() * 20 + 10) if len(xx) else (0, 0); up = np.mean([bool(z['u' + key][K[t]] and not z['c' + key][K[t]]) for t in range(a, b)]) if 'u' + key in z.files else 0
            if up > .5:
                t = [t for t in range(a, b) if z['u' + key][K[t]]][-1]; mm = K[t]; qq = S.fr[mm]; A, B = np.cos(S.rot[qq]) * S.sc[qq], np.sin(S.rot[qq]) * S.sc[qq]; g = z['w' + key][mm] - S.ck[qq]; x, y = 960 + A * g[0] - B * g[1], 540 + B * g[0] + A * g[1]; mark = '~' if min(x - 60, 1860 - x, y - 90, 1000 - y) < 40 else ''; o.append(f'{mark}{n} {f:.0%} ({x:.0f},{y:.0f}) mid({c[0]:.0f},{c[1]:.0f})')
            else: o.append(f'!!{n} {f:.0%} mid({c[0]:.0f},{c[1]:.0f})'); tot += (b - a) * lw.EACH / 10
        f0 = int(S.fr[K[a]]) - n0[j]; f1 = int(S.fr[K[b - 1]]) - n0[j]; print(f'{S.clips[j]} {f0}-{f1} {(b - a) * lw.EACH / 10:.0f}s |', ' | '.join(o))
print('without', round(tot))
