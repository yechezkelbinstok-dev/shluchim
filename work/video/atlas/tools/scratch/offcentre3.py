# offcentre3.py OWN3.pkl [LEAST .3]: note 291 for Part 3: every country's name at every look, how far it stands from the middle of what one sees of its land (OWN3=FILE python3 part3_names.py makes the file)
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, cv2, part3 as p3
fr, R = pickle.load(open(sys.argv[1], 'rb')); least = float(sys.argv[2]) if len(sys.argv) > 2 else .3; P = p3.Part3(); Z = np.load('names_plan/part3.npz'); zf = Z['fr']; cam = np.array([P.cam[int(f)][:3] for f in fr], float); vel = np.r_[0, np.hypot(np.diff(cam[:, 0]), np.diff(cam[:, 1])) * cam[1:, 2] + np.abs(np.diff(np.log(cam[:, 2]))) * 500]
yy, xx = np.mgrid[0:54, 0:96]; xx = xx * 20 + 10; yy = yy * 20 + 10; O = {}; N = {f"{q['o']}|{q['t']}".replace('\n', '~'): q for q in P.planned()}
for j, r in enumerate(R):
    m = int(np.searchsorted(zf, fr[j]))
    for (o, t), (own, mid, w, h) in r.items():
        k = f'{o}|{t}'.replace('\n', '~')
        if 'u' + k not in Z.files or k not in N or not any(a <= fr[j] < b for a, b, _, _ in N[k]['on']): continue
        x, y = (Z['w' + k][m] - cam[j, :2]) * cam[j, 2] + (960, 540)
        if not (0 < x < 1920 and 0 < y < 1080): continue
        n, lab, st, _ = cv2.connectedComponentsWithStats(np.uint8(own > 100))
        if n < 2: continue
        q = lab[min(53, int(y // 20)), min(95, int(x // 20))] or 1 + int(st[1:, 4].argmax()); v = lab == q; cx, cy = xx[v].mean(), yy[v].mean(); sx, sy = xx[v].std() * 1.9 + 8, yy[v].std() * 1.9 + 8; dx, dy = x - cx, y - cy
        O.setdefault(k, []).append((j, dx / sx, dy / sy, x, y, cx, cy, v.sum() * 400 / 20736., vel[j] < 3, max(0., abs(dx) - .15 * w), abs(dy)))
L = []
for k, o in O.items():
    s = []
    for q in o + [None]:
        bad = q is not None and np.hypot(q[1], q[2]) > least and max(q[9], q[10]) > 14
        if bad and (not s or q[0] == s[-1][0] + 1): s.append(q); continue
        if s:
            t = np.array([np.hypot(z[1], z[2]) for z in s]); w = s[int(t.argmax())]; st_ = sum(z[8] for z in s) * .3; md = s[len(s) // 2]
            L.append((st_, t.mean() * st_, f'{len(s) * .3:5.1f}s still {st_:5.1f}s mean {t.mean():.2f} {k:26s} {fr[s[0][0]]}-{fr[s[-1][0]]} at {fr[md[0]]} (scale {cam[md[0], 2]:.2f}): name ({md[3]:.0f},{md[4]:.0f}) middle ({md[5]:.0f},{md[6]:.0f}) land {md[7]:.1f} %'))
        s = [q] if bad else []
print('names up', round(sum(len(o) for o in O.values()) * .3), 's; still and off by more than', least, ':', round(sum(l[0] for l in L)), 's')
for a, b, t in sorted(L, key=lambda l: -l[1]):
    if a > .8: print(t)
