# The Civil War so that it flows (the owner, note 150): who holds what is worked out for every third frame of the clip, each side's land as a distance to its edge, and those distances are evened out over
# about two seconds of film; whoever is deepest at a spot holds it. So a front slides where it used to leap, land that changes hands is walked over from its edge, and nothing comes up or goes at once.
#   python3 warflow.py CLIP            -> $S/atlas/fronts/flow_CLIP.pkl {frame: [(who, rings)]}, read by civil.Front
#   python3 warflow.py pace            -> civil_pace.json: the date at each frame of the two stretches (cues.war), more frames where more land changes hands
import sys, os, json, pickle, hashlib, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atlas as at, civil
from civil import WHO, ST, day
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1, distance_transform_edt as edt, label
from multiprocessing import Pool
KEY = 3; FAR = 260.; EVEN = 34.; SMALL = 30.                               # frames between two looks; km at which a distance stops counting; frames of evening out; land narrower than twice this is left to its neighbours
ALL = ['Red'] + WHO + ['Old']; HERE = os.path.dirname(os.path.abspath(__file__))
W_ = None; SOFT = 45.                                                      # km: how much the day a place is taken is evened out against its neighbours (no town falls as an island far behind the lines)
def war():
    w = civil.War(); w.old = gf(w.old, 30 / ST)
    import fronts as fr; G = civil.Grid(); src = np.zeros(w.old.shape, bool)
    for n in ('Petrograd', 'Moscow'): x, y = G.px([civil.TOWN[n]])[0].astype(int); src[y - 3:y + 4, x - 3:x + 4] = True
    k = ST / fr.ST; w.old = fr.march(w.old, src, 260. / k); end = w.old >= np.quantile(w.old, .985)
    for n in ('Simferopol', 'Yekaterinodar', 'Grozny', 'Astrakhan'): x, y = G.px([civil.TOWN[n]])[0].astype(int); end[y - 3:y + 4, x - 3:x + 4] = True      # (Crimea, the Kuban and the Caucasus end each by itself, January to March 1918: with Bessarabia as the one end of it all, the whole south went on 24 December in one leap; the owner, note 270)
    w.old = fr.close(w.old, end, 400. / k)      # (the Reds come on from Petrograd and Moscow, and leave no round spot of the old Russia standing behind them)
    w.F = [(a, gf(T, SOFT / ST) if np.ptp(T) else T, I, b) for a, T, I, b in w.F]; return w
SMALLS = ('Romania', 'Lithuania', 'Latvia', 'Estonia'); O_ = {}
def own(w):
    if w not in O_: G = civil.Grid(); O_[w] = civil.mask(G, w, '1921-04-10') | ~civil.mask(G, 'Soviet', '1917-12-06')
    return O_[w]
def rostov():
    """30 km round Taganrog, Rostov and Bataisk, but not by Novocherkassk, which the Cossacks had"""
    if 'R' not in O_:
        G = civil.Grid(); y, x = np.mgrid[:G.H, :G.W]; q = {n: G.px([civil.TOWN[n]])[0] for n in ('Taganrog', 'Rostov', 'Bataisk', 'Novocherkassk')}; d = lambda c: np.hypot(x - c[0], y - c[1]) * ST
        O_['R'] = np.minimum.reduce([d(q['Taganrog'] * (1 - u) + q['Rostov'] * u) for u in np.linspace(0, 1, 9)] + [d(q['Bataisk'])]) < 30; O_['R'] &= d(q['Rostov']) < d(q['Novocherkassk']) * 1.5
    return O_['R']
def notukr():
    """Crimea south of Perekop, and the land east of the Sea of Azov, south of Rostov"""
    if 'U' not in O_: G = civil.Grid(); O_['U'] = G.fill([(32.0, 46.12), (33.6, 46.12), (34.6, 46.0), (35.3, 45.75), (36.6, 45.6), (36.8, 44.0), (32.0, 44.0)]) | G.fill([(37.2, 46.4), (38.2, 46.95), (39.2, 47.12), (42.0, 47.1), (42.0, 43.0), (36.7, 43.5), (36.7, 45.6)])
    return O_['U']
