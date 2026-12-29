# Borders that were drawn roughly along a river, put on the river itself. Only the rough stretches (long straight pieces) are touched, and only where one river keeps
# them company the whole way: the river's course between the two ends is no long detour and never strays far from the old line. Rivers: HydroRIVERS (as on the map).
import os, sys, pickle, numpy as np, shapely, shapely.ops
from shapely.ops import polygonize, unary_union
import prep_common as pc
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra; from scipy.spatial import cKDTree
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad')
LEAST = {'east': 1.5, 'west': 6}; SMALL = [(29.3, 49.6, 31.6, 51.4, .15), (29.0, 47.2, 30.2, 48.1, .04)]   # and every brook in these boxes (W S E N)
#                                      # m3/s: the smallest stream looked at
def smooth(c, n=1):
    c = np.asarray(c, float)
    if len(c) > 4: k = np.array([1, 2, 3, 2, 1]) / 9; e = np.concatenate([np.repeat(c[:1], 2, 0), c, np.repeat(c[-1:], 2, 0)]); m = np.stack([np.convolve(e[:, d], k, 'valid') for d in (0, 1)], 1); m[0], m[-1] = c[0], c[-1]; c = m
    return c
class Rivers:
    def __init__(s, area):
        f = f'{D}/atlas/{area}/rivernet.pkl'; pc.AREA = area
        if not os.path.exists(f):
            import shapefile, zipfile, glob; W, S_, E, N = pc.BOX[area]; P, L = [], []
            for name in ('eu',):                                       # (America's borders are taken as they are)
                r = shapefile.Reader(glob.glob(f'{D}/coast/rivers_{name}/**/*.shp', recursive=True)[0], encoding='latin1'); A = np.array([q['DIS_AV_CMS'] for q in r.iterRecords(fields=['DIS_AV_CMS'])])
                for i in np.nonzero(A >= min(LEAST[area], .04))[0]:
                    q = r.shape(int(i)); b = q.bbox
                    if b[2] < W or b[0] > E or b[3] < S_ or b[1] > N or (A[i] < LEAST[area] and not any(z[0] < b[0] < z[2] and z[1] < b[1] < z[3] and A[i] >= z[4] for z in SMALL)): continue
                    c = np.array(q.points); x, y = pc.tr(area)[0].transform(c[:, 0], c[:, 1]); L.append(np.stack([x / 1000, -y / 1000], 1))
            pickle.dump(L, open(f, 'wb'), 4)
        L = pickle.load(open(f, 'rb')); X = np.concatenate(L); key = np.round(X, 3); s.P, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel(); n = np.cumsum([0] + [len(l) for l in L]); a = np.concatenate([inv[i:j - 1] for i, j in zip(n, n[1:])]); b = np.concatenate([inv[i + 1:j] for i, j in zip(n, n[1:])])
        w = np.hypot(*(s.P[a] - s.P[b]).T); m = w > 0; s.G = coo_matrix((w[m], (a[m], b[m])), (len(s.P), len(s.P))).tocsr(); s.T = cKDTree(s.P); s.memo = {}
    def way(s, p, q, reach):
        """the river's course from near p to near q, or None: of the nearest spots on each side of the choice, the pair with the shortest course for its closeness"""
        k = (*np.round(p, 2), *np.round(q, 2))
        if k in s.memo: return s.memo[k]
        d = np.hypot(*(p - q)); A, B = s.T.query_ball_point(p, reach), s.T.query_ball_point(q, reach); best = None
        if A and B:
            A = sorted(A, key=lambda i: np.hypot(*(s.P[i] - p))); pick = [];
            for i in A:                                                # (one start for each river nearby)
                if all(np.hypot(*(s.P[i] - s.P[j])) > 1.5 for j in pick): pick.append(i)
                if len(pick) > 5: break
            dist, pre = dijkstra(s.G, directed=False, indices=pick, limit=2.4 * d + 12, return_predecessors=True); B = np.array(B); off = np.hypot(*(s.P[B] - q).T)
            for r, i in enumerate(pick):
                c = dist[r, B] + 3 * off; j = int(c.argmin())
                if not np.isfinite(c[j]): continue
                w = [int(B[j])]
                while w[-1] != i: w.append(int(pre[r, w[-1]]))
                Q = s.P[w[::-1]]; L = shapely.LineString([p, q]); far = shapely.distance(L, shapely.points(Q)).max(); u = np.linspace(0, 1, max(3, int(d)))[:, None]; back = shapely.distance(shapely.LineString(Q) if len(Q) > 1 else shapely.Point(Q[0]), shapely.points(p + (q - p) * u)).max(); cost = far + back + .5 * np.hypot(*(s.P[i] - p)) + .5 * off[j]
                if dist[r, B[j]] < 2.4 * d + 6 and max(far, back) < max(3.2, min(9, .16 * d)) and (best is None or cost < best[0]): best = (cost, Q)
        s.memo[k] = best = None if best is None else best[1]; return best
