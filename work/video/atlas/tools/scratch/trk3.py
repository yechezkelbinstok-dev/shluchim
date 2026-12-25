# trk3.py NAME FROM TO [STEP]: where a country's name of Part 3 stands on the picture, look by look, and how fast the camera goes
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); import numpy as np, part3
P = part3.Part3(); n = sys.argv[1]; a, b = map(int, sys.argv[2:4]); st = int((sys.argv[4:] or ['30'])[0]); z = np.load('names_plan/part3.npz'); fr = z['fr']
for k in z.files:
    if k[0] == 'w' and n.lower() in k.lower():
        for i in range(len(fr)):
            if a <= fr[i] < b and fr[i] % st == 0:
                f = int(fr[i]); cx, cy, c = P.cam[f]; g = min(f + 1, P.n - 1); v = np.hypot(P.cam[g][0] - cx, P.cam[g][1] - cy) * c; x, y = (z[k][i] - (cx, cy)) * c + (960, 540); print(k[1:], f, 'up' if z['u' + k[1:]][i] else '--', round(x), round(y), 'scale', round(c, 3), 'cam', round(v, 1), 'px')