def suvalk():
    if 'S' not in O_: G = civil.Grid(); O_['S'] = G.fill([(22.2, 53.6), (22.2, 54.7), (24.1, 54.7), (24.1, 53.6)]) & ~civil.mask(G, 'Lithuania', '1921-04-10') if hasattr(G, 'fill') else None
    return O_['S']
def bessarabia():
    if 'B' not in O_: G = civil.Grid(); O_['B'] = civil.mask(G, 'Romania', '1918-11-12') & civil.mask(G, 'Soviet', '1917-12-06')
    return O_['B']
def galicia():
    """what Poland had in 1921 and Russia never did, and 16 km over"""
    if 'G' not in O_: G = civil.Grid(); O_['G'] = edt(~(civil.mask(G, 'Poland', '1921-04-10') & ~civil.mask(G, 'Soviet', '1917-12-06'))[::2, ::2]) <= 2
    return O_['G']
def past():
    """past the land the war is on (the sea, East Prussia, Hungary) every spot goes with the nearest spot of that land, so a line runs straight on over the border, which cuts it"""
    if 'P' not in O_: G = civil.Grid(); O_['P'] = tuple(edt(~(civil.mask(G, 'Soviet', '1917-12-06') | civil.mask(G, 'Poland', '1921-04-10'))[::2, ::2], return_distances=False, return_indices=True))
    return O_['P']
def who(t):
    """who holds each spot (8 km a cell) on a day; what is only a sliver goes to its neighbour"""
    global W_
    W_ = W_ or war(); h = W_.held(t); m = np.zeros(h['Germany'].shape, np.int8)
    for i, w in enumerate(WHO):
        if w in SMALLS: h[w] = np.where(own(w), h[w], -8)                # (Lithuania, Latvia and Estonia only inside their own borders: Lithuania had Vilna in 1919 here, over Poland, and the map cut it off there, so it stayed red)
        m[h[w] > 0] = i + 1
    if t < civil.day('1918-04-01'):
        m[(m == 0) & (t < W_.old)] = 1 + len(WHO)      # (Russia's still: the Reds have not come to have it yet)
        m[bessarabia() & (m == 0)] = 1 + len(WHO)                          # (Bessarabia: the old Russia's until the Romanians come, January to March 1918)
    if civil.day('1917-11-20') <= t < civil.day('1918-02-18'):           # (between the Germans' line and the Ukraine: the Ukraine's, not a thin strip of something else)
        u = 1 + WHO.index('Ukraine'); G = civil.Grid(); f = np.isin(m, (0, 1 + len(WHO))) & ~bessarabia() & civil.mask(G, 'Soviet', '1917-12-06') & (np.arange(m.shape[0])[:, None] > G.px([(27., 52.)])[0, 1])
        if (m == u).any(): q = m == u; f &= (edt(~q) * ST < 110) & (edt(m != 1 + WHO.index('Germany')) * ST < 110); L, n = label(q | f); m[f & np.isin(L, np.unique(L[q]))] = u      # (only what hangs together with it)
    if civil.day('1918-11-01') <= t < civil.day('1919-08-25'): m[suvalk() & (m == 0)] = 1 + WHO.index('Germany')          # (the corner by Suvalk: the Germans were there until August 1919)
    if (m == 1 + WHO.index('Ukraine')).any(): z = notukr() & (m == 1 + WHO.index('Ukraine')); m[z] = (1 + WHO.index('White')) if t > civil.day('1918-11-01') else np.where(t < W_.old, 1 + len(WHO), 0)[z]     # (never the Ukraine's: Crimea and the Kuban's shore)
    if civil.day('1918-05-08') <= t < civil.day('1918-11-28'): m[rostov() & np.isin(m, (0, 1 + WHO.index('White')))] = 1 + WHO.index('Germany')     # (the Germans in Rostov, with enough land round it to see: the line ran on the dot itself, while the caption tells of them)
    m = m[::2, ::2][past()].copy()
    bad = np.zeros(m.shape, bool)
    for i in np.unique(m):
        if i == 0: continue
        d = edt(np.pad(m == i, 1, mode='edge'))[1:-1, 1:-1] * ST * 2; L, n = label(m == i)
        if n: top = np.zeros(n + 1); np.maximum.at(top, L.ravel(), d.ravel()); bad |= (top < SMALL)[L] & (L > 0)
    if bad.any(): j = edt(bad, return_distances=False, return_indices=True); m = m[tuple(j)]
    g, old = 1 + WHO.index('Germany'), 1 + len(WHO)
    if t < civil.day('1918-11-12'): m[galicia() & np.isin(m, (0, old))] = g         # (Galicia was Austria's own until November 1918, and nothing of this is drawn in it: the line runs over the border, which cuts it)
    elif not civil.day('1920-07-01') <= t < civil.day('1920-10-20'):    # (eastern Galicia, never Russia's: the Red Army was in it only then; before and after it is whoever's stands nearest, else it lay there without a colour)
        r = galicia() & np.isin(m, (0, g)); ok = np.isin(m, [1 + WHO.index(w) for w in ('Ukraine', 'Poland')])
        if r.any() and ok.any(): j = edt(~ok, return_distances=False, return_indices=True); m[r] = m[tuple(j)][r]
    return m
