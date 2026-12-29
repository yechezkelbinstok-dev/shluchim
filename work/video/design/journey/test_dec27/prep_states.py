# The countries of an area fitted together for every date from A to Z: no gaps, no overlaps, no scraps, each border once and ending at the coast.
#   python3 prep_states.py AREA FROM TO    -> atlas/AREA/states/N.pkl {fills: {lod: [(country, polys)]}, lines: {lod: [lines]}} and states.json [[from, to, N], ...]
import sys, os, json, pickle, time, numpy as np, shapely, multiprocessing as mp; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_common as pc, borders as bo, countries as co
import shapely.ops
from shapely.ops import polygonize, unary_union
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); O = D + '/ohm'; AREA = sys.argv[1]; pc.AREA = AREA; B = pc.BOX[AREA]; A0, Z0 = sys.argv[2:4]; LOD = {k: t[0] if isinstance(t, tuple) else t for k, t in pc.LOD[AREA].items()}; MID, NEAR = {'east': (2.6, 5.5), 'west': (1.3, 3.2)}[AREA]
OUT = os.environ.get('STATES_OUT') or f'{D}/atlas/{AREA}/states'; CACHE = f'{D}/atlas/{AREA}/rel'; VIEW = shapely.segmentize(shapely.box(*B), 0.25); parts = lambda g: [x for x in getattr(g, 'geoms', [g]) if x.geom_type == 'Polygon' and x.area > 0]
def shape_of(i):
    """a country's land on one relation, by the even-odd rule over its ways (they often meet without a common point), in km, cut to the area"""
    p = f'{CACHE}/{i}.pkl'
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    e = json.load(open(f'{O}/rel/{co.INSTEAD.get(i, i)}.json')); b = e.get('bounds'); r = None
    if not b or b['maxlon'] < b['minlon'] or not (b['minlon'] > B[2] or b['maxlon'] < B[0] or b['minlat'] > B[3] or b['maxlat'] < B[1]):   # (Russia's box runs past the date line)
        L = [np.array([(q['lon'], q['lat']) for q in m['geometry'] if q]) for m in e.get('members', []) if m['type'] == 'way' and m.get('geometry') and m.get('role') in ('outer', 'inner', '')]
        L = [np.asarray(shapely.simplify(shapely.LineString(l), 0.0002 if AREA == 'east' or (l[:, 0].max() > 30 and l[:, 1].min() < 36) else 0.0007).coords) for l in L if len(l) > 1]   # (each line on its own, so two neighbours keep the same one)
        if L:
            S = np.concatenate([np.concatenate([l[:-1], l[1:]], 1) for l in L]); n = unary_union([shapely.LineString(l) for l in L]); K = []
            for f in polygonize(n):
                if f.bounds[0] > B[2] or f.bounds[2] < B[0] or f.bounds[1] > B[3] or f.bounds[3] < B[1]: continue
                q = f.representative_point(); y0, y1 = S[:, 1], S[:, 3]; m = (y0 > q.y) != (y1 > q.y); s = S[m]; x = s[:, 0] + (q.y - s[:, 1]) * (s[:, 2] - s[:, 0]) / (s[:, 3] - s[:, 1])
                if (x > q.x).sum() % 2: K.append(f)
            r = shapely.make_valid(unary_union(K)).intersection(VIEW) if K else None; r = pc.pr(shapely.make_valid(r)).buffer(0) if r is not None and not r.is_empty else None
    os.makedirs(CACHE, exist_ok=True); pickle.dump(r, open(p, 'wb'), 4); return r
def weight(r):
    g = shape_of(r[0])
    if g is None: return 0, 0
    return g.area, g.area if AREA != 'east' or r[2] > '1866' else shapely.clip_by_rect(g, -950, -5000, 9000, 9000).area   # (before 1866 nothing west of Berlin is ever in the picture)
