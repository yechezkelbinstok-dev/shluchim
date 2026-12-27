# nameless3.py OWN3.pkl [SHARE 3]: Part 3: lands of at least SHARE % of the picture on which the name would fit and that have none while the camera stands, the longest first
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, cv2, part3 as p3
fr, R = pickle.load(open(sys.argv[1], 'rb')); share = float(sys.argv[2]) if len(sys.argv) > 2 else 3.; P = p3.Part3(); Z = np.load('names_plan/part3.npz'); zf = Z['fr']; cam = np.array([P.cam[int(f)][:3] for f in fr], float); vel = np.r_[0, np.hypot(np.diff(cam[:, 0]), np.diff(cam[:, 1])) * cam[1:, 2] + np.abs(np.diff(np.log(cam[:, 2]))) * 500]
yy, xx = np.mgrid[0:54, 0:96]; xx = xx * 20 + 10; yy = yy * 20 + 10; O = {}; N = {f"{q['o']}|{q['t']}".replace('\n', '~'): q for q in P.planned()}
for j, r in enumerate(R):
    if vel[j] >= 3: continue
    m = int(np.searchsorted(zf, fr[j]))
    for (o, t), (own, mid, w, h) in r.items():
        k = f'{o}|{t}'.replace('\n', '~'); v = np.uint8(own > 100); a = v.sum() * 400 / 20736.
        if a < share: continue
        ok = cv2.erode(cv2.copyMakeBorder(v, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0), np.ones((int(np.ceil(h / 20)) | 1, int(np.ceil(w / 20)) | 1), np.uint8))[1:-1, 1:-1]
        if not ok.any(): continue
        x = y = -999.
        if 'u' + k in Z.files and Z['u' + k][m] and k in N and any(a_ <= fr[j] < b_ for a_, b_, _, _ in N[k]['on']): x, y = (Z['w' + k][m] - cam[j, :2]) * cam[j, 2] + (960, 540)
        if not (0 < x < 1920 and 0 < y < 1080): O.setdefault(k, []).append((j, a, xx[v > 0].mean(), yy[v > 0].mean(), xx[ok > 0].mean(), yy[ok > 0].mean()))
T = []
for k, o in O.items():
    s = []
    for q in o + [None]:
        if q is not None and (not s or q[0] - s[-1][0] < 4): s.append(q); continue
        md = s[len(s) // 2]; T.append((len(s) * .3, f'{len(s) * .3:5.1f}s {k:26s} {fr[s[0][0]]}-{fr[s[-1][0]]} (scale {cam[md[0], 2]:.2f}) {md[1]:.1f} % middle ({md[2]:.0f},{md[3]:.0f}) room round ({md[4]:.0f},{md[5]:.0f})')); s = [q] if q is not None else []
for a, t in sorted(T, reverse=True): print(t)
