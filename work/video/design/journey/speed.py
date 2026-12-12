# screen-space speeds of a journey clip: how fast the head and the map move on screen, per frame
import json, sys, numpy as np
C = json.load(open(sys.argv[1])); FPS = 60; SW, SH = 1920, 1080
P = np.array(C['path']); D = np.array(C['pathd']); cam = np.array(C['frames']['cam']); dist = np.array(C['frames']['dist'])
def head(d): return np.array([np.interp(d, D, P[:, 0]), np.interp(d, D, P[:, 1])])
def w2s(w, c):
    cx, cy, z, r = c; v = (w - [cx, cy]) * z; cr, sr = np.cos(r), np.sin(r)
    return np.array([cr * v[0] - sr * v[1] + SW / 2, sr * v[0] + cr * v[1] + SH / 2])
def s2w(s, c):
    cx, cy, z, r = c; v = s - [SW / 2, SH / 2]; cr, sr = np.cos(-r), np.sin(-r)
    return np.array([cr * v[0] - sr * v[1], sr * v[0] + cr * v[1]]) / z + [cx, cy]
grid = [np.array([x, y]) for x in (200, 960, 1720) for y in (150, 540, 930)]
n = len(cam); hv = np.zeros(n); mv = np.zeros(n)
for f in range(1, n):
    a = w2s(head(dist[f - 1]), cam[f - 1]); b = w2s(head(dist[f]), cam[f]); hv[f] = np.hypot(*(b - a)) * FPS
    mv[f] = max(np.hypot(*(w2s(s2w(g, cam[f - 1]), cam[f]) - g)) for g in grid) * FPS
# smooth a little (0.1 s) so a single frame does not dominate
k = np.ones(6) / 6; hvs = np.convolve(hv, k, 'same'); mvs = np.convolve(mv, k, 'same')
if len(sys.argv) > 2:
    a, b = float(sys.argv[2]), float(sys.argv[3])
    for f in range(int(a * FPS), int(b * FPS), 6): print(f'{f/FPS:6.2f}  head {hvs[f]:6.0f} px/s  map {mvs[f]:6.0f} px/s  z {cam[f][2]:6.2f}')
else:
    for name, v in (('head', hvs), ('map', mvs)):
        print(name, 'top moments (px/s):')
        order = np.argsort(-v); seen = []
        for f in order:
            if all(abs(f - s) > 60 for s in seen): seen.append(f); print(f'  {f/FPS:6.2f} s  {v[f]:6.0f}')
            if len(seen) >= 12: break
