# centre.py PART LOOKS.pkl WAYS.npz... : how far from the best place in the middle of its land every country's name stands, at every look it is up (note 286), and the worst stretches: CLIP:FRAME, seconds, how bad (over 2 = one sees it)
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw, countries as co
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); CAM, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb'))
for f in sys.argv[3:]:
    z = np.load(f); fr = z['fr']; n0 = z['n0']; C = [str(c) for c in z['clips']]; x, y, sc, r = (CAM[j][fr] for j in range(4)); L = []; tot = 0; sm = 0.
    for k in [k for k in z.files if k[0] == 'w' and 'u' + k[1:] in z.files]:
        i = next((i for i, q in enumerate(NN) if f'{q[2]}|{q[0]}'.replace('\n', '~') == k[1:]), None)
        if i is None: continue
        W, u = z[k], z['u' + k[1:]] & ~z['c' + k[1:]]; h = NN[i][5] * 1.35 * len(co.lines(co.NAMES[i][2])) - NN[i][5] * .2; E = lw.edge(WW[i], h, -WW[i] / 2); a, b = np.cos(r) * sc, np.sin(r) * sc; dx, dy = W[:, 0] - x, W[:, 1] - y; X, Y = 960 + a * dx - b * dy, 540 + b * dx + a * dy; o_ = (187 / 2 - WW[i] / 2) if len(NN[i]) > 7 else 0.; E = lw.edge(WW[i], h, o_ - WW[i] / 2); ex = np.zeros(len(R))
        for q, o in enumerate(R):
            m = q * lw.EACH
            if m >= len(fr) or not u[m] or i not in o or not (WW[i] / 2 < X[m] + o_ < 1920 - WW[i] / 2 and h / 2 < Y[m] < 1080 - h / 2): continue
            c = o[i][0].astype(np.float32) + 3. * E; ex[q] = min(12., float(c[int(np.clip(Y[m] // lw.CELL, 0, lw.NY - 1)), int(np.clip(X[m] // lw.CELL, 0, lw.NX - 1))] - c.min())); tot += 1; sm += ex[q]
        m = ex > 2.; d = np.diff(np.r_[0, m.astype(int), 0])
        for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]): t = s + int(np.argmax(ex[s:e])); g = fr[t * lw.EACH]; j = int(np.searchsorted(n0, g, 'right')) - 1; L.append((round(float(ex[s:e].sum()) * lw.EACH / 10, 1), (e - s) * lw.EACH / 10, round(float(ex[s:e].max()), 1), k[1:].split('|')[0].replace('~', ' '), f'{C[j]}:{g - int(n0[j])}'))
    L.sort(reverse=True); print(os.path.basename(f), 'mean', round(sm / max(1, tot), 2), '| off the middle', len(L), 'times', round(sum(l[1] for l in L)), 's of', round(tot * lw.EACH / 10)); [print('  %-24s %-26s %5.1f s  worst %4.1f' % (l[4], l[3], l[1], l[2])) for l in L[:int(os.environ.get('N', 12))]]
