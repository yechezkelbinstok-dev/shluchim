# nameless.py PART LOOKS.pkl WAYS.npz [SHARE 4]: the lands one sees well and that have no name while the camera stands: at least SHARE % of the picture, and the name would fit on what one sees of it. The longest first.
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP, countries as co, landways as lw, cv2
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); z = np.load(sys.argv[3]); share = float(sys.argv[4]) if len(sys.argv) > 4 else 4.; S = NP.Part(part); K = np.arange(0, S.M, lw.EACH); n0 = [int(v) for v in S.n0]; vel = np.hypot(S.pan, np.abs(S.zoom) * 500); O = {}
yy, xx = np.mgrid[0:54, 0:96]; xx = xx * 20 + 10; yy = yy * 20 + 10
for k, m in enumerate(K):
    if vel[m] >= 4: continue
    f = S.fr[m]; A, B = np.cos(S.rot[f]) * S.sc[f], np.sin(S.rot[f]) * S.sc[f]; N = {}
    for i, r in R[k].items():
        q = co.NAMES[i]; key = f'{q[2]}|{q[0]}'.replace('\n', '~'); v = np.uint8(r[1] > 100); a = v.sum() * 400 / 20736.
        if a < share: continue
        x = y = -999.
        if 'u' + key in z.files and z['u' + key][m]: g = z['w' + key][m] - S.ck[f]; x, y = 960 + A * g[0] - B * g[1], 540 + B * g[0] + A * g[1]
        L = q[2].split('\n'); w = max(S.F[0].w(l, 'm', q[5], q[6]) for l in L); h = len(L) * q[5] * 1.25; ok = cv2.erode(cv2.copyMakeBorder(v, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0), np.ones((int(np.ceil(h / 20)) + 1, int(np.ceil(w / 20)) + 1), np.uint8))[1:-1, 1:-1]
        if ok.any(): N.setdefault(q[2].replace('\n', ' '), []).append((a, 0 < x < 1920 and 0 < y < 1080, xx[ok > 0].mean(), yy[ok > 0].mean(), xx[v > 0].mean(), yy[v > 0].mean()))
    for n, o in N.items():
        if not any(q[1] for q in o): O.setdefault(n, []).append((k,) + max(o))
T = []
for n, o in O.items():
    s = []
    for q in o + [None]:
        if q is not None and (not s or q[0] - s[-1][0] < 4): s.append(q); continue
        t = s[len(s) // 2]; at = lambda k: (lambda f: (lambda h: f'{S.clips[h]}:{int(f) - n0[h]}')(int(np.searchsorted(n0, f, 'right')) - 1))(S.fr[K[k]]); T.append((len(s) * .3, f'{len(s) * .3:5.1f}s {n:<22} {at(s[0][0])} to {at(s[-1][0])}: {t[1]:.1f} % of the picture, room round ({t[3]:.0f},{t[4]:.0f}), middle ({t[5]:.0f},{t[6]:.0f})')); s = [q] if q is not None else []
for _, t in sorted(T, reverse=True): print(t)
