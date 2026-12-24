# The ways by ship, kept off the land: where the old line runs over a coast or an island, or hugs it, the ship goes round it, well out at sea; the rest of the way stays as it was.
#   python3 sail.py CLIP [LEG ...]   -> $ATLAS_DATA/atlas/rides/CLIP.LEG.json (lon, lat), as rides.py has them for the trains
import sys, os, json, pickle, numpy as np, shapely, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import film, prep_common as pc, atlas as at
from skimage.graph import route_through_array
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter1d as gf
CLEAR = 13.                                                            # km on the map: so far off the coast, where there is room
def cum(P): return np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
def even(P, d): q = cum(P); u = np.linspace(0, q[-1], max(2, int(q[-1] / d) + 1)); return np.stack([np.interp(u, q, P[:, i]) for i in (0, 1)], 1)
def raster(L, x0, y0, x1, y1, c):
    m = np.zeros((int((y1 - y0) / c) + 1, int((x1 - x0) / c) + 1), np.uint8)
    for i in L.query(shapely.box(x0, y0, x1, y1), predicate='intersects'):
        g = L.geometries[i].intersection(shapely.box(x0 - 9, y0 - 9, x1 + 9, y1 + 9))
        for p in getattr(g, 'geoms', [g]):
            if p.geom_type == 'Polygon': cv2.fillPoly(m, [np.round((np.asarray(r.coords) - (x0, y0)) / c * 16).astype(np.int32) for r in (p.exterior, *p.interiors)], 1, shift=4)
    return m
def off(L, P):
    """the way P (km), with every stretch that is nearer to land than it has to be taken round"""
    P = even(np.asarray(P, float), 3); q = cum(P); room = np.minimum(CLEAR * .8, np.minimum(q, q[-1] - q) * .3)      # (it has to come in to its harbours)
    near = np.array([len(L.query(shapely.Point(p), predicate='dwithin', distance=max(.01, r))) > 0 for p, r in zip(P, room)]); near[[0, -1]] = False
    if not near.any(): return P, 0
    w = 45; b = np.convolve(near, np.ones(2 * w + 1), 'same') > 0; b = np.flatnonzero(np.diff(np.r_[0, b.astype(int), 0])); out, at_ = [], 0
    for a, z in zip(b[::2], b[1::2]):
        z = min(z, len(P) - 1); a = max(0, a - 1); Q = P[a:z + 1]; lo, hi = Q.min(0) - 170, Q.max(0) + 170; c = max(.45, (hi - lo).max() / 1500); m = raster(L, *lo, *hi, c); d = edt(1 - m) * c
        i = lambda p: tuple(np.clip(np.round((p - lo) / c).astype(int)[::-1], 0, np.array(m.shape) - 1)); s, t = i(Q[0]), i(Q[-1]); Y, X = np.ogrid[:m.shape[0], :m.shape[1]]
        e = np.minimum(np.hypot(Y - s[0], X - s[1]), np.hypot(Y - t[0], X - t[1])) * c; k = np.minimum(CLEAR, 2 + e * .3)                                           # room to keep: little by the harbour, more farther out
        cost = 1 + 9 * np.clip(1 - d / k, 0, 1) ** 2 + 400 * (m > 0) * np.clip(e / 6, 0, 1); r = np.array(route_through_array(cost, s, t, fully_connected=True, geometric=True)[0], float)[:, ::-1] * c + lo; r[0], r[-1] = Q[0], Q[-1]
        r = even(r, 1.); D = lambda R: d[tuple(np.clip(np.round((R - lo) / c).astype(int)[:, ::-1], 0, np.array(m.shape) - 1).T)]
        for sg in (22, 14, 9, 6, 4, 2.5, 1.5):                         # as smooth as the room allows
            R = np.stack([gf(np.r_[2 * r[0, j] - r[90:0:-1, j], r[:, j], 2 * r[-1, j] - r[-2:-92:-1, j]] if len(r) > 95 else r[:, j], sg, mode='nearest')[90:90 + len(r)] if len(r) > 95 else gf(r[:, j], sg, mode='nearest') for j in (0, 1)], 1); R[0], R[-1] = r[0], r[-1]; g = cum(R)
            if (D(R)[(g > 8) & (g < g[-1] - 8)] > min(1.2, c * 1.5)).all(): break
        out += [P[at_:a], R]; at_ = z + 1; print(f'   round the land: {len(Q) * 3} km, now {g[-1]:.0f}, smoothed {sg}', flush=True)
    P = even(np.vstack(out + [P[at_:]]), 2.); q = cum(P); room = np.array([L.geometries[i].distance(shapely.Point(p)) for p, i in zip(P, L.nearest(shapely.points(P)))])
    from scipy.ndimage import minimum_filter1d as mn                   # the whole way once more in one line: softly out at sea, less so where land is near
    w = np.minimum(np.clip(gf(mn(room, 15), 8) * 1.1 - 2, 0, 45), np.minimum(q, q[-1] - q) * .4) / 2.; sg = [0, 1.5, 3, 6, 12, 22]; pad = lambda x: np.r_[2 * x[0] - x[90:0:-1], x, 2 * x[-1] - x[-2:-92:-1]]
    G = np.stack([np.stack([gf(pad(P[:, j]), v)[90:-90] if v else P[:, j] for j in (0, 1)], 1) for v in sg]); i = np.clip(np.searchsorted(sg, w, 'right') - 1, 0, len(sg) - 2); t = np.clip((w - np.array(sg)[i]) / (np.array(sg)[i + 1] - np.array(sg)[i]), 0, 1)[:, None]; n = np.arange(len(P)); R = G[i, n] * (1 - t) + G[i + 1, n] * t; R[0], R[-1] = P[0], P[-1]
    return R, len(b) // 2
if __name__ == '__main__':
    c = sys.argv[1]; F = film.Film(c); v = pickle.load(open(f'{at.D}/{F.area}/land.pkl', 'rb')); L = shapely.STRtree([shapely.make_valid(shapely.Polygon(q[0], [r for r in q[1:] if len(r) > 3])) for q in v[max(k for k in v if k < 20)] if len(q[0]) > 3 and np.ptp(q[0], 0).max() > .8]); inv = pc.tr(F.area)[1]; was = F.C.get('leg_was')
    for k, g in enumerate(F.C['legs']):
        if g['mode'] != 'sea' or len(sys.argv) > 2 and str(k) not in sys.argv[2:]: continue
        P, n = off(L, F.path[(F.pd >= g['d0'] - 1e-6) & (F.pd <= g['d1'] + 1e-6)]); f = f"{at.D}/rides/{c}.{was[k] if was else k}.json"; print(c, k, os.path.basename(f), n, 'stretches', flush=True)
        if n: P = np.asarray(shapely.simplify(shapely.LineString(P), .06).coords); json.dump([[round(x, 5) for x in p] for p in np.stack(inv.transform(P[:, 0] * 1000, -P[:, 1] * 1000), 1).tolist()], open(f, 'w'))
