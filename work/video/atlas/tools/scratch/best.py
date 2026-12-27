# best.py PART LOOKS.pkl "NAME|YEAR@clip:F*SECONDS,clip:F*SECONDS,..." ...: the one place on the land that suits all those views best (the name whole inside what one sees of its land in every one of them, as near the middle as it can be, each view counted by its seconds). Prints the three best, with the place in every view. A view with *0 is only shown, *-1 must hold the name but is not counted.
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP, countries as co, landways as lw, cv2
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); S = NP.Part(part); n0 = [int(v) for v in S.n0]; yy, xx = np.mgrid[0:54, 0:96]; xx = xx * 20 + 10; yy = yy * 20 + 10
for t in sys.argv[3:]:
    nm, vs = t.split('@'); V = []; print('==', nm)
    for v in vs.split(','):
        c, F = v.split(':'); f, w = F.split('*'); m = int(np.searchsorted(S.fr, n0[S.clips.index(c)] + int(f))); fr = S.fr[m]; A, B, ck = np.cos(S.rot[fr]) * S.sc[fr], np.sin(S.rot[fr]) * S.sc[fr], S.ck[fr]; q = None
        for i, r in R[m // lw.EACH].items():
            if f'{co.NAMES[i][2]}|{co.NAMES[i][0]}'.replace('\n', '~').startswith(nm) and (q is None or r[1].sum() > q[1].sum()): q = (i, r[1])
        if q is None: print('  not on the picture at', v); continue
        N = co.NAMES[q[0]]; L = N[2].split('\n'); wd = max(S.F[0].w(l, 'm', N[5], N[6]) for l in L); h = len(L) * N[5] * 1.25; b = np.uint8(q[1] > 100); n_, lab, st, ce = cv2.connectedComponentsWithStats(b); j = 1 + int(st[1:, 4].argmax()); s = lab == j; ok = cv2.erode(cv2.copyMakeBorder(b, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0), np.ones((int(round(h / 20)) | 1, int(round(wd / 20)) | 1), np.uint8))[1:-1, 1:-1]
        V.append((f'{c}:{f}', float(w), A, B, ck, ok, xx[s].mean(), yy[s].mean(), xx[s].std() * 1.9 + 8, yy[s].std() * 1.9 + 8))
    a = next(v for v in V if v[1]); gx, gy = np.meshgrid(np.arange(20, 1901, 15.), np.arange(20, 1061, 15.)); d = np.stack((a[2] * (gx - 960) + a[3] * (gy - 540), -a[3] * (gx - 960) + a[2] * (gy - 540)), -1) / (a[2] ** 2 + a[3] ** 2) + a[4]; C = np.zeros(gx.shape); P = []
    for v in V:
        e = d - v[4]; x, y = 960 + v[2] * e[..., 0] - v[3] * e[..., 1], 540 + v[3] * e[..., 0] + v[2] * e[..., 1]; P.append((x, y)); o = np.hypot((x - v[6]) / v[8], (y - v[7]) / v[9]); inn = (x > 0) & (x < 1920) & (y > 0) & (y < 1080); fit = np.zeros(x.shape, bool); fit[inn] = v[5][(y[inn] // 20).astype(int), (x[inn] // 20).astype(int)] > 0
        if v[1]: C += max(v[1], 0) * o ** 2 + np.where(fit, 0, 1e6)
    got = 0; C_ = C.copy()
    while got < 3 and C_.min() < 1e5:
        i = np.unravel_index(C_.argmin(), C.shape); print('  ', ' '.join(f'{v[0]}=({p[0][i]:.0f},{p[1][i]:.0f}) {np.hypot((p[0][i] - v[6]) / v[8], (p[1][i] - v[7]) / v[9]):.2f}' for v, p in zip(V, P))); C_[np.hypot(gx - gx[i], gy - gy[i]) < 60] = 1e9; got += 1
    if not got: print('   no place suits them all'); print('   ', [(v[0], int((v[5] > 0).sum())) for v in V])