def lands():
    """the land each of the four may cover, 8 km a cell: Lithuania's, Latvia's, Estonia's, and for Romania Bessarabia"""
    if 'L' not in O_: G = civil.Grid(); O_['L'] = {w: (civil.mask(G, w, '1921-04-10') if w != 'Romania' else civil.mask(G, w, '1918-11-12') & civil.mask(G, 'Soviet', '1917-12-06'))[::2, ::2] for w in SMALLS}; O_['N'] = {w: edt(edt(q) <= 3, return_indices=True) for w, q in O_['L'].items()}; O_['home'] = civil.mask(G, 'Romania', '1917-12-06')[::2, ::2]
    return O_['L'], O_['N']
def under(m):
    """the four small ones lie over the rest and run on past their borders, which cut them (from 24 km inside, since the fronts were drawn a little short of the borders; so no strip of another colour is left along a border, and no second line); under them the others run on"""
    L, N = lands(); s = {}
    for w in SMALLS:
        d, j = N[w]; b = (m == 1 + WHO.index(w)); q = b[tuple(j)]; s[w] = q | (O_['home'] & (d * ST * 2 > 90)) if w == 'Romania' and q.any() else q
    b = np.isin(m, [1 + WHO.index(w) for w in SMALLS]); return (m[tuple(edt(b, return_distances=False, return_indices=True))] if b.any() else m), s
STEP = 20.                                                                  # km a front may go between two looks (about 5 px a frame)
def walk(m):
    """every side's land grows only from its own edge, STEP at a look: land that goes over in one day (Galicia on 12 November 1918, the strip between the Ukraine and the Germans in 1917) was filled in in three frames;
    a side that comes up where it had nothing begins from the deepest spot of its land. The spots that cannot be reached yet stay with whoever had them"""
    P = past(); I = np.indices(m[0].shape); out = (P[0] != I[0]) | (P[1] != I[1]); m = np.where(out, -1, m); o = [m[0].copy()]      # (only over the land the war was on: past it every spot goes with the nearest of that land, below; else a side came walking in from the sea)
    for k in range(1, len(m)):
        a, b = o[-1], m[k]; n = a.copy(); w = a != b
        if w.any():
            for i in np.unique(b[w]):
                h = a == i; T = b == i; d = edt(~h) * ST * 2 if h.any() else np.full(a.shape, 1e9); L, c = label(T); has = np.zeros(c + 1, bool)
                has[np.unique(L[T & (d <= STEP)])] = True; n[w & T & (d <= STEP)] = i
                if not has[1:].all():
                    e = edt(np.pad(T, 1, mode='edge'))[1:-1, 1:-1]
                    for q in np.nonzero(~has)[0]:
                        if q: y, x = np.unravel_index(np.argmax(np.where(L == q, e, 0)), T.shape); yy, xx = np.ogrid[:T.shape[0], :T.shape[1]]; n[(L == q) & (np.hypot(yy - y, xx - x) <= 1.5)] = i
        o.append(n)
    return np.stack(o)[:, P[0], P[1]]
