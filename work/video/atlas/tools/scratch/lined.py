# lined.py PART CLIPDIR [CLIP ...] : in the finished clips, every half second: does a red or a blue line (or dot) run through a country's or an army's name? Prints the stretches, the longest first.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); import numpy as np, cv2, names_plan as NP, json
p, D, only = int(sys.argv[1]), sys.argv[2], sys.argv[3:]; S = NP.Part(p); J = json.load(open(f'{NP.A}/names_plan/part{p}.json')); fr = S.fr; M = S.M; n0 = [int(v) for v in S.n0] + [10 ** 9]; N = []
for q in S.items:
    if not q['land'] or q['name'].startswith('T’CHUM'): continue
    r = J['lands'].get(str(q['i'])); up = np.zeros(M, bool)
    if not r: continue
    for a, b, *_ in r['on']: up |= (fr >= a) & (fr < b)
    up &= np.asarray(q['on'], bool); b = q['B'][np.asarray(q['bi'], int), 0]; N.append((q['name'].replace('\n', ' '), up, np.stack([np.asarray(q['X'], float) + b[:, 0], np.asarray(q['Y'], float) + b[:, 1], np.asarray(q['X'], float) + b[:, 2], np.asarray(q['Y'], float) + b[:, 3]], 1)))
H = {}
for k, c in enumerate(S.clips):
    if only and c not in only or not os.path.exists(f'{D}/{c}.mp4'): continue
    v = cv2.VideoCapture(f'{D}/{c}.mp4'); ms = [m for m in range(0, M, 5) if n0[k] <= fr[m] < n0[k + 1]]; f = -1
    for m in ms:
        g = int(fr[m]) - n0[k]; im = None
        while f < g - 1: v.grab(); f += 1
        ok, im = v.read(); f += 1
        if not ok: break
        for n, up, B in N:
            if not up[m]: continue
            x0, y0, x1, y1 = [int(t) for t in B[m]]; x0, y0, x1, y1 = max(0, x0 + 3), max(0, y0 + 4), min(1920, x1 - 6), min(1080, y1 - 4)
            if x1 - x0 < 10 or y1 - y0 < 4: continue
            a = im[y0:y1, x0:x1].astype(int); b_, g_, r_ = a[..., 0], a[..., 1], a[..., 2]; u = int(((r_ > 120) & (r_ - g_ > 75) & (r_ - b_ > 70) | (b_ > 115) & (b_ - r_ > 75) & (g_ < 115)).sum())
            if u > 12: H.setdefault((n, c), []).append((g, u, (x0 + x1) // 2, (y0 + y1) // 2))
R = []
for (n, c), L in H.items():
    s = [L[0]]
    for q in L[1:] + [None]:
        if q and q[0] - s[-1][0] <= 60: s.append(q); continue
        w = max(s, key=lambda t: t[1]); R.append(((s[-1][0] - s[0][0] + 30) / 60, n, c, s[0][0], s[-1][0], w)); s = [q]
for t, n, c, a, b, w in sorted(R, reverse=True): print(f'{t:5.1f} s  {n:22s} {c}:{a}-{b}  most {w[1]} px at {w[0]} ({w[2]},{w[3]})')
