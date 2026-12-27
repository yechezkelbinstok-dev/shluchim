# where_px.py PART WAYS CLIP F0 F1 STEP NAME: where a name stands on the picture over a stretch
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP
S = NP.Part(int(sys.argv[1])); z = np.load(sys.argv[2]); c, f0, f1, st, n = sys.argv[3], *map(int, sys.argv[4:7]), sys.argv[7].replace(' ', ' '); n0 = int(S.n0[S.clips.index(c)]); vel = np.hypot(S.pan, np.abs(S.zoom) * 500)
for k in z.files:
    if k[0] != 'w' or not k[1:].startswith(n): continue
    o = []
    for f in range(f0, f1, st):
        m = int(np.searchsorted(S.fr, n0 + f)); q = S.fr[m]; a, b = np.cos(S.rot[q]) * S.sc[q], np.sin(S.rot[q]) * S.sc[q]; g = z[k][m] - S.ck[q]; o.append(f'{f}:' + (f'({960 + a * g[0] - b * g[1]:.0f},{540 + b * g[0] + a * g[1]:.0f})' if z['u' + k[1:]][m] and not z['c' + k[1:]][m] else '-') + f'v{vel[m]:.0f}')
    print(k, ' '.join(o))
