# The countries' names of Part 3: python3 part3_names.py [check] -> names_plan/part3.npz, read by part3.py lands().
# As in Parts 1 and 2 (landways.py; the owner, notes 168-202, 265, 274, 275, 283): each name stands on the land as a town's does, near the middle of what one sees of its land in the views that stand still, off the lakes, the captions, the date, the small maps and the towns, away from the thickest of the dots.
# It goes out and comes in at the picture's edge with its land, slides over the map as good as never, and never comes or goes in a still picture if it can be helped; where its land has no room for it, it is off.
import os, sys, math, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import landways as lw
from scipy.ndimage import uniform_filter1d
STEP, EACH = 6, 3; SMALL = 11.2; Q = lw.Q
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'names_plan', 'part3.npz')
BIG = ('USA', 'SUN', 'CAN', 'CHN', 'BRA', 'AUS', 'RUS', 'IND')
def size(o, room, sc): k = room * sc * .88; e = np.clip((sc - .15) / .7, 0, 1); e = e * e * (3 - 2 * e); return np.minimum((25 if o in BIG else 21) * (1 + .5 * e), k)
class S_: pass
class Land:
    def __init__(s, P): s.P, s.g = P, {}
    def ring(s, l, u):
        k = (l, u)
        if k not in s.g: L = s.P.w.U[l][0][u]; s.g[k] = [([np.asarray(r, np.float32) for r in p], (*np.min(p[0], 0), *np.max(p[0], 0))) for p in L if len(p[0]) > 2]
        return s.g[k]
    def fill(s, G, cx, cy, sc):
        o = np.zeros((1080 // Q, 1920 // Q), np.uint8); w, h = 980 / sc, 560 / sc; k = sc / Q
        for p, b in G:
            if b[0] > cx + w or b[2] < cx - w or b[1] > cy + h or b[3] < cy - h or max(b[2] - b[0], b[3] - b[1]) * k < .7: continue
            cv2.fillPoly(o, [np.round(((r - (cx, cy)) * k + (960 / Q, 540 / Q)).clip(-3000, 3000) * 16).astype(np.int32) for r in p], 1, cv2.LINE_8, 4)
        return o
    def middle(s, o, day, box):
        """the middle of the whole land (landways.centre(); note 287)"""
        import owners as ow; k = o, day, box; s.mid = getattr(s, 'mid', {})
        if k not in s.mid: s.mid[k] = lw.centre([p for u in s.P.w.U[.16][0] if ow.owner(u, day) == o for p, _ in s.ring(.16, u)], box)
        return s.mid[k]
    def lakes(s, l, cx, cy, sc):
        if ('lake', l) not in s.g: s.g['lake', l] = [([np.asarray(r, np.float32) for r in p], (*np.min(p[0], 0), *np.max(p[0], 0)), A) for A, p in s.P.w.lakes[l]]
        return s.fill([(p, b) for p, b, A in s.g['lake', l] if A * sc * sc > 260], cx, cy, sc)
def small(q, o, sc, P, fr):
    """at which looks the name is just getting large enough to be read, or too small for it, because the camera comes closer or goes away"""
    r = [max([v for i, v in q['room'].items() if P.st[i] in {d for m, d in P.mix(int(f)) if m > .5}] or [0]) for f in fr]; z = np.array([float(size(o, a, c)) if a else 0. for a, c in zip(r, sc)]); g = z >= SMALL; g &= ~((o == 'FRA:MAR') & (sc < .42)); return np.r_[False, (g[1:] != g[:-1]) & (z[1:] > 6) & (z[:-1] > 6)]
def grown(q, o, sc, P, fr, F):
    """a name that grows with its land as the camera comes closer, till one can read it, is no fade (part3.py planned()): only what is large enough all the while must not come or go inside the picture (note 285)"""
    b = small(q, o, sc, P, fr); b = np.convolve(b, np.ones(5), 'same')[:len(b)] > 0 if len(b) > 5 else b; F = F.copy(); F[b] = np.minimum(F[b], 30.); return F
def main(check=False):
    exec(os.environ.get('TRY', ''), vars(lw))
    import time, part3 as p3, owners as ow, multiprocessing as mp; t0 = time.time(); P = p3.Part3(); s = S_(); s.fr = np.arange(0, P.n, STEP); M = len(s.fr); cam = np.array([P.cam[f] for f in s.fr], float); sc = cam[:, 2]; K = np.arange(0, M, EACH); G = Land(P)
    zm = np.r_[0, np.abs(np.diff(np.log(sc)))] * 10; pn = np.r_[0, np.hypot(np.diff(cam[:, 0]), np.diff(cam[:, 1])) * sc[1:]] * 10; vel = np.hypot(pn, zm * 500); s.zoom = zm; s.zoom = zm
    I = {}                                                             # (country, words) -> how large its land lets the name be, on each day the map changes
    for o, L in P.lab.items():
        for t, x, y, room, w1, h1, st in L: q = I.setdefault((o, t), dict(room={}, w1=w1, h1=h1)); q['room'].update({i: room for i in st})
    old = np.load(FILE, allow_pickle=False) if check else None; old = {k: old[k] for k in old.files} if check else {}
    global _look
    def _look(m):
        f = int(s.fr[m]); cx, cy, c_ = cam[m]; mix = P.mix(f); wt = {P.st.index(d): v for v, d in mix}; l = P.w.lod(cx, cy, c_); wet = G.lakes(l, cx, cy, c_); own_ = {}; day = max(mix)[1]; R = {}; dry = np.zeros_like(wet)
        for u in P.w.U[l][0]: own_.setdefault(ow.owner(u, day), []).append(u)
        need = {}
        for (o, t), q in I.items():
            r = sum(v for i, v in wt.items() if i in q['room']); 
            if r <= .5: continue
            z = float(size(o, max(v for i, v in q['room'].items() if i in wt), c_))
            if z < SMALL or (o == 'FRA:MAR' and c_ < .42) or (o == 'USA' and (c_ > 1.3 or f < 400)) or (o == 'CAN' and c_ > .16): continue      # (over New York and the country round it nobody needs to be told the country, and the name would stand in Pennsylvania; and Part 2 ends without the name; CANADA only where the whole of it is in the picture, never over Toronto)
            need[o, t] = z
        M_ = {o: G.fill([g for u in us for g in G.ring(l, u)], cx, cy, c_) for o, us in own_.items()}
        for v in M_.values(): dry |= v
        bx = [(b, a) for b, a in P.boxes(f)] + list(P._t); D = P.P[:np.searchsorted(P.F, f)]; al = P.G[:len(D)] > f; D = (D[al] - (cx, cy)) * c_ + (960, 540); D = D[(np.abs(D[:, 0] - 960) < 960) & (np.abs(D[:, 1] - 540) < 540)]; r_ = P.radius(f, c_) + 1.; g = np.zeros((1080 // Q, 1920 // Q), np.float32); g1 = g.copy(); at = np.ix_(np.minimum((np.arange(lw.NY) + .5) * 4, 269).astype(int), ((np.arange(lw.NX) + .5) * 4).astype(int))
        if len(D): i_ = (np.minimum(D[:, 1] / Q, 269).astype(int), np.minimum(D[:, 0] / Q, 479).astype(int)); np.add.at(g, i_, math.pi * r_ * r_); np.add.at(g1, i_, 1.)
        hx, hy = (np.array(p3.xy(*p3.SEVEN)) - (cx, cy)) * c_ + (960, 540); hr = P.ring(c_) + 3; home = f < P.last and abs(hx - 960) < 990 and abs(hy - 540) < 570      # (the red ring in New York)
        L = [q['P'] for q in P.ways if q['a'] - 60 < f < q['c'] + 60]; L_ = np.zeros((1080 // Q, 1920 // Q), np.uint8)      # (the ways drawn on it)
        for q in L: cv2.polylines(L_, [np.round((((np.asarray(q, float) - (cx, cy)) * c_ + (960, 540)) / Q).clip(-3000, 3000)).astype(np.int32)], False, 1)
        for (o, t), z in need.items():
            q = I[o, t]; w, h = q['w1'] * z, z * 1.4 * (1 + t.count('\n')); own = M_.get(o)
            if own is None: continue
            own = own & (1 - wet)
            if not own.any(): continue
            em = .6 * max(q['room'].values()); mid = G.middle(o, day, (q['w1'] * em, 1.4 * em * (1 + t.count('\n')))); mid = mid and ((mid[0] - cx) * c_ + 960, (mid[1] - cy) * c_ + 540, mid[2] * c_, mid[3] * c_, mid[4] * c_ * c_); C = lw.costs(own, 1 - dry, w, h, -w / 2, o in BIG, mid)
            if C is None: continue
            for b, a in bx:
                if a > .02: lw.block(C, *b, w + 16, h + 10, 0, 12.); lw.block(C, *b, w + 80, h + 46, 0, .5)
            bf = lambda a, w, h: cv2.boxFilter(a, -1, (max(1, int(w / Q)) | 1, max(1, int(h / Q)) | 1), normalize=False, borderType=cv2.BORDER_CONSTANT); n = bf(g, w, h * .7) / (w * h * .7); C += (1.3 if o in BIG else 3.2) * np.clip(n[at] / .25, 0, 1.6); n = bf(g1, w + 2 * r_, h * .8 + 2 * r_)[at]; C += 1.6 * np.clip(n - n[C < C.min() + 1.2].min(), 0, 4)      # (the share of it the dots cover, and how many more of them than there must be: where there are few, it stands clear of every one)
            if home: lw.block(C, hx - hr, hy - hr, hx + hr, hy + hr, w, h * .8, 0, 14.)
            if len(L): C += 5. * cv2.dilate(L_, np.ones((max(1, int((h + 8) / Q)) | 1, max(1, int((w + 8) / Q)) | 1), np.uint8))[at]
            if check:
                k = f'{o}|{t}'.replace('\n', '~')
                if 'w' + k not in old: R[o, t] = False, 99., float(C.min()), 0., 0.; continue
                X, Y = (old['w' + k][m] - (cx, cy)) * c_ + (960, 540); x_, y_ = int(np.clip(X // 16, 0, lw.NX - 1)), int(np.clip(Y // 16, 0, lw.NY - 1)); b = [max(0, int(round(v / Q))) for v in (X - w / 2, Y - z * .5, X + w / 2, Y + z * .5)]; a = own[b[1]:b[3] + 1, b[0]:b[2] + 1]; e = (1 - dry)[b[1]:b[3] + 1, b[0]:b[2] + 1]
                R[o, t] = bool(old['u' + k][m]), float(C[y_, x_]), float(C.min()), float((1 - a).mean()) if a.size else 1., float((e * (1 - a)).mean()) if a.size else 1.; continue
            R[o, t] = np.clip(C, 0, 60).astype(np.float16), w, h, cv2.resize(own * 255, (96, 54), interpolation=cv2.INTER_AREA), mid
        return R
    with mp.get_context('fork').Pool(4) as ex: R = ex.map(_look, [int(m) for m in K], chunksize=20)
    if os.environ.get('OWN3') and not check: import pickle; pickle.dump((s.fr[K], [{k: (r[k][3], r[k][4], r[k][1], r[k][2]) for k in r} for r in R]), open(os.environ['OWN3'], 'wb')); return      # (tools/scratch/offcentre3.py: the land one sees of each country at every look)
    print('looked at', round(time.time() - t0, 1), 's', flush=True); spans = lambda b: (lambda d: list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])))(np.diff(np.r_[0, b.astype(int), 0]))
    if check:
        tot = bad = 0
        for k in I:
            V = np.array([r.get(k, (0, 99, 99, 0, 0)) for r in R], float); on = V[:, 0] > 0; tot += on.sum()
            for what, b in (('off its land', on & (V[:, 3] - V[:, 4] > .06)), ('over the sea', on & (V[:, 4] > .15)), ('not in the best place', on & (V[:, 1] > V[:, 2] + 1.2)), ('not named though there is room', ~on & (V[:, 2] < 1.1))):
                for a, e in spans(b):
                    if e - a < (5 if what[:9] != 'not named' else 10): continue
                    bad += (e - a) * (what[:9] != 'not named'); j = a + int(np.argmax(V[a:e, 1] - V[a:e, 2] if 'best' in what else V[a:e, 3])); print(f'{k[1]:24s}'.replace('\n', ' '), f'{what:30s} {s.fr[K[a]]:6d} {(e - a) * .3:5.1f} s  worst {s.fr[K[j]]}  out {V[j, 3]:.2f} sea {V[j, 4]:.2f} cost {V[j, 1]:.1f} best {V[j, 2]:.1f}')
        print('names on the picture', round(tot * .3), 's, at fault', round(bad * .3), 's'); return
    A = np.stack([sc[K], 0 * sc[K], cam[K, 0], cam[K, 1]], 1).copy(); v = np.array([vel[max(0, m - EACH):m + 1].max() for m in K]); u = np.clip((v - 8) / 50, 0, 1); still, zoomed = lw.prices(s, K, v, u); put = {}; o_ = dict(n=np.array(P.n), fr=s.fr); rep = []
    tm = {k: sum(k in r for r in R) for k in I}; ST = {k: [(j, float(r[k][3].mean() / 255), float(r[k][0].min()), float(r[k][3].sum() / 255 * 400 / (r[k][1] * r[k][2]))) for j, r in enumerate(R) if k in r] for k in I}
    for k in sorted(I, key=lambda k: -tm[k] * (3 if k[0] in ('USA', 'SUN', 'RUS', 'ISR') else 1.5 if k[0] in BIG else 1)):
        ks = [j for j in range(len(K)) if k in R[j]]
        if len(ks) < 6: continue
        k0, k1 = ks[0], ks[-1] + 1; C = np.full((k1 - k0, lw.NY, lw.NX), 60., np.float32); has = np.zeros(k1 - k0, bool); wh = np.zeros((k1 - k0, 2)); room = np.zeros(len(K)); own_ = np.zeros((k1 - k0, 54, 96), np.uint8); mids = [None] * (k1 - k0)
        for j in ks: c, w, h, own, mids[j - k0] = R[j].pop(k); C[j - k0] = c; own_[j - k0] = own; has[j - k0] = True; wh[j - k0] = w, h; room[j] = own.sum() / 255. * 400 / (w * h)
        far, want, sure = lw.middling(own_, mids, 0., wh[:, 0], wh[:, 1]); C += far; want = np.maximum(want, np.clip((own_.sum((1, 2)) / 255. / 5184. - .1) / .08, 0, 1))      # (here a close view of one land may stand for a long time between two views of the world: the land is named in it too, if only its middle is not in the picture: JORDAN and ISRAEL round Kfar Chabad)
        for j in ks:
            for b in put.get(j, ()): lw.block(C[j - k0], *b, wh[j - k0, 0] + 18, wh[j - k0, 1] + 10, 0, 14.)
        E = np.stack([lw.edge(a, b, -a / 2) if a else np.zeros((lw.NY, lw.NX), np.float32) for a, b in wh]); m_ = wh.max(0); nd = np.maximum(lw.need(own_, sc[K[k0:k1]]) * want, sure); C = lw.calm(C, E, v[k0:k1], nd, lw.whole(own_, mids)) + (lw.WETS if k[0] in BIG + ('USA', 'SUN', 'RUS') else 0.) * lw.offland(own_, wh[:, 0], wh[:, 1], -wh[:, 0] / 2, sc[K[k0:k1]]); C[~has] = 60.; wm = np.stack([np.interp(np.arange(M), K[k0:k1][has], wh[has][:, j]) for j in (0, 1)]); bx = np.stack([-wm[0] / 2, -wm[1] / 2, wm[0] / 2, wm[1] / 2])
        if k[1] in os.environ.get('DUMP3', '').split(','): FA = grown(I[k], k[0], sc[K[k0:k1]], P, s.fr[K[k0:k1]], lw.fades(own_, has, v[k0:k1], room[k0:k1], np.zeros(k1 - k0))); np.savez('/dev/shm/d3_' + ('MAR0' if k[0] == 'FRA:MAR' else k[1]).replace(' ', '_').replace('\n', '_') + '.npz', C=C.astype(np.float16), A=A[k0:k1], fr=s.fr[K[k0:k1]], has=has, wh=wh, F=FA, away=lw.AWAY / 4. * (.08 + .92 * nd) * np.where(room[k0:k1] > lw.ROOM, 40. if k[0] in BIG else 14., 0.), v=v[k0:k1])
        p, W, _ = lw.way(lw.round_(C), A[k0:k1], still[k0:k1].copy(), has, np.array((-1e9, -1e9, 1., 0.)), np.array((-m_[0] / 2, -m_[1] / 2, m_[0] / 2, m_[1] / 2)), lw.AWAY / 4. * (.08 + .92 * nd) * np.where(room[k0:k1] > lw.ROOM, 40. if k[0] in BIG else 14., 0.), grown(I[k], k[0], sc[K[k0:k1]], P, s.fr[K[k0:k1]], lw.fades(own_, has, v[k0:k1], room[k0:k1], np.zeros(k1 - k0))), zoomed[k0:k1]); on = p >= 0; fz = small(I[k], k[0], sc[K[k0:k1]], P, s.fr[K[k0:k1]])
        for a, b in spans(on):
            if b - a < (10 if fz[max(0, a - 2):a + 2].any() or fz[max(0, b - 2):b + 2].any() else 4) and a + k0 > 0 and b + k0 < len(K): on[a:b] = False      # (no name up for less than three seconds if it grows or shrinks in the picture; one that comes and goes at the edge with its land may pass by)
        if not on.any(): continue
        g = np.zeros((k1 - k0, 2)); g[on] = W[np.nonzero(on)[0], p[on]]; Gk, Ok = np.zeros((len(K), 2)), np.zeros(len(K), bool); Gk[k0:k1], Ok[k0:k1] = g, on; e = lw.even(s, K, Gk, Ok, vel, np.stack([sc, 0 * sc, cam[:, 0], cam[:, 1]], 1), bx); n = f'{k[0]}|{k[1]}'.replace('\n', '~'); o_['w' + n] = np.round(e[0], 2).astype(np.float32); o_['u' + n] = e[1]; rm = [I[k]['room'].get(i, 0.) for i in range(len(P.st))]; o_['r' + n] = np.array(rm, np.float32); o_['h' + n] = np.array((I[k]['w1'], I[k]['h1']), np.float32)
        for j in np.nonzero(Ok)[0]: X, Y = (Gk[j] - A[j, 2:]) * A[j, 0] + (960, 540); w, h = wh[j - k0]; put.setdefault(j, []).append((X - w / 2, Y - h / 2, X + w / 2, Y + h / 2))
        rep.append((k[1].replace('\n', ' '), 'there', round(on.sum() * .3), 'of', round(has.sum() * .3), 's; comes', int((np.diff(np.r_[0, on.astype(int)]) == 1).sum())))
    if os.environ.get('LOOK3'): import pickle; pickle.dump((s.fr[K], v, ST, {k: put.get(k, []) for k in ()}), open(os.environ['LOOK3'], 'wb'))
    np.savez_compressed(FILE, **o_); print('\n'.join(' '.join(map(str, r)) for r in rep)); print('done', round(time.time() - t0, 1), 's', os.path.getsize(FILE) >> 10, 'KB')
if __name__ == '__main__': main('check' in sys.argv)
