# middle.py PART WAYS [N]: every country's name against the middle of its whole land (landways.centre(); notes 286, 287): how far off it stands, in shares of how far the land reaches that way, wherever that middle is well in the picture
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co, names_plan as NP
part = int(sys.argv[1]); z = np.load(sys.argv[2]); S = NP.Part(part); L = lw.Land(S); CAM, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb')); L.box = {i: (WW[i], NN[i][5] * 1.35 * len(co.lines(co.NAMES[i][2])) - NN[i][5] * .2) for i in range(len(NN)) if WW[i]}; fr = S.fr; r_ = S.rot[fr]; a, b = np.cos(r_) * S.sc[fr], np.sin(r_) * S.sc[fr]; P = []; tot = off = gone = 0
for i, q in enumerate(co.NAMES):
    k = f'{q[2]}|{q[0]}'.replace('\n', '~')
    if 'w' + k not in z.files: continue
    who = L.who(i); up = z['u' + k] & ~z['c' + k]; W = z['w' + k]; in_ = (S.day >= q[0]) & (S.day < q[1]); ds = sorted(set(S.day[in_])); M = {d: L.middle(i, who, d) for d in ds}; o = np.full(len(fr), np.nan); w = WW[i]; h = NN[i][5] * 1.35 * len(co.lines(q[2])); X_ = np.zeros((len(fr), 2))
    for m in np.nonzero(in_)[0]:
        c = M[S.day[m]]
        if c is None: continue
        gx, gy = c[0] - S.ck[fr[m]][0], c[1] - S.ck[fr[m]][1]; X, Y = 960 + a[m] * gx - b[m] * gy, 540 + b[m] * gx + a[m] * gy
        if not (w / 2 + 130 < X < 1790 - w / 2 and h / 2 + 100 < Y < 980 - h / 2): continue
        dx = 89 - w / 2 if len(NN[i]) > 7 else 0.; gx, gy = W[m][0] + dx / S.sc[fr[m]] - c[0], W[m][1] - c[1]; o[m] = np.hypot(gx / c[2], gy / c[3]) if up[m] else -1; X_[m] = gx * S.sc[fr[m]], gy * S.sc[fr[m]]
    ok = ~np.isnan(o); tot += ok.sum() / 10; off += (o > .45).sum() / 10; gone += (o == -1).sum() / 10
    for nm, v in (('off', o > .45), ('GONE', o == -1)):
        d = np.diff(np.r_[0, v.astype(int), 0])
        for p, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            if e - p < 15: continue
            j = p + int(np.argmax(o[p:e])); c = int(S.ci[j]); P.append(((e - p) / 10 * max(o[j], .6), f'{nm:5s}{(e - p) / 10:6.1f} s  {q[2]!r:26} {S.F[c].clip}:{int(fr[j]) - int(S.n0[c])}' + (f'  by {o[j]:.2f} of its reach: {X_[j][0]:+.0f},{X_[j][1]:+.0f} px' if nm == 'off' else '')))
print('part', part, 'middle in the picture', round(tot), 's | off it', round(off), 's | no name', round(gone), 's')
for _, t in sorted(P, reverse=True)[:int(sys.argv[3]) if len(sys.argv) > 3 else 40]: print(' ', t)
