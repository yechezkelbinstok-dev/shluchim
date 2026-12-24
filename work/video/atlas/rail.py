# A train ride along the railways that were open that day (OpenHistoricalMap, rail_get.py's tiles).
#   Rail(DIR, '1929-07-30', box).ride([(lon, lat), ...]) -> the line as [(lon, lat), ...] and a report
import json, glob, os, numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra, connected_components
from scipy.spatial import cKDTree

def km(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float); k = np.cos(np.radians((a[..., 1] + b[..., 1]) / 2))
    return 111.2 * np.hypot((a[..., 0] - b[..., 0]) * k, a[..., 1] - b[..., 1])

_W = {}
def ways(d):
    if d not in _W:
        W = {}
        for p in glob.glob(os.path.join(d, '*.json')) + glob.glob(os.path.join(d + '_fill', '*.json')):   # (rail_fill.py, rail_us.py: today's lines, dearer, so only where the old ones are not drawn)
            for r in json.load(open(p)): W[r[0]] = r
        _W[d] = list(W.values())
    return _W[d]

class Rail:
    def __init__(s, d, day, box, avoid=(), extra=()):
        """box: (w, s, e, n); avoid: [(lon, lat, km)] places the ride did not go by; extra: lines the source has not, [[(lon, lat), ...], ...]"""
        P = []; I = []; Jx = []; C = []; ends = []; n = 0; s.day = day
        for i, name, a, b, kind, g in ways(d):
            if kind == 'construction' or (a and a > day[:len(a)]) or (b and b <= day[:len(b)]): continue
            if kind in ('razed', 'abandoned', 'disused') and not b: continue
            q = np.array(g, float); m = (q[:, 0] > box[0]) & (q[:, 0] < box[2]) & (q[:, 1] > box[1]) & (q[:, 1] < box[3])
            if not m.any(): continue
            c = 3.0 if kind == 'narrow_gauge' else 1.5 if kind[:3] == 'osm' else 1.0 if a else 1.15
            P.append(q); k = np.arange(n, n + len(q) - 1); I.append(k); Jx.append(k + 1); C.append(np.full(len(k), c)); ends += [n, n + len(q) - 1]; n += len(q)
        for q in extra:
            q = np.array(q, float); P.append(q); k = np.arange(n, n + len(q) - 1); I.append(k); Jx.append(k + 1); C.append(np.full(len(k), 1.0)); ends += [n, n + len(q) - 1]; n += len(q)
        P = np.concatenate(P); I = np.concatenate(I); Jx = np.concatenate(Jx); C = np.concatenate(C); ends = np.array(ends)
        u, inv = np.unique(np.round(P, 5), axis=0, return_inverse=True); inv = inv.ravel(); s.P = u; I = inv[I]; Jx = inv[Jx]; ends = np.unique(inv[ends])
        W = km(u[I], u[Jx]) * C + 1e-6
        W[(km(u[I], u[Jx]) > 6) & (C < 1.5)] *= 1.9                        # (a rough drawing, straight for miles: today's line is taken where there is one beside it)
        for x, y, r in avoid:
            near = km(u[I], np.array([x, y])) < r; W[near] *= 30
        # (ends that stop just short of the line they join: up to 1.2 km, dear, so only where there is nothing better)
        k0 = np.cos(np.radians(u[:, 1].mean())); X = np.column_stack([u[:, 0] * k0, u[:, 1]]) * 111.2; T = cKDTree(X)
        dd, jj = T.query(X[ends], k=40, distance_upper_bound=1.2); r, c = np.nonzero(np.isfinite(dd) & (dd > 0))
        a = ends[r]; b = jj[r, c]; w = dd[r, c] * 10 + 1
        s.link = set(zip(a.tolist(), b.tolist())) | set(zip(b.tolist(), a.tolist())); real = set(zip(I.tolist(), Jx.tolist())); s.link -= real | {(y, x) for x, y in real}
        I2 = np.concatenate([I, a]); J2 = np.concatenate([Jx, b]); W2 = np.concatenate([W, w])
        A = np.minimum(I2, J2); B = np.maximum(I2, J2); o = np.lexsort((W2, B, A)); A, B, W2 = A[o], B[o], W2[o]; f = np.ones(len(A), bool); f[1:] = (A[1:] != A[:-1]) | (B[1:] != B[:-1])
        s.G = coo_matrix((W2[f], (A[f], B[f])), shape=(len(u), len(u))).tocsr(); s.T = T; s.k0 = k0; s.X = X
        nc, s.comp = connected_components(s.G, directed=False); s.big = np.bincount(s.comp)
    def near(s, q, r=3.0):
        x = np.array([q[0] * s.k0, q[1]]) * 111.2; i = np.array(s.T.query_ball_point(x, r)); 
        if not len(i): d, j = s.T.query(x); return np.array([j]), np.array([d])
        i = i[s.big[s.comp[i]] > 200] if (s.big[s.comp[i]] > 200).any() else i
        d = np.hypot(*(s.X[i] - x).T); o = np.argsort(d)[:400]; return i[o], d[o]
    def ride(s, stops, r=3.0):
        """the shortest way through the stops in turn; each stop's own track is chosen with the way on both sides of it"""
        N = [s.near(q, r) for q in stops]; cost = N[0][1] * 1.5; back = []
        for (i0, _), (i1, d1) in zip(N, N[1:]):
            n = s.G.shape[0]; G = s.G.tocoo()   # (one more point, joined to every track of the stop at what it has cost so far)
            H = coo_matrix((np.concatenate([G.data, cost + 1e-6]), (np.concatenate([G.row, np.full(len(i0), n)]), np.concatenate([G.col, i0]))), shape=(n + 1, n + 1)).tocsr()
            D, pr = dijkstra(H, directed=False, indices=n, return_predecessors=True); back.append(pr); cost = D[i1] + d1 * 1.5
        if not np.isfinite(cost).any(): return None, 'no way'
        j = int(N[-1][0][np.argmin(cost)]); path = [j]
        for pr in back[::-1]:
            while pr[j] != s.G.shape[0]: j = int(pr[j]); path.append(j)
        path = path[::-1]; L = s.P[path]; k = km(L[1:], L[:-1]); jump = [(round(float(v), 2), tuple(np.round(L[i], 3))) for i, v in enumerate(k) if (path[i], path[i + 1]) in s.link and v > 0.15]
        way = sum(km(np.array(a), np.array(b)) for a, b in zip(stops, stops[1:])); off = [round(float(km(L, np.array(q)).min()), 1) for q in stops]
        return L, dict(km=round(float(k.sum())), straight=round(float(way)), jumps=jump, longest=round(float(k.max()) if len(k) else 0, 1), off=off)