def snap(l, R, rough=2.2, reach=3.4):
    """a border line (km) with its rough stretches on the river: the new line, and what was changed"""
    l = np.asarray(l, float); d = np.hypot(*np.diff(l, axis=0).T); n = len(d); W = [None] * n
    # (short straight pieces between long ones belong to them)
    for i in range(n):
        if d[i] > rough: W[i] = R.way(l[i], l[i + 1], min(reach, max(1.2, .45 * d[i])))
    if not any(w is not None for w in W): return l, []
    o, ch = [l[0]], []; closed = np.hypot(*(l[0] - l[-1])) < 1e-6
    for i in range(n):
        w = W[i]
        if w is None: o.append(l[i + 1]); continue
        nxt = W[i + 1] if i + 1 < n else None
        if len(o) > 1 and i > 0: o.pop()                               # (the rough corner itself goes; the ends of the line stay where the other borders meet it)
        o += list(smooth(w)); ch.append((l[i], l[i + 1], w))
        if i + 1 == n: o.append(l[-1])
        else: o.append(l[i + 1])                                       # taken off again by the next piece if that is on a river too
    # a corner between a river piece and a plain one: go straight from the river's end
    o = np.array(o); k = np.r_[True, np.hypot(*np.diff(o, axis=0).T) > 1e-6]; o = o[k]
    # loops: where the line comes back to itself, the loop is cut off
    q = shapely.LineString(o)
    if not q.is_simple and not closed:
        T = cKDTree(o); i = 0; out = []
        while i < len(o):
            out.append(o[i]); near = [j for j in T.query_ball_point(o[i], .25) if j > i + 1 and np.hypot(*np.diff(o[i:j + 1], axis=0).T).sum() < 60]; i = max(near) if near else i + 1
        o = np.array(out)
        if np.hypot(*(o[-1] - l[-1])) > 1e-6: o = np.vstack([o, l[-1]])
    return o, ch

# ---- lines set by hand: (from, to, one side, other side, places on the way). A place after '~' is reached along the river, the others by a straight line.
# The first and last places are on the old line, which is taken out between them.
_B75, _VYS = (__import__('json').load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f))) for f in ('border1775.json', 'border_vys.json'))
HAND = [
 # the first partition as it was marked out (border1775.json): up the Dvina to Budilovo, the lines and the rampart to the source of the Drut, down it and the Dnieper to below Gorval
 ('1772-08-05', '1793-07-23', 'Poland', 'Russian Empire', [(29.26, 55.21), '~', (29.7127, 55.112), *map(tuple, _B75['lines'][1:]), *map(tuple, _B75['drut']), '~', (30.533, 52.304)]),
 # Kiev and its strip on the west bank, Russia's from 1686: the Irpin, then the Stuhna by Vasylkiv, to the Dnieper
 ('1686', '1793-07-23', 'Poland', 'Russian Empire', [(30.519, 51.062), '~', (30.48, 50.7), '~', (29.996, 50.249), (30.063, 50.165), '~', (30.798, 50.145), '~', (31.487, 49.827)]),
 # the steppe: down the Dnieper to the Tiasmyn, up it to the Irklei, up that, past the Black Forest (border_vys.json) to the Velyka Vys, down that and the Syniukha to the Bug
 ('1739', '1793-07-23', 'Poland', 'Russian Empire', [(31.797, 49.62), '~', (33.149, 49.109), '~', (32.717, 49.077), *map(tuple, _VYS['irklei'][1:]), *map(tuple, _VYS['on']), (31.67, 48.79), '~', (30.887, 48.776), '~', (30.843, 48.048)]),
 # the second partition, 1793: from Druya on the Dvina by Naroch to Stolbtsy, Nesvizh, Pinsk and Kuniv to the Galician border on the Zbruch
 ('1793-07-23', '1795-10-24', 'Poland', 'Russian Empire', [(26.75, 55.88), '~', (27.45, 55.79), (26.72, 54.93), (26.73, 53.48), (26.67, 53.21), (26.10, 52.11), (26.37, 50.20), (26.19, 49.71)]),
]
def route(R, pts, area):
    """a hand-set line, in km"""
    X = []; river = False
    for q in pts:
        if q == '~': river = True; continue
        p = np.array(pc.ll2(*q, area), float).ravel()
        if river:
            i, j = R.T.query(X[-1])[1], R.T.query(p)[1]; dist, pre = dijkstra(R.G, directed=False, indices=i, return_predecessors=True); w = [int(j)]
            while w[-1] != i: w.append(int(pre[w[-1]]))
            X += list(smooth(R.P[w[::-1]]))
        else: X.append(p)
        river = False
    return np.array(X)

