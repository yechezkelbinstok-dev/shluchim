# newtop.py MAPDIR OUT.jpg COLS WIDTH CLIP:FRAME... or CLIP:FROM-TO-STEP: the picture as it is now in the code (names, dots, lines, captions) over the kept map pieces, as a sheet
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, cv2, film, multiprocessing as mp
cv2.setNumThreads(1); d, out, cols, wd = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); L = []
for q in sys.argv[5:]:
    c, f = q.split(':'); f = [int(v) for v in f.split('-')]; L += [(c, k) for k in (range(*f) if len(f) == 3 else f)]
Fs = {c: film.Film(c) for c in dict(L)}; P = {c: sorted((int(p.split('.')[-2]), p) for p in glob.glob(f'{d}/{c}.*.mp4')) for c in Fs}
def one(q):
    c, f = q; cv2.setNumThreads(1); a, p = [r for r in P[c] if r[0] <= f][-1]; v = cv2.VideoCapture(p); v.set(1, f - a); ok, g = v.read(); assert ok, q
    g = np.ascontiguousarray(Fs[c].draw(f, under=g)[..., :3]); g = cv2.resize(g, (wd, wd * 9 // 16), interpolation=3); cv2.putText(g, f'{c[:8]} {f}', (6, wd * 9 // 16 - 8), 0, .5, (0, 0, 255), 1); return g
if __name__ == '__main__':
    with mp.get_context('fork').Pool(2) as ex: o = ex.map(one, L)
    while len(o) % cols: o.append(o[0] * 0)
    cv2.imwrite(out, np.vstack([np.hstack(o[i:i + cols]) for i in range(0, len(o), cols)]), [1, 88])
