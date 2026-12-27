# seams.py MAPDIR CLIP ... : where two map pieces meet, how much the picture's colour steps there beyond what it changes from frame to frame round it (mean of the levels, signed and unsigned). Marks over .6.
import sys, os, glob, cv2, numpy as np
D = sys.argv[1]
def two(p, last):
    v = cv2.VideoCapture(p); n = int(v.get(7)); v.set(1, n - 3 if last else 0); return [v.read()[1].astype(int) for _ in range(3)]
for c in sys.argv[2:]:
    P = sorted(glob.glob(f'{D}/{c}.*.mp4')); o = []
    for a, b in zip(P, P[1:]):
        A, B = two(a, True), two(b, False); d = [np.abs(y - x).mean() for x, y in ((A[0], A[1]), (A[1], A[2]), (A[2], B[0]), (B[0], B[1]), (B[1], B[2]))]; s = (B[0] - A[2]).mean((0, 1)); k = d[2] - max(d[1], d[3])
        o.append((k, os.path.basename(b).split('.')[1], [round(float(v), 2) for v in d], [round(float(v), 2) for v in s]))
    print(c, len(o), 'joints'); [print('  ', n, 'step', round(float(k), 2), d, s) for k, n, d, s in sorted(o, reverse=True) if k > .6]
