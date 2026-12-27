# hugging.py PART MAPDIR OUT.jpg [MARGIN 14] : every country's name in every view that stands still, on the map as drawn: is another colour (a lake, the sea, another land, a front) under it or nearer than MARGIN px? Prints them, the closest first, and a sheet of cut-outs.
import sys, os, glob; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); import numpy as np, cv2, names_plan as NP, json
p, D, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]; G = int(sys.argv[4]) if len(sys.argv) > 4 else 14; S = NP.Part(p); J = json.load(open(f'{NP.A}/names_plan/part{p}.json')); fr = S.fr; M = S.M; n0 = [int(v) for v in S.n0]
def at(f): k = int(np.searchsorted(n0, f, 'right')) - 1; return S.clips[k], int(f) - n0[k]
C = np.stack([np.asarray(S.ck, float)[fr, 0], np.asarray(S.ck, float)[fr, 1]], 1); sc = np.asarray(S.sc, float)[fr]; v = np.r_[0, np.hypot(*np.diff(C, axis=0).T) * sc[1:] + np.abs(np.diff(np.log(sc))) * 900]; still = v < .6
runs = []; d = np.diff(np.r_[0, still.astype(int), 0]); runs = [(a, b) for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]) if b - a >= 12]
want = {}
for q in S.items:
    if not q['land']: continue
    r = J['lands'].get(str(q['i'])); up = np.zeros(M, bool)
    if not r: continue
    for a, b, *_ in r['on']: up |= (fr >= a) & (fr < b)
    up &= np.asarray(q['on'], bool); b = q['B'][np.asarray(q['bi'], int), 0]; X, Y = np.asarray(q['X'], float), np.asarray(q['Y'], float)
    for a, e in runs:
        for part in np.array_split(np.arange(a, e), max(1, (e - a) // 60)):      # (a front moves while the camera stands: every 6 seconds)
            u = part[up[part]]
            if len(u) < 8: continue
            m = u[len(u) // 2]; B = (X[m] + b[m][0], Y[m] + b[m][1], X[m] + b[m][2], Y[m] + b[m][3])
            if B[2] < 0 or B[0] > 1920 or B[3] < 0 or B[1] > 1080: continue
            want.setdefault(int(fr[m]) // 12 * 12, []).append((q['name'].replace('\n', ' '), B, len(u) * 6 / 60))
R = []; cap = None; cur = None
for f in sorted(want):
    c, g = at(f); fn = f'{D}/{c}.{g // 500 * 500:05d}.mp4'
    if fn != cur: cap = cv2.VideoCapture(fn); cur = fn
    cap.set(1, g % 500); ok, im = cap.read()
    if not ok: continue
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32); lab = cv2.GaussianBlur(lab, (0, 0), 1.2)
    for n, B, s in want[f]:
        x0, y0, x1, y1 = [int(round(t)) for t in B]; X0, Y0, X1, Y1 = max(0, x0 - 40), max(0, y0 - 40), min(1920, x1 + 40), min(1080, y1 + 40); a = lab[Y0:Y1, X0:X1, 1:]; i = lab[max(0, y0):max(1, y1), max(0, x0):max(1, x1), 1:].reshape(-1, 2)
        if not len(i): continue
        med = np.median(i, 0); m = np.uint8(np.hypot(*(a - med).transpose(2, 0, 1)) > 8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); k, L, st, _ = cv2.connectedComponentsWithStats(m)
        for j in range(1, k):
            if st[j, 4] < 250: m[L == j] = 0
        if not m.any(): continue
        yy, xx = np.nonzero(m); dx = np.maximum(np.maximum(x0 - (xx + X0), (xx + X0) - x1), 0); dy = np.maximum(np.maximum(y0 - (yy + Y0), (yy + Y0) - y1), 0); d_ = np.hypot(dx, dy); q = float(d_.min()); u = int((d_ == 0).sum())
        if q < G: R.append((q - u * 1e-3, n, c, g, s, u, im[max(0, y0 - 90):y1 + 90, max(0, x0 - 90):x1 + 90].copy(), (min(x0, 90), min(y0, 90), x1 - x0, y1 - y0)))
R.sort(key=lambda t: t[0]); seen = {}; T = []
for q, n, c, g, s, u, im, b in R:
    k = (n, c); 
    print(f'{max(q, 0):4.0f} px  under {u:5d}  {n:24s} {c}:{g}  {s:.0f} s')
    if len(T) < 60 and sum(1 for z in T if z[1] == k) < 4: cv2.rectangle(im, (b[0], b[1]), (b[0] + b[2], b[1] + b[3]), (0, 0, 200), 1); im = im[:300, :420]; z = np.full((330, 420, 3), 255, np.uint8); z[:im.shape[0], :im.shape[1]] = im; cv2.putText(z, f'{n} {c[:6]}:{g}', (4, 322), 0, .55, (0, 0, 0), 1, cv2.LINE_AA); T.append((z, k))
print(len(R), 'of', sum(len(v) for v in want.values()))
if T: T = [t[0] for t in T]; T += [np.full_like(T[0], 255)] * (-len(T) % 8); cv2.imwrite(out, np.vstack([np.hstack(T[i:i + 8]) for i in range(0, len(T), 8)]))
