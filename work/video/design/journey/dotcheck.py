# where he is (the moving dot) must stay well inside the picture in every frame (journey.py's 'safe' box): python3 -I dotcheck.py CLIP [tolerance px]
# prints each stretch where his dot is within the margin of the edge or out of the picture (the owner, Dec 14: he went out of frame
# on the way into New York harbor, and no check caught it)
import sys, json, math, numpy as np
clip = sys.argv[1]; TOL = float(sys.argv[2]) if len(sys.argv) > 2 else 12; SB = (0.16, 0.19, 0.84, 0.79)
c = json.load(open(f'out/{clip}_clip.json')); P = np.array(c['path'], float); D = np.array(c['pathd'], float)
dist = np.array(c['frames']['dist'], float); cam = c['frames']['cam']; NF = len(dist)
hx = np.interp(dist, D, P[:, 0]); hy = np.interp(dist, D, P[:, 1]); bad = []
for f in range(NF):
    cx, cy, s = cam[f][:3]; r = cam[f][3] if len(cam[f]) > 3 else 0; co, si = math.cos(r) * s, math.sin(r) * s
    x = co * (hx[f] - cx) - si * (hy[f] - cy) + 960; y = si * (hx[f] - cx) + co * (hy[f] - cy) + 540
    m = min(x - SB[0] * 1920, SB[2] * 1920 - x, y - SB[1] * 1080, SB[3] * 1080 - y); bad.append((f, m, x, y))
runs = []; f = 0
while f < NF:
    if bad[f][1] >= -TOL: f += 1; continue
    g = f
    while g < NF and bad[g][1] < -TOL: g += 1
    w = min(bad[f:g], key=lambda q: q[1]); runs.append((f, g, w)); f = g
print(f'{clip}: {len(runs)} stretches with his dot more than {TOL:.0f} px outside the safe box')
for f, g, w in runs[:20]: print(f'  {f / 60:.2f}-{g / 60:.2f}s worst {-w[1]:.0f} px out (x {w[2]:.0f} y {w[3]:.0f}) at {w[0] / 60:.2f}s')