def better(names, geo, day, area, net=[None]):
    """a day's countries (one per name, fitted together, km) with their common borders put on the rivers and the hand-set lines: the same countries, better drawn"""
    if net[0] is None: net[0] = Rivers(area)
    R = net[0]; parts = lambda g: [x for x in getattr(g, 'geoms', [g]) if x.geom_type == 'Polygon' and x.area > 0]
    segs = np.concatenate([np.concatenate([c[:-1], c[1:]], 1) for g in geo for x in parts(g) for r in (x.exterior, *x.interiors) for c in [np.asarray(r.coords)]])
    k = np.where((segs[:, 0] < segs[:, 2]) | ((segs[:, 0] == segs[:, 2]) & (segs[:, 1] <= segs[:, 3])), 1, 0)[:, None]; segs = np.where(k, segs, segs[:, [2, 3, 0, 1]]); u, c = np.unique(segs, axis=0, return_counts=True)
    join = lambda q: [np.asarray(l.coords) for l in getattr(shapely.line_merge(shapely.multilinestrings(q.reshape(-1, 2, 2))), 'geoms', [shapely.line_merge(shapely.multilinestrings(q.reshape(-1, 2, 2)))])] if len(q) else []
    shared, alone = join(u[c > 1]), join(u[c == 1]); E = {tuple(q) for l in alone for q in (l[0], l[-1])}; shared = [x for l in shared for i in [[0] + [j for j in range(1, len(l) - 1) if tuple(l[j]) in E] + [len(l) - 1]] for a, b in zip(i, i[1:]) for x in [l[a:b + 1]]]   # (where another line comes in, the border keeps its point)
    G = dict(zip(names, geo)); new, km, hand = [], 0, []; [shapely.prepare(g) for g in geo]
    todo = []
    for a, b, A, B, pts in HAND:
        if a <= day < b and A in G and B in G and area == 'east': todo.append((A, B, route(R, pts, area)))
    for l in shared:
        q = shapely.LineString(l); m = q.interpolate(.5, normalized=True); cut = []
        for A, B, X in todo:
            if G[A].distance(m) > .01 or G[B].distance(m) > .01: continue
            t0, t1 = q.project(shapely.Point(X[0])), q.project(shapely.Point(X[-1])); d0, d1 = q.distance(shapely.Point(X[0])), q.distance(shapely.Point(X[-1]))
            if d0 > 14 or d1 > 14 or abs(t0 - t1) < 20: continue
            cut.append((min(t0, t1), max(t0, t1), X if t0 < t1 else X[::-1]))
        if not cut: o, ch = snap(l, R); km += sum(np.hypot(*(a - b)) for a, b, _ in ch); new.append(o); continue
        cut.sort(key=lambda x: x[0]); t = 0; o = []
        for a, b, X in cut:
            if a > t + .01: z = np.asarray(shapely.ops.substring(q, t, a).coords); o += list(snap(z, R)[0])
            else: o.append(np.asarray(q.interpolate(a).coords[0]))
            o += list(X); t = b
        z = np.asarray(shapely.ops.substring(q, t, q.length).coords) if q.length > t + .01 else np.asarray(q.interpolate(q.length).coords); o += list(snap(z, R)[0]) if len(z) > 1 else list(z); o = np.array(o); o[0], o[-1] = l[0], l[-1]; new.append(o); hand.append(round(sum(b - a for a, b, _ in cut)))
    if not km and not hand: return names, geo, 0, hand
    F = np.array(list(polygonize(shapely.union_all([shapely.LineString(x) for x in alone + new if len(x) > 1], grid_size=1e-3))));   # (on a grid of a metre: otherwise a line that touches itself comes apart there)
    T = shapely.STRtree(np.array(geo)); own = np.full(len(F), -1); best = np.zeros(len(F))
    P = [(j, x) for j, g in enumerate(geo) for x in parts(g)]; T = shapely.STRtree([x for _, x in P]); fi, pi = T.query(F, predicate='intersects'); ar = shapely.area(shapely.intersection(F[fi], T.geometries[pi])); tot = {}
    for f, q, a in zip(fi, pi, ar): tot[f, P[q][0]] = tot.get((f, P[q][0]), 0) + a
    for (f, j), a in tot.items():
        if a > best[f]: best[f], own[f] = a, j
    keep = best > .3 * shapely.area(F); bad = [(names[j], round(geo[j].area), round(float(shapely.area(F[keep & (own == j)]).sum()))) for j in range(len(geo)) if geo[j].area > 1500 and abs(float(shapely.area(F[keep & (own == j)]).sum()) - geo[j].area) > .06 * geo[j].area + 900 and not hand]
    if bad: print('BAD', day, bad, flush=True)                          # (a country must not get lost, or swallow its neighbour)
    return names, [shapely.coverage_union_all(F[keep & (own == j)]) if (keep & (own == j)).any() else geo[j] for j in range(len(geo))], round(km), hand
