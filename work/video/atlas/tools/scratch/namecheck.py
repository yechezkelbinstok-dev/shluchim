# namecheck.py PART LOOKS.pkl WAYS.npz: every view in which the camera stands, every country however small (note 289): MISSING: no name though one sees most of the land, or a lot of it; OFF: how far the name is from the middle of what one sees of it, in px and in shares of how far the land reaches; worst (seconds x how bad) first
import sys, os, pickle, collections; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP, countries as co, landways as lw
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); z = np.load(sys.argv[3]); S = NP.Part(part); vel = np.hypot(S.pan, np.abs(S.zoom) * 500); K = np.arange(0, S.M, lw.EACH); n0 = [int(v) for v in S.n0]
st = vel[K] < 4; d = np.diff(np.r_[0, st.astype(int), 0]); no, off = [], []; good = tot = 0.
for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
    if (e - s) * lw.EACH < 10: continue
    cut = [s] + [k for k in range(s + 1, e) if any(n0[j] == S.fr[K[k]] // 1 for j in range(len(n0)))] + [e]
    for a, b in zip(cut, cut[1:]):
        k = (a + b) // 2; m = K[k]; q = S.fr[m]; j = int(np.searchsorted(n0, q, 'right')) - 1; sec = (b - a) * lw.EACH / 10; at = f'{S.clips[j]} {int(S.fr[K[a]]) - n0[j]}-{int(S.fr[K[b - 1]]) - n0[j]}'
        for i, r in R[k].items():
            own = r[1] / 255.; f = float(own.mean()); mid = r[2]; whole = min(1., f * 1920 * 1080 / mid[4]) if mid is not None else 0.
            if f < .002: continue
            n = co.NAMES[i][2].replace('\n', ' '); key = f'{co.NAMES[i][2]}|{co.NAMES[i][0]}'.replace('\n', '~'); yy, xx = np.nonzero(own > .4)
            if not len(xx): continue
            c = np.array((xx.mean() * 20 + 10, yy.mean() * 20 + 10)); sp = np.array((xx.std() * 20 + 12, yy.std() * 20 + 12)); up = np.mean([bool(z['u' + key][K[t]] and not z['c' + key][K[t]]) for t in range(a, b)]) if 'u' + key in z.files else 0
            if up > .5:
                t = [t for t in range(a, b) if z['u' + key][K[t]]][-1]; mm = K[t]; qq = S.fr[mm]; A, B = np.cos(S.rot[qq]) * S.sc[qq], np.sin(S.rot[qq]) * S.sc[qq]; g = z['w' + key][mm] - S.ck[qq]; p = np.array((960 + A * g[0] - B * g[1], 540 + B * g[0] + A * g[1])); v = float(np.hypot(*((p - c) / sp))); px = float(np.hypot(*(p - c))); tot += sec; good += sec * (v < .6); off.append((v * min(sec, 15) * (1.5 if whole > .8 else 1) * (px > 30), round(v, 2), round(px), round(sec), at, n, f'{f:.0%} whole {whole:.0%}', tuple(np.round(p).astype(int).tolist()), 'middle', tuple(np.round(c).astype(int).tolist())))
            elif whole > .6 or f > .12: no.append((sec * max(whole, .5), round(sec), at, n, f'{f:.0%} whole {whole:.0%}', 'middle', tuple(np.round(c).astype(int).tolist())))
for l in sorted(no, reverse=True)[:40]: print('MISSING', *l[1:])
for l in sorted(off, reverse=True)[:int(sys.argv[4]) if len(sys.argv) > 4 else 60]:
    if l[1] > .4: print('OFF', *l[1:])
print('name-seconds up', round(tot), 'within .6 of the reach', round(good), '| missing', round(sum(l[1] for l in no)))
