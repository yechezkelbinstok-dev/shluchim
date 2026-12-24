# The Civil War so that it flows (the owner, note 150): who holds what is worked out for every third frame of the clip, each side's land as a distance to its edge, and those distances are evened out over
# about two seconds of film; whoever is deepest at a spot holds it. So a front slides where it used to leap, land that changes hands is walked over from its edge, and nothing comes up or goes at once.
#   python3 flow.py CLIP            -> $S/atlas/fronts/flow_CLIP.pkl {frame: [(who, rings)]}, read by civil.Front
#   python3 flow.py pace            -> civil_pace.json: the date at each frame of the two stretches (cues.war), more frames where more land changes hands
import sys, os, json, pickle, hashlib, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atlas as at, civil
from civil import WHO, ST, day
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1, distance_transform_edt as edt, label
from multiprocessing import Pool
KEY = 3; FAR = 260.; EVEN = 34.; SMALL = 30.                               # frames between two looks; km at which a distance stops counting; frames of evening out; land narrower than twice this is left to its neighbours
ALL = ['Red'] + WHO; HERE = os.path.dirname(os.path.abspath(__file__))
W_ = None
def who(t):
    """who holds each spot (8 km a cell) on a day; what is only a sliver goes to its neighbour"""
    global W_
    W_ = W_ or civil.War(); h = W_.held(t); m = np.zeros(h['Germany'].shape, np.int8)
    for i, w in enumerate(WHO): m[h[w] > 0] = i + 1
    m = m[::2, ::2].copy(); bad = np.zeros(m.shape, bool)
    for i in np.unique(m):
        if i == 0: continue
        d = edt(np.pad(m == i, 1, mode='edge'))[1:-1, 1:-1] * ST * 2; L, n = label(m == i)
        if n: top = np.zeros(n + 1); np.maximum.at(top, L.ravel(), d.ravel()); bad |= (top < SMALL)[L] & (L > 0)
    if bad.any(): j = edt(bad, return_distances=False, return_indices=True); m = m[tuple(j)]
    return m
def dist(t):
    m = who(t); o = np.empty((len(ALL),) + m.shape, np.int16)
    for i in range(len(ALL)):
        a = m == i; o[i] = np.int16(-FAR * 100) if not a.any() else np.clip(np.where(a, edt(a) if not a.all() else 1e3, -edt(~a)) * ST * 2, -FAR, FAR) * 100
    return o
def make(clip, dates):
    """dates: the clip's, one a frame, in days"""
    t = np.asarray(dates, float); on = np.nonzero((t >= civil.A0) & (t < civil.Z0))[0]
    if not len(on): return None
    import cv2; from skimage.measure import find_contours
    fr = np.arange(on[0], on[-1] + KEY, KEY); q = np.round(t[np.minimum(fr, on[-1])], 2); u, inv = np.unique(q, return_inverse=True); W = civil.War()
    with Pool(int(os.environ.get('N', 4))) as p: D = np.stack(p.map(dist, u.tolist(), chunksize=max(1, len(u) // 16 + 1)))
    s = EVEN / KEY; best = None; P = []
    for i in range(len(ALL)): P.append(g1(D[inv, i].astype(np.float32) / 100, s, axis=0, mode='nearest').astype(np.float16))
    P = np.stack(P); o = {}; H, Wd = W.start['Germany'].shape
    for k, f in enumerate(fr):
        a = P[:, k].astype(np.float32); s_ = np.sort(a, 0)[::-1]; R = []
        for i, w in enumerate(ALL):
            if not i: continue
            m = a[i] - np.where(a[i] >= s_[0], s_[1], s_[0])
            if m.max() <= 0: continue
            m = gf(m, 1.1); M = np.float32([[2, 0, .0], [0, 2, .0]]); m = cv2.warpAffine(m, M, (Wd, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            r = [np.float32(np.stack([(c[:, 1] - 1) * ST + W.x0, (c[:, 0] - 1) * ST + W.y0], 1)) for c in find_contours(np.pad(gf(m, 1.), 1, constant_values=-99.), 0.) if len(c) > 8 and abs(np.dot(c[:-1, 0], c[1:, 1]) - np.dot(c[:-1, 1], c[1:, 0])) / 2 * ST * ST > 900]
            if r: R.append((w, r))
        o[int(f)] = R
    pickle.dump(dict(key=key(t), step=KEY, first=int(fr[0]), last=int(fr[-1]), rings=o), open(f'{at.D}/fronts/flow_{clip}.pkl', 'wb'), 4); return o
def key(t): t = np.asarray(t, float); return hashlib.sha1(np.round(t[(t >= civil.A0) & (t < civil.Z0)], 3).tobytes() + open(os.path.join(HERE, 'civil.py'), 'rb').read()).hexdigest()
if __name__ == '__main__':
    import film, names; film.at.Atlas = lambda a: None; film.FRONTS = {}; film.co.PUSH = []; names.plan = lambda F, c=None: [setattr(F, k, {}) for k in ('P', 'PC', 'last')]
    c = sys.argv[1]; import time; z = time.time(); F = film.Film(c); print('film', round(time.time() - z, 1), flush=True); o = make(c, np.array(F.date) / 86400000.); print(c, len(o or ()), 'looks', round(time.time() - z, 1), 's')
