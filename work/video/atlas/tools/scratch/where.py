# where.py PART LOOKS.pkl WAYS.npz "NAME|YEAR[@clip:frame=x,y]@clip:F,F,F[@clip:F,F...]" ...: where a name stands in those views (or would stand, if one put it at x,y in the view clip:frame), with the middle of what one sees of its land and how far off it is (0 in the middle, 1 at the border)
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP, countries as co, landways as lw, cv2
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); z = np.load(sys.argv[3]); S = NP.Part(part); n0 = [int(v) for v in S.n0]; K = np.arange(0, S.M, lw.EACH); vel = np.hypot(S.pan, np.abs(S.zoom) * 500); yy, xx = np.mgrid[0:54, 0:96]; xx = xx * 20 + 10; yy = yy * 20 + 10
def M(t): c, f = t.split(':'); return int(np.searchsorted(S.fr, n0[S.clips.index(c)] + int(f)))
def ab(m): f = S.fr[m]; return np.cos(S.rot[f]) * S.sc[f], np.sin(S.rot[f]) * S.sc[f], S.ck[f]
for t in sys.argv[4:]:
    q = t.split('@'); g = None; ks = [v[1:] for v in z.files if v[0] == 'w' and v[1:].startswith(q[0])]; print('==', q[0], ks)
    if '=' in q[1]: a, p = q[1].split('='); m = M(a); A, B, ck = ab(m); x, y = map(float, p.split(',')); r = A * A + B * B; g = ck + np.array((A * (x - 960) + B * (y - 540), -B * (x - 960) + A * (y - 540))) / r; q.pop(1)
    for s in q[1:]:
        c, F = s.split(':')
        for f in F.split(','):
            m = min(M(f'{c}:{f}'), S.M - 1); A, B, ck = ab(m); k = [v for v in ks if z['u' + v][m]] or ks[:1]; w = g if g is not None else z['w' + k[0]][m]; d = w - ck; x, y = 960 + A * d[0] - B * d[1], 540 + B * d[0] + A * d[1]; o = ''
            for i, r in R[m // lw.EACH].items():
                if co.NAMES[i][2].replace('\n', '~') != q[0].split('|')[0]: continue
                n_, lab, st, ce = cv2.connectedComponentsWithStats(np.uint8(r[1] > 100))
                if n_ < 2: continue
                j = lab[min(53, max(0, int(y // 20))), min(95, max(0, int(x // 20)))] or 1 + int(st[1:, 4].argmax()); v = lab == j; cx, cy = xx[v].mean(), yy[v].mean(); sx, sy = xx[v].std() * 1.9 + 8, yy[v].std() * 1.9 + 8; o = f'middle ({cx:.0f},{cy:.0f}) off {np.hypot((x - cx) / sx, (y - cy) / sy):.2f} land x {xx[v].min() - 10}-{xx[v].max() + 10} y {yy[v].min() - 10}-{yy[v].max() + 10} {v.sum() * 400 / 20736:.1f} %'
            print(f'  {c}:{f} {"up" if z["u" + k[0]][m] else "--"} {"still" if vel[m] < 4 else "moving"} ({x:.0f},{y:.0f}) {o}')
