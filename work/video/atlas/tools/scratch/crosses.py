# crosses.py PART LOOKS.pkl MAPDIR OUT.jpg COLS WIDTH CLIP:FRAME-FRAME...: stills as newtop.py, with a red cross on the measured middle of what one sees of every land whose name is up (offcentre.py), and a red ring where the name is more than a quarter of the way to the border from it (note 291)
import sys, os, pickle; os.environ['NOWAYS'] = '1'; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../..'); import numpy as np, cv2, glob, names_plan as NP, countries as co, landways as lw, film, json
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); d, out, cols, wd = sys.argv[3], sys.argv[4], int(sys.argv[5]), int(sys.argv[6]); S = NP.Part(part); os.environ.pop('NOWAYS'); z = np.load(lw.FILE(part)); Fs = {}; o = []
def off(i): q = co.NAMES[i]; return S.F[0].w(q[7], 'm', q[5], q[6]) / 2 - S.F[0].w(q[2], 'm', q[5], q[6]) / 2 if len(q) > 7 else 0.      # (NAZI GERMANY stands where GERMANY stood: its middle is further left)
for q in sys.argv[7:]:
    c, ff = q.split(':'); F = Fs.setdefault(c, film.Film(c)); n0 = int(S.n0[S.clips.index(c)]); P = sorted((int(p.split('.')[-2]), p) for p in glob.glob(f'{d}/{c}.*.mp4'))
    for f in map(int, ff.split('-')):
        a, p = [r for r in P if r[0] <= f][-1]; v = cv2.VideoCapture(p); v.set(1, f - a); ok, g = v.read(); assert ok, q; g = np.ascontiguousarray(F.draw(f, under=g)[..., :3]); k = min(len(R) - 1, int(round(np.searchsorted(S.fr, n0 + f) / lw.EACH))); m = min(S.M - 1, k * lw.EACH); t = S.fr[m]; A, B = np.cos(S.rot[t]) * S.sc[t], np.sin(S.rot[t]) * S.sc[t]
        for i, r in R[k].items():
            key = f'{co.NAMES[i][2]}|{co.NAMES[i][0]}'.replace('\n', '~')
            if 'u' + key not in z.files or not z['u' + key][m]: continue
            w = z['w' + key][m] - S.ck[t]; x, y = 960 + A * w[0] - B * w[1], 540 + B * w[0] + A * w[1]
            x += off(i)
            if not (0 < x < 1920 and 0 < y < 1080): continue
            n_, lab, st, ce = cv2.connectedComponentsWithStats(np.uint8(r[1] > 100))
            if n_ < 2: continue
            j = 1 + int(st[1:, 4].argmax()); b = lab == j; ys, xs = np.nonzero(b); cx, cy = xs.mean() * 20 + 10, ys.mean() * 20 + 10; e = np.hypot((x - cx) / (xs.std() * 38 + 8), (y - cy) / (ys.std() * 38 + 8)); cv2.drawMarker(g, (int(cx), int(cy)), (0, 0, 255), cv2.MARKER_CROSS, 26, 4)
            if e > .25: cv2.ellipse(g, (int(x), int(y)), (110, 34), 0, 0, 360, (0, 0, 255), 3); cv2.putText(g, f'{e:.2f}', (int(x) - 30, int(y) + 66), 0, 1., (0, 0, 255), 2)
        g = cv2.resize(g, (wd, wd * 9 // 16), interpolation=3); cv2.putText(g, f'{c[:8]} {f}', (6, wd * 9 // 16 - 8), 0, .5, (0, 0, 255), 1); o.append(g)
while len(o) % cols: o.append(o[0] * 0)
cv2.imwrite(out, np.vstack([np.hstack(o[i:i + cols]) for i in range(0, len(o), cols)]), [1, 88])
