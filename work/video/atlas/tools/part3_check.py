# Part 3 looked over by machine: names over each other or off the picture, a date up too short, speed of the camera, captions over names.   python3 tools/part3_check.py
import sys, os, math, collections, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import part3 as p3
P = p3.Part3(); hit = collections.defaultdict(list)
for f in range(0, P.n, 6):
    B = P.boxes(f); T = [(t, a) for t, a in P._t if a > .3 and t[2] > 0 and t[0] < 1920 and t[3] > 0 and t[1] < 1080]; N = [q[0] for q in P.tags if q[4] < f < q[5]]; al = [a for t, a in P._t]
    for i, (t, a) in enumerate(P._t):
        if a < .3 or t[2] < 0 or t[0] > 1920 or t[3] < 0 or t[1] > 1080: continue
        if t[0] < 0 or t[2] > 1920 or t[1] < 0 or t[3] > 1080: hit['off the edge', N[i]].append(f)
        for j, (u, b) in enumerate(P._t):
            if j > i and b >= .3 and min(t[2], u[2]) - max(t[0], u[0]) > 2 and min(t[3], u[3]) - max(t[1], u[1]) > 4: hit['over each other', N[i] + ' / ' + N[j]].append(f)
        for k, (b, m) in enumerate(B):
            if m > .3 and min(t[2], b[2]) - max(t[0], b[0]) > 2 and min(t[3], b[3]) - max(t[1], b[1]) > 2: hit['under text or a small map', N[i]].append(f)
for k, v in hit.items(): print(*k, v[0], '-', v[-1], f'({len(v) * 6} frames)')
r = 0; L = []
for f in range(1, P.n + 1):
    if f == P.n or P.DS[f] != P.DS[r]: L.append((f - r, r, P.DS[r][1])); r = f
print('dates', len(L), 'shortest', sorted(L)[:12])
c = P.cam; d = np.hypot(np.diff(c[:, 0]), np.diff(c[:, 1])) * c[1:, 2]; z = np.abs(np.diff(np.log(c[:, 2]))); print('fastest pan px/frame', round(d.max(), 1), 'at', d.argmax(), 'fastest zoom %/frame', round(100 * z.max(), 2), 'at', z.argmax())
for a, b in zip(P.caps, P.caps[1:]):
    if b['f0'] < a['f1']: print('two captions at once', a['text'][:40], b['f0'], a['f1'])