def unoccupied(F):
    """the part of France the armistice of 1940 left free, by the surveyed line (demarcation_1940.geojson)"""
    from shapely.geometry import shape as shp; l = shp(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demarcation_1940.geojson')))['features'][0]['geometry']); l = shapely.ops.linemerge(l) if l.geom_type != 'LineString' else l; q = np.array(l.coords)[:, :2]
    q = q if abs(q[0, 0] + 1.3113) < .4 else q[::-1]; l = pc.pr(shapely.LineString(np.vstack([[(-1.6, 41.9), (-1.45, 42.6)], q, [(6.15, 46.3), (6.5, 46.47), (6.9, 46.5), (7.6, 46.9), (8.4, 47.2)]]))); o = []
    pts = [shapely.Point(*pc.pr(shapely.Point(p)).coords[0]) for p in ((4.835, 45.76), (1.444, 43.6), (3.426, 46.128), (7.2, 43.75), (9.1, 42.2))]
    for g in polygonize(unary_union([shapely.boundary(F), l])):
        if g.representative_point().within(F) and (any(g.contains(p) for p in pts) or g.centroid.y > pts[3].y - 60): o.append(g)      # (with the islands of the south, and Algeria)
    return shapely.make_valid(unary_union(o))
LAND = None
def merged(S):
    """segments (n, 4) used by two countries -> lines"""
    if not len(S): return []
    k = np.where((S[:, 0] < S[:, 2]) | ((S[:, 0] == S[:, 2]) & (S[:, 1] <= S[:, 3])), 1, 0)[:, None]; S = np.where(k, S, S[:, [2, 3, 0, 1]]); u, c = np.unique(S, axis=0, return_counts=True); u = u[c > 1]
    if not len(u): return []
    m = shapely.line_merge(shapely.multilinestrings(u.reshape(-1, 2, 2))); return [np.asarray(l.coords) for l in getattr(m, 'geoms', [m])]
def segs(P): return np.concatenate([np.concatenate([c[:-1], c[1:]], 1) for g in P for x in parts(g) for r in (x.exterior, *x.interiors) for c in [np.asarray(r.coords)]] or [np.zeros((0, 4))])
def one(a):
    global LAND
    n, day, ids = a; t0 = time.time()
    if os.path.exists(f'{OUT}/{n}.pkl'): return n, 'done before'
    if LAND is None: LAND = [shapely.make_valid(shapely.Polygon(q[0], [r for r in q[1:] if len(r) > 3])) for q in pickle.load(open(f'{D}/atlas/{AREA}/land.pkl', 'rb'))[NEAR] if len(q[0]) > 60]; LAND = shapely.STRtree([x for g in LAND for x in parts(g)])
    T = {}; tick = [time.time()]
    def lap(k): T[k] = round(time.time() - tick[0], 1); tick[0] = time.time()
    G = {}
    for i, nm in ids:
        g = shape_of(i)
        if g is not None: G.setdefault(nm if day > '1918-10-30' and nm in co.HABS else co.GROUP.get(nm, nm), []).append(g)
    G = {k: unary_union(v) if len(v) > 1 else v[0] for k, v in G.items()}
    if 'Holy Roman Empire' in G and day < '1805-12-26':                          # the Habsburg lands inside the Empire (Austria, Bohemia, Moravia)
        h = shape_of(co.AUSTRIA_1816)
        if h is not None: G['Austria'] = unary_union([G.get('Austria', shapely.Polygon()), h.intersection(G['Holy Roman Empire'])])
    for nm, f, t, why, P in co.PATCH:                                      # corrections by hand: land given to a country for a time
        if f <= day < t: P = pc.pr(shapely.Polygon(P)); G = {k: v.difference(P) for k, v in G.items()}; G[nm] = unary_union([G.get(nm, shapely.Polygon()), P])
    G = co.taken(G, day, shape_of, unoccupied)
    K = sorted(G, key=lambda k: (k == 'Holy Roman Empire', k == 'Austria' and 'Holy Roman Empire' in G, G[k].area)); lap('shapes')   # who comes first where two claim the same land: the smaller; the Empire last
    F = np.array(list(polygonize(unary_union([shapely.boundary(G[k]) for k in K])))); q = shapely.point_on_surface(F); own = np.full(len(F), -1); lap('cut')
    for j in range(len(K) - 1, -1, -1): shapely.prepare(G[K[j]]); own[shapely.contains(G[K[j]], q)] = j
    ar = shapely.area(F); wet = np.ones(len(F), bool); wet[np.unique(LAND.query(q, predicate='within')[0])] = False
    own[(own < 0) & ~wet & (ar < 30000)] = -2; F, own, ar = F[own != -1], own[own != -1], ar[own != -1]; lap('owners')   # -2: land nobody has
    P, O_ = [], []
    for j in np.unique(own):
        x = parts(shapely.coverage_union_all(F[own == j])); P += x; O_ += [j] * len(x)
    P, O_ = np.array(P), np.array(O_); mid = shapely.point_on_surface(P); dry = np.zeros(len(P), bool); dry[np.unique(LAND.query(mid, predicate='within')[0])] = True; tree = shapely.STRtree(P); L = shapely.length(P); A_ = shapely.area(P); lap('parts')
    for j in np.argsort(A_):                                             # a scrap inland, or land nobody has, goes to the neighbour along most of its edge
        if not (O_[j] == -2 or (A_[j] < 220 and dry[j])): continue
        c = {}
        for h in tree.query(P[j], predicate='intersects'):
            if h != j and O_[h] != -2: c[O_[h]] = c.get(O_[h], 0) + shapely.length(shapely.intersection(P[j].boundary, P[h].boundary))
        if c:
            b = max(c, key=c.get)
            if O_[j] == -2 or c[b] > 0.5 * L[j]: O_[j] = b
    lap('scraps'); names = [K[j] for j in np.unique(O_[O_ >= 0])]; geo = [shapely.coverage_union_all(P[O_ == j]) for j in np.unique(O_[O_ >= 0])]; out = {'fills': {}, 'lines': {}}; lap('join')
    import snap; names, geo, on_r, hand = snap.better(names, geo, day, AREA); T['on rivers, km'] = on_r; T['by hand, km'] = hand; lap('rivers')
    for s, t in LOD.items():
        box_ = pc.LOD[AREA][s][1] if isinstance(pc.LOD[AREA][s], tuple) else None; g, nm = geo, names
        if box_: b = pc.pr(shapely.segmentize(shapely.box(*box_), 0.5)); g = [x.intersection(b) for x in geo]; nm, g = zip(*[(k, x) for k, x in zip(names, g) if not x.is_empty])
        g = list(g) if box_ else list(shapely.coverage_simplify(np.array(g), t)); M = merged(segs(g)); ends = {}; ext = []
        for l in M:
            for p in (l[0], l[-1]): ends[tuple(p)] = ends.get(tuple(p), 0) + 1
        for p, c in ends.items():                                        # a border that stops short of the sea is taken on to it
            if c != 1: continue
            for h in LAND.query(shapely.Point(p), predicate='within'):
                e = shapely.clip_by_rect(shapely.boundary(LAND.geometries[h]), p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7)
                if e is not None and not e.is_empty and e.distance(shapely.Point(p)) < 7: ext.append(np.array([p, shapely.ops.nearest_points(e, shapely.Point(p))[0].coords[0]]))
        out['fills'][s] = [(k, [[np.asarray(r.coords, np.float32) for r in (x.exterior, *x.interiors)] for x in parts(y) if x.area > (2 * t) ** 2]) for k, y in zip(nm, g)]; out['lines'][s] = [np.float32(l) for l in M + ext]
    lap('levels'); pickle.dump(out, open(f'{OUT}/{n}.tmp', 'wb'), 4); os.replace(f'{OUT}/{n}.tmp', f'{OUT}/{n}.pkl'); return n, day, round(time.time() - t0, 1), T, [k for k, g in zip(names, geo) if g.area > 3000]
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = json.load(open(O + '/list.json')); R = []; t0 = time.time()
    for i, t in L.items():
        a, b = bo.day(t.get('start_date')) or '0000', bo.day(t.get('end_date')) or '9999'; n = t.get('name:en') or t.get('name') or '?'
        a, b = co.DATES.get(i, (a, b))
        if b > A0 and a < Z0 and (a > '1450' or b < '9999') and n not in co.SKIP and i not in co.OFF and os.path.exists(f'{O}/rel/{i}.json'): R.append((i, n, a, b))
    R += [(i, n, a, b) for i, n, a, b in co.ALSO if b > A0 and a < Z0]
    with mp.Pool(int(os.environ.get("JOBS", 4))) as p:
        Q = p.map(weight, R, 2); R, AREAS = [r for r, q in zip(R, Q) if q[0] > 60], [q[1] for q in Q if q[0] > 60]
        H = {}                                                           # a country between two of its own states (a day, a few months) keeps the first until the second
        for j, r in enumerate(R): H.setdefault(co.GROUP.get(r[1], r[1]), []).append(j)
        new = {}
        for v in H.values():
            for j in v:
                n = min((R[k][2] for k in v if R[k][2] >= R[j][3]), default=None)
                if n and n > R[j][3] and not any(R[k][2] < R[j][3] < R[k][3] for k in v) and (np.datetime64(n) - np.datetime64(R[j][3])).astype(int) < 520: new[j] = n
        for j, n in new.items(): R[j] = (*R[j][:3], n)
        print(len(R), 'shapes', round(time.time() - t0), 's', flush=True); cut = sorted({A0, Z0} | {x for r, q in zip(R, AREAS) if q > 1500 for x in r[2:] if A0 < x < Z0})   # (a German statelet changing hands is no new date)
        J, S_, last = [], [], None; big = {i for (i, *_), g in zip(R, AREAS) if g > 1500}
        for a, b in zip(cut, cut[1:]):
            ids = tuple(sorted((r[0], r[1]) for r in R if r[2] <= a < r[3]))
            key = tuple(i for i, _ in ids if i in big)
            if key == last: J[-1][1] = b; continue
            last = key; J.append([a, b, a]); S_.append((a, a, ids))
        print(len(S_), 'dates', flush=True); json.dump(co.when(J, AREA), open(f'{OUT}/states.json', 'w'))
        if 'count' in sys.argv: sys.exit()
        on = [x[3:] for x in sys.argv if x.startswith('on=')]; S_ = [q for q in S_ if not on or any(j[2] == q[0] and j[0] <= d < j[1] for d in on for j in J)]   # (on=DATE: only the states of those days)
        for r in p.imap_unordered(one, S_): print(*r, flush=True)
    print('DONE', round(time.time() - t0), 's', flush=True)
