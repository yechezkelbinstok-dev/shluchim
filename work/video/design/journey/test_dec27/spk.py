# every frame of one piece against the mean of its two neighbours: a jump of anything shows as a spike
import sys, cv2, numpy as np
v = cv2.VideoCapture(sys.argv[1]); P = []; n = 0; R = []
while True:
    ok, g = v.read()
    if not ok: break
    P.append(cv2.resize(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), (960, 540), interpolation=3).astype(np.int16))
    if len(P) == 3:
        d = np.abs(2 * P[1] - P[0] - P[2]); b = d[:528, :960].reshape(33, 16, 60, 16).mean((1, 3)); R.append((b.max(), d.mean(), *np.unravel_index(b.argmax(), b.shape))); P.pop(0)
R = np.array(R); m = np.median(R[:, 0]); k = [i for i in range(len(R)) if R[i, 0] > 12 + 2 * np.median(R[max(0, i - 15):i + 16, 0])]; print(sys.argv[1][-22:], 'frames', len(R) + 2, 'median %.1f max %.1f' % (m, R[:, 0].max()), [(i + 1, round(float(R[i, 0]), 1), (int(R[i, 3] * 32), int(R[i, 2] * 32))) for i in k][:14])
