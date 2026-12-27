# offcentre.py PART LOOKS.pkl WAYS.npz [LEAST]: note 291. Every name at every look (three times a second, camera standing or moving, nothing left out and nothing excused): how far it stands from the middle of what one sees of its land,
# as a share of the way from that middle to the land's edge on that side (0 in the middle, 1 at the border). Prints the stretches where it is more than LEAST (.3), with the seconds, the worst first.
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP, countries as co, landways as lw, cv2
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); z = np.load(sys.argv[3]); least = float(sys.argv[4]) if len(sys.argv) > 4 else .3; S = NP.Part(part); K = np.arange(0, S.M, lw.EACH); n0 = [int(v) for v in S.n0]; O = {}; ONLY = 'only' in sys.argv; vel = np.hypot(S.pan, np.abs(S.zoom) * 500)
def off(i): q = co.NAMES[i]; return S.F[0].w(q[7], 'm', q[5], q[6]) / 2 - S.F[0].w(q[2], 'm', q[5], q[6]) / 2 if len(q) > 7 else 0.      # (NAZI GERMANY stands where GERMANY stood: its middle is further left)
yy, xx = np.mgrid[0:54, 0:96]; xx = xx * 20 + 10; yy = yy * 20 + 10
for k, m in enumerate(K):
    f = S.fr[m]; A, B = np.cos(S.rot[f]) * S.sc[f], np.sin(S.rot[f]) * S.sc[f]
    for i, r in R[k].items():
        key = f'{co.NAMES[i][2]}|{co.NAMES[i][0]}'.replace('\n', '~')
        if 'u' + key not in z.files or not z['u' + key][m] or z['c' + key][m]: continue
        g = z['w' + key][m] - S.ck[f]; x, y = 960 + A * g[0] - B * g[1], 540 + B * g[0] + A * g[1]
        x += off(i)
        if not (0 < x < 1920 and 0 < y < 1080): continue
        n_, lab, st, ce = cv2.connectedComponentsWithStats(np.uint8(r[1] > 100)); 
        if n_ < 2: continue
        j = lab[min(53, int(y // 20)), min(95, int(x // 20))] or 1 + int(st[1:, 4].argmax()); v = lab == j; a = v.sum() * 400
        cx, cy = xx[v].mean(), yy[v].mean(); sx, sy = xx[v].std() * 1.9 + 8, yy[v].std() * 1.9 + 8; O.setdefault(key, []).append((k, (x - cx) / sx, (y - cy) / sy, x, y, cx, cy, a / 20736., bool(vel[m] < 4), 0. if r[2] is None else r[1].sum() / 255. * 400 / r[2][4]))
L = []
for key, o in O.items():
    s = []
    for q in o + [None]:
        bad = q is not None and np.hypot(q[1], q[2]) > least
        if bad and (not s or q[0] == s[-1][0] + 1): s.append(q); continue
        if s:
            w = max(s, key=lambda t: np.hypot(t[1], t[2])); t = np.mean([np.hypot(t[1], t[2]) for t in s]); at = lambda k: (lambda f: (lambda h: f'{S.clips[h]}:{int(f) - n0[h]}')(int(np.searchsorted(n0, f, 'right')) - 1))(S.fr[K[k]]); mid = s[len(s) // 2]
            st_ = sum(q[8] for q in s) * .3; wh = np.median([q[9] for q in s]); L.append((t * len(s) * .3 if not ONLY or st_ > .9 or wh > .8 else 0, f'{"STILL" if st_ > .9 else "     "} {"WHOLE" if wh > .8 else "     "} {len(s) * .3:5.1f}s mean {t:.2f} worst {np.hypot(w[1], w[2]):.2f} {key.split("|")[0]:<18} {at(s[0][0])} to {at(s[-1][0])} worst at {at(w[0])}: name ({w[3]:.0f},{w[4]:.0f}) middle ({w[5]:.0f},{w[6]:.0f}) land {w[7]:.1f} % of the picture'))
        s = [q] if bad else []
tot = sum(len(o) for o in O.values()) * .3
print(f'part {part}: names up {tot:.0f} s in all, off the middle by more than {least}: {sum(1 for _ in L)} stretches'); 
for _, t in sorted(L, reverse=True):
    if _: print(t)
pickle.dump(O, open(f'/dev/shm/offc{part}.pkl', 'wb'))