def dist(m):
    m, s = under(m); o = np.empty((len(ALL),) + m.shape, np.int16)
    for i, w in enumerate(ALL):
        a = s[w] if w in s else m == i; o[i] = np.int16(-FAR * 100) if not a.any() else np.clip(np.where(a, edt(a) if not a.all() else 1e3, -edt(~a)) * ST * 2, -FAR, FAR) * 100
    return o
def held(p, u, clip, k):
    """who() for all the days, kept (it takes most of the time); a new one when the dates, civil.py or who() itself change"""
    import inspect; k = hashlib.sha1((k + inspect.getsource(who) + inspect.getsource(war) + inspect.getsource(notukr) + inspect.getsource(rostov)).encode()).hexdigest()[:12]; f = f'/dev/shm/who_{clip}_{k}.npy'
    if not os.path.exists(f): np.save(f, np.stack(p.map(who, u.tolist(), chunksize=max(1, len(u) // 16 + 1))))
    return np.load(f)
def make(clip, dates):
    """dates: the clip's, one a frame, in days"""
    t = np.asarray(dates, float); on = np.nonzero((t >= civil.A0) & (t < civil.Z0))[0]
    if not len(on): return None
    import cv2; from skimage.measure import find_contours
    fr = np.arange(on[0], on[-1] + KEY, KEY); q = np.round(t[np.minimum(fr, on[-1])], 2); u, inv = np.unique(q, return_inverse=True); W = civil.War()
    with Pool(int(os.environ.get('N', 4))) as p:
        M = held(p, u, clip, key(t)); print('who', flush=True); M = walk(M[inv]); D = np.empty((len(M), len(ALL)) + M.shape[1:], np.int16)
        for k, r in enumerate(p.imap(dist, M, chunksize=8)): D[k] = r
    global P_, FR, WX; s = EVEN / KEY; P_ = D.view(np.float16); FR = fr; WX = (W.x0, W.y0, *W.start['Germany'].shape)
    for i in range(len(ALL)): P_[:, i] = g1(D[:, i].astype(np.float32) / 100, s, axis=0, mode='nearest')      # (in the same memory: 3.5 GB for the Rebbe Rashab's clip, not three times that)
    al = np.arange(on[0], on[-1] + 1)
    with Pool(int(os.environ.get('N', 4))) as p: R = p.map(rings, al.tolist(), chunksize=len(al) // 32 + 1)
    pickle.dump(dict(key=key(t), rings=dict(zip(al.tolist(), R))), open(f'{at.D}/fronts/flow_{clip}.pkl', 'wb'), 4); return al
def rings(f):
    """who stands where on one frame, as outlines (between two looks the distances run on evenly)"""
    import cv2; from skimage.measure import find_contours
    k = min((f - FR[0]) // KEY, len(FR) - 2); u = np.float32((f - FR[k]) / KEY); a = P_[k].astype(np.float32) * (1 - u) + P_[k + 1].astype(np.float32) * u; big = [i for i, w in enumerate(ALL) if w not in SMALLS]; s_ = np.partition(a[big], -2, 0)[-2:]; o = []; x0, y0, H, Wd = WX; M = {}
    for i, w in enumerate(ALL):
        m = a[i] * 2 if w in SMALLS else a[i] - np.where(a[i] >= s_[1], s_[0], s_[1])
        if m.max() > 0: M[w] = gf(cv2.warpAffine(gf(m, 1.1), np.float32([[2, 0, 0], [0, 2, 0]]), (Wd, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 1.)
    B = [w for w in M if w not in SMALLS]
    for w in ALL[1:]:
        if w not in M: continue
        m = M[w] if w in SMALLS or len(B) < 2 else M[w] - np.max([M[v] for v in B if v != w], 0)      # (every spot is somebody's: no gap where three sides meet)
        r = [np.float32(np.stack([(c[:, 1] - 1) * ST + x0, (c[:, 0] - 1) * ST + y0], 1)) for c in find_contours(np.pad(m, 1, constant_values=-99.), 0.) if len(c) > 8 and abs(np.dot(c[:-1, 0], c[1:, 1]) - np.dot(c[:-1, 1], c[1:, 0])) / 2 * ST * ST > 600]
        if r: o.append((w, r))
    return o
def _war(): return open(os.path.join(HERE, 'civil.py'), 'rb').read().split(b'\nclass Front:')[0]      # (the war itself, without how it is drawn)
def key(t): t = np.asarray(t, float); return hashlib.sha1(np.round(t[(t >= civil.A0) & (t < civil.Z0)], 3).tobytes() + _war()).hexdigest()
def rate(d): a, b = who(d), who(d + 1.); return float((a != b)[SEE].sum() * (2 * ST) ** 2)
SEE = np.s_[:, :]
def pace(d0, d1, n, still=.3, first=None):
    """a date for each of n frames: more of them where more land changes hands"""
    d = np.arange(day(d0), day(d1), 1.)
    k = f'{at.D}/fronts/rate_{d0}_{hashlib.sha1(_war()).hexdigest()[:8]}.npy'
    if os.path.exists(k): A = np.load(k)
    else:
        with Pool(int(os.environ.get('N', 4))) as p: A = np.array(p.map(rate, d.tolist(), chunksize=len(d) // 16 + 1))
        np.save(k, A)
    B = g1(A, 5., mode='nearest'); w = B + still * B.mean()
    if first: m = d < day(first[0]); w[m] = w[m].mean() * .5 + w[m] * .5; w[m] *= first[1] / (n - first[1]) * w[~m].sum() / w[m].sum()      # (so many frames for the days up to then)
    c = np.r_[0, np.cumsum(w)]; x = np.interp(np.linspace(0, c[-1], n), c, np.r_[d, d[-1] + 1]); return g1(x, 14., mode='nearest'), A
if __name__ == '__main__' and sys.argv[1] == 'pace':
    import time; z = time.time(); o = {}
    for clip, a, b, n, first in (('rashab', '1917-11-06', '1920-02-25', 3020, ('1918-02-18', 900)), ('frierdiker_rebbe', '1920-04-15', '1920-11-22', 860, None)):
        x, A = pace(a, b, n, first=first); o[clip] = [[int(k), str(np.datetime64(int(x[k] * 864e5), 'ms'))[:16]] for k in [*range(0, n - 1, 15), n - 1]]; print(clip, [(k, d[:10]) for k, d in o[clip][::6]], round(time.time() - z, 1), flush=True)
    json.dump(o, open(os.path.join(HERE, 'civil_pace.json'), 'w')); sys.exit()
if __name__ == '__main__':
    import film, names; film.at.Atlas = lambda a: None; film.FRONTS = {}; film.co.PUSH = []; film.Film.plan = lambda s: None; names.plan = lambda F, c=None: [setattr(F, k, {}) for k in ('P', 'PC', 'last')]
    c = sys.argv[1]; import time; z = time.time(); F = film.Film(c); print('film', round(time.time() - z, 1), flush=True); o = make(c, np.array(F.date) / 86400000.); print(c, 0 if o is None else len(o), 'frames', round(time.time() - z, 1), 's')
