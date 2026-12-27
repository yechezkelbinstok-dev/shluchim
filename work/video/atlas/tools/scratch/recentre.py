# recentre.py PART LOOKS.pkl IN.npz OUT.npz [NAME ...]: note 291. Every stretch in which a country's name stands at one place on the land: the place is found again, so that it is as near the middle of what one sees of its land as one place can be over all the
# moments of the stretch (a camera that stands counts most, and a land that is whole in the picture), clear of his way, the big towns, the captions and the border (landways.costs). It is up from edge to edge as before. Prints what moved: seconds, how far off before and after.
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, names_plan as NP, countries as co, landways as lw, cv2
part = int(sys.argv[1]); R = pickle.load(open(sys.argv[2], 'rb')); Z = dict(np.load(sys.argv[3])); only = sys.argv[5:]; S = NP.Part(part); fr = Z['fr']; K = np.arange(0, S.M, lw.EACH); n0 = [int(v) for v in S.n0]; vel = np.hypot(S.pan, np.abs(S.zoom) * 500); F0 = S.F[0]; PULL = float(os.environ.get('PULL_', 30)); GAP = 2
A_ = np.cos(S.rot[fr]) * S.sc[fr]; B_ = np.sin(S.rot[fr]) * S.sc[fr]; ck = S.ck[fr]
def px(w, m): g = w - ck[m]; return 960 + A_[m] * g[..., 0] - B_[m] * g[..., 1], 540 + B_[m] * g[..., 0] + A_[m] * g[..., 1]
def land(x, y, m): q = A_[m] ** 2 + B_[m] ** 2; return np.stack([ck[m, 0] + (A_[m] * (x - 960) + B_[m] * (y - 540)) / q, ck[m, 1] + (-B_[m] * (x - 960) + A_[m] * (y - 540)) / q], -1)
at = lambda m: (lambda f: (lambda h: f'{S.clips[h]}:{int(f) - n0[h]}')(int(np.searchsorted(n0, f, 'right')) - 1))(fr[m])
def hand(C, n, m):                                                      # (what was settled by hand, landways.py BAND)
    f = fr[m]; h = int(np.searchsorted(n0, f, 'right')) - 1; f = int(f) - n0[h]
    for c_, f0, f1, n_, y0, y1, x0, x1 in lw.BAND:
        if part == 2 and y0 < y1: continue                              # (all but “no name here”: the measure decides)
        if n == n_ and c_ == S.clips[h] and f0 <= f < f1: C[:y0 // 16] += 30; C[y1 // 16:] += 30; C[:, :x0 // 16] += 30; C[:, x1 // 16:] += 30
    return C
yy, xx = np.mgrid[0:54, 0:96]; xx = xx * 20 + 10; yy = yy * 20 + 10; out = []
for i, q in enumerate(co.NAMES):
    key = f'{q[2]}|{q[0]}'.replace('\n', '~')
    if 'u' + key not in Z or (only and not any(q[2].replace('\n', ' ').startswith(n) for n in only)): continue
    w, u, c = Z['w' + key].copy(), Z['u' + key].copy(), Z['c' + key].copy(); up = u & ~c
    t = co.lines(q[2]); W = max(F0.w(v, 'm', q[5], q[6]) for v in t); H = q[5] * 1.35 * len(t) - q[5] * .2
    if len(q) > 7: continue                                            # (GERMANY and NAZI GERMANY: one word stands at one spot, by hand)
    d = np.diff(np.r_[0, up.astype(int), 0]); runs = list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0] - 1)); ch = []
    for a, b in runs:                                                  # (runs at one place belong together)
        if ch and np.hypot(*(w[a] - w[ch[-1][1]])) < 1.5: ch[-1][1] = b; ch[-1][2].append((a, b))
        else: ch.append([a, b, [(a, b)]])
    has = np.array([i in r for r in R]); a_ = np.array([r[i][1].sum() / 255. / 5184. if i in r else 0. for r in R])
    for n, (a, b, rs) in enumerate(ch):
        if np.ptp(w[a:b + 1], 0).max() > 3: continue                      # (a name that drifts with its front)
        lo = ch[n - 1][1] + GAP if n else 0; hi = ch[n + 1][0] - GAP if n + 1 < len(ch) else len(fr) - 1; lo, hi = min(lo, a), max(hi, b); lo, hi = max(lo, a - 150), min(hi, b + 150); ks = [k for k in range((lo + 2) // 3, hi // 3 + 1) if has[k]]
        if len(ks) < 3: continue
        P = []
        for k in ks:
            m = K[k]; r = R[k][i]; n_, lab, st, ce = cv2.connectedComponentsWithStats(np.uint8(r[1] > 100))
            if n_ < 2: P.append(None); continue
            j = 1 + int(st[1:, 4].argmax()); v = lab == j; C_ = hand(r[0].astype(np.float32), q[2], m); wh = 0. if r[2] is None else min(1., r[1].sum() / 255. * 400 / r[2][4]); P.append((m, xx[v].mean(), yy[v].mean(), xx[v].std() * 1.9 + 8, yy[v].std() * 1.9 + 8, wh, C_, vel[max(0, m - 3):m + 4].max(), a_[k], any(x <= m <= y for x, y in rs)))
        P = [p for p in P if p]
        if len(P) < 3: continue
        wt = [(1. if p[7] < 4 else .35 if p[7] < 60 else .12) * (1.5 if p[5] > .8 else 1.) for p in P]; E = lw.edge(W, H, -W / 2)
        def price(G):
            o = np.zeros(len(G)); s = np.zeros(len(G)); 
            for p, g in zip(P, wt):
                X, Y = px(G, p[0]); inn = (X > -W / 2 + 6) & (X < 1920 + W / 2 - 6) & (Y > -H / 2 + 6) & (Y < 1080 + H / 2 - 6); full = (X > W / 2 + 6) & (X < 1914 - W / 2) & (Y > H / 2 + 6) & (Y < 1074 - H / 2)
                C = cv2.remap(p[6], ((X / 16) - .5).astype(np.float32), ((Y / 16) - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).ravel(); e = np.hypot((X - p[1]) / p[3], (Y - p[2]) / p[4]); v = np.minimum(C, 40) + PULL * np.maximum(0, e - .1) ** 2
                o += g * np.where(inn, np.where(full, v, v + (30. if p[7] < 4 else 0.)), (9. if p[7] < 4 else 1.) * min(1., p[8] / .04) if p[9] else (1.5 if p[7] < 4 else .3) * min(1., p[8] / .1)); s += g * np.where(full, e, 0) * p[9]
            for ms in (range(a, lo - 1, -1), range(b, hi + 1)):      # (before and after its stretch it must be out of the picture some time, or its land begins or ends there)
                bad = np.ones(len(G), bool); ms = list(ms)
                if ms[-1] <= 2 or ms[-1] >= len(fr) - 3: continue
                for m_ in ms:
                    if not has[min(len(R) - 1, m_ // 3)]: bad[:] = False; break
                    X, Y = px(G, m_); bad &= (X > -W / 2 - 2) & (X < 1922 + W / 2) & (Y > -H / 2 - 2) & (Y < 1082 + H / 2)
                o += 400. * bad
            return o, s
        cur = w[(a + b) // 2]; ref = P[int(np.argmax([g * (1 + p[8]) for p, g in zip(P, wt)]))][0]; X, Y = np.meshgrid(np.arange(8, 1920, 16.), np.arange(8, 1080, 16.)); G = np.vstack([cur[None], land(X.ravel(), Y.ravel(), ref)])
        if len({round(float(S.sc[fr[p[0]]]), 1) for p in P}) > 2: r2 = max(P, key=lambda p: S.sc[fr[p[0]]])[0]; G = np.vstack([G, land(X.ravel(), Y.ravel(), r2)])
        o, s = price(G); j = int(o.argmin()); X0, Y0 = px(G[j], ref); X, Y = np.meshgrid(X0 + np.arange(-12, 13, 3.), Y0 + np.arange(-12, 13, 3.)); G2 = np.vstack([G[j][None], land(X.ravel(), Y.ravel(), ref)]); o2, s2 = price(G2); j2 = int(o2.argmin()); new = G2[j2]
        gs = max(1e-6, sum(g for g, p in zip(wt, P) if p[9]))
        if o2[j2] > o[0] * .93 - 2 or s2[j2] / gs > s[0] / gs - .03: continue
        def out_(ms):                                                  # (the last moment before, the first after, at which it is out of the picture)
            for m_ in ms:
                X, Y = px(new, m_)
                if not (-W / 2 - 2 < X < 1922 + W / 2 and -H / 2 - 2 < Y < 1082 + H / 2) or not has[min(len(R) - 1, m_ // 3)]: return m_
            return ms[-1]
        lo, hi = out_(range(a, lo - 1, -1)), out_(range(b, hi + 1))
        if n: lo = max(lo, ch[n - 1][1] + 2)
        X1, Y1 = px(cur, ref); X2, Y2 = px(new, ref); w[lo:hi + 1] = new; inn = np.zeros(len(fr), bool); X, Y = px(np.broadcast_to(new, (len(fr), 2)), np.arange(len(fr))); inn[lo:hi + 1] = ((X > -W / 2 - 25) & (X < 1945 + W / 2) & (Y > -H / 2 - 25) & (Y < 1105 + H / 2))[lo:hi + 1]
        keep = np.zeros(len(fr), bool); keep[a:b + 1] = True; ii = np.diff(np.r_[0, inn.astype(int), 0])
        for x, y in zip(np.nonzero(ii == 1)[0], np.nonzero(ii == -1)[0]):
            if not up[x:y].any(): inn[x:y] = False                      # (a land that had no name there before, because only a corner of it shows, gets none now)
        u[lo:hi + 1] = inn[lo:hi + 1]; c[lo:hi + 1] = False
        for m_ in (lo, hi + 1):
            if 0 < m_ < len(fr) and np.hypot(*(w[m_] - w[m_ - 1])) > 1.5 and u[m_ - 1] and u[m_]: c[m_ - 1:m_ + 2] = True
        sec = sum(1 for p in P if p[9]) * .3; gs = sum(g for g, p in zip(wt, P) if p[9]); out.append((o[0] - o2[j2], f'{key.split("|")[0]:<18} {at(a)} to {at(b)} {sec:.0f}s price {o[0]:.0f} -> {o2[j2]:.0f}, off {s[0] / gs:.2f} -> {s2[j2] / gs:.2f}, at {at(ref)}: ({X1:.0f},{Y1:.0f}) -> ({X2:.0f},{Y2:.0f})'))
    Z['w' + key], Z['u' + key], Z['c' + key] = w, u, c
np.savez_compressed(sys.argv[4], **Z); print(len(out), 'moved')
for _, t in sorted(out, reverse=True): print(t)
