# Vector data for the atlas, projected once to km in the map's projection and kept at four levels of detail (each about a third of a pixel at its scale).
#   python3 prep.py AREA land | lakes | rivers | sizes | along      (paths: ATLAS_DATA = the scratch folder)
import sys, os, json, re, glob, pickle, zipfile, numpy as np, shapefile, shapely
from shapely.geometry import shape, box, Polygon, LineString, MultiLineString
from shapely.ops import polygonize, linemerge, unary_union
from pyproj import Transformer
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import prep_common as pc
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); AREA, what = sys.argv[1:3]; pc.AREA = AREA; W, S, E, N = pc.BOX[AREA]; LOD = pc.LOD[AREA]; OUT = f'{D}/atlas/{AREA}'; os.makedirs(OUT, exist_ok=True); T = pc.tr()[0]
def nile(O):
    """the branches (Natural Earth) begin 3 km beside the end of the stem (the grid): they are taken up from where they pass it"""
    c = pr(shapely.Point(31.12, 30.17)); c = np.array([c.x, c.y]); s = min((l for l in O[7]), key=lambda l: np.hypot(*(l[-1] - c)))[-1]
    for i, l in enumerate(O[6]):
        for end in (0, -1):
            q = l if end == 0 else l[::-1]
            if np.hypot(*(q[0] - s)) < 9: d = np.hypot(*(q - s).T); k = int(np.argmin(np.where(np.arange(len(q)) < 60, d, 99))) + 4; q = np.concatenate([[s], q[k:]]).astype(np.float32); O[6][i] = q if end == 0 else q[::-1]; print('the Nile, joined', k)
    return O
def meet(O):
    """every river runs into the next one: rounding a line off moves it a little away from the end of what flows into it (above Cairo the Nile stood apart from its two branches)"""
    L = [(k, i) for k in O for i in range(len(O[k])) if len(O[k][i]) > 1]; g = [LineString(O[k][i]) for k, i in L]; t = shapely.STRtree(g); n = 0
    for j, (k, i) in enumerate(L):
        for end in (0, -1):
            p = shapely.Point(O[k][i][end]); q = [m for m in t.query(p.buffer(1.6 if k < 6 else 3.), predicate='intersects') if m != j]
            if not q: continue
            m = min(q, key=lambda m: g[m].distance(p)); d = g[m].distance(p)
            if d < .05: continue
            z = g[m].interpolate(g[m].project(p)); e = np.float32([[z.x, z.y]]); O[k][i] = np.concatenate([e, O[k][i]]) if end == 0 else np.concatenate([O[k][i], e]); n += 1
    print('river ends brought to the river they run into:', n, flush=True); return O
def scraps(O, OUT, least=25.):
    """without the short pieces of river (km) that begin and end nowhere: not in the sea, a lake or another river"""
    import pickle, numpy as np; from scipy.spatial import cKDTree
    L = [(k, np.asarray(l, float)) for k, v in O.items() for l in v]; par = list(range(len(L)))
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    V = np.concatenate([l for k, l in L]); W = np.concatenate([[i] * len(l) for i, (k, l) in enumerate(L)]); E = np.array([p for k, l in L for p in (l[0], l[-1])])
    for i, q in enumerate(cKDTree(V).query_ball_point(E, .35)):
        for o in set(W[q]): par[f(int(o))] = f(i // 2)
    ln, near = {}, {}; T = [cKDTree(np.concatenate([np.asarray(r, float) for q in pickle.load(open(f'{OUT}/{n}.pkl', 'rb')).values() for g in q for r in g if len(r) > m])) for n, m in (('land', 0), ('lakes', 8))]
    for i, (k, l) in enumerate(L): r = f(i); ln[r] = ln.get(r, 0) + np.hypot(*np.diff(l, axis=0).T).sum()
    for i, (k, l) in enumerate(L):
        r = f(i)
        if ln[r] < least: near[r] = near.get(r, False) or T[0].query(l)[0].min() < 1.5 or T[1].query(l)[0].min() < .6
    o = {k: [] for k in O}
    for i, k, l in [(i, k, v) for i, (k, v) in enumerate((k, l) for k, q in O.items() for l in q)]:
        if ln[f(i)] >= least or near[f(i)]: o[k].append(l)
    print('scraps of river left out:', len(L) - sum(map(len, o.values()))); return o
def pr(g): return shapely.transform(g, lambda c: np.stack(T.transform(c[:, 0], c[:, 1]), 1) / 1000 * [1, -1])   # km, y down
def rings(g, out):
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type == 'Polygon' and not p.is_empty: out.append([np.asarray(p.exterior.coords, np.float32)] + [np.asarray(r.coords, np.float32) for r in p.interiors])
    return out
view = box(W, S, E, N)
def shp(zp):
    z = zipfile.ZipFile(zp); n = [x for x in z.namelist() if x.endswith('.shp')][0][:-4]; import io
    d = zp[:-4]; os.makedirs(d, exist_ok=True)
    for x in ('.shp', '.shx', '.dbf'):
        p = f'{d}/{os.path.basename(n)}{x}'
        if not os.path.exists(p): open(p, 'wb').write(z.read(n + x))
    return f'{d}/{os.path.basename(n)}'
# lakes that were always there, though the lists call them reservoirs (their water is regulated today) or a dam stands beside them: a point in each
KEEP = [shapely.Point(p) for p in ((34.91, 61.89), (27.48, 58.43), (34.72, 63.56), (11.02, 60.77), (36.89, 62.32), (29.65, 45.68), (30.97, 66.1), (33.36, 63.79), (-95.09, 48.04), (-94.43, 47.18), (-94.16, 47.45), (-81.27, 27.9), (-81.39, 28.22),
    (-100.36, 53.34), (-79.17, 46.99), (-92.54, 49.65), (-78.83, 44.19), (-94.0, 32.74), (-56.91, 48.69), (-18.87, 64.28))]   # Onega, Peipus, Vygozero, Mjosa, Vodlozero, Sasyk ... the Red Lakes, Leech Lake ... Caddo Lake
MADE = 'reserv|flowage|quabbin|sacandaga|long falls|flagstaff|wachusett|candlewood|nesjoen|blasjo|baskatong|dozois|cabonga|gouin|taureau|teaureau|uljua'
def natural(rec, s):
    v = lambda k: rec[F.index(k)]
    if v('Lake_area') > 60 and any(shape(s.__geo_interface__).buffer(0).contains(p) for p in KEEP if s.bbox[0] <= p.x <= s.bbox[2] and s.bbox[1] <= p.y <= s.bbox[3]): return True
    x, y = (s.bbox[0] + s.bbox[2]) / 2, (s.bbox[1] + s.bbox[3]) / 2                # (Scandinavia, New York and New England: the ice left the lakes there, and nearly all of them only have a gate at their end)
    return (4.5 < x < 31.5 and 56.5 < y < 67 or -79.8 < x < -66.9 and 41.9 < y < 47.5) and not re.search(MADE, str(v('Lake_name')).lower()) and not (20.5 < x < 32 and y < 59.9 or x > 27.6 and y < 60.5)   # (not the dams on the Dvina and the Narva)
def shut(rec, b): return rec[F.index('Lake_type')] == 3 and rec[F.index('Lake_area')] > 15 and pc.HOLLAND[0] < b[0] and b[2] < pc.HOLLAND[2] and pc.HOLLAND[1] < b[1] and b[3] < pc.HOLLAND[3]
def holland(G):
    """the waters that were dammed off since, open to the sea again: out of the land, with their dams and with the land won from them"""
    global F
    r = shapefile.Reader(shp(f'{D}/coast/hydrolakes.zip'), encoding='latin1'); F = [f[0] for f in r.fields[1:]]; k = 1 if AREA == 'east' else 1 / np.cos(np.radians(52.5)); z = pr(shapely.segmentize(box(*pc.HOLLAND), .05))
    L = unary_union([pr(shapely.make_valid(shape(s.__geo_interface__))) for s in r.iterShapes(bbox=pc.HOLLAND) if shut(r.record(s.oid), s.bbox)]); hit = [i for i, g in enumerate(G) if g.intersects(z)]; land = unary_union([G[i] for i in hit]).intersection(z)
    P = pr(Polygon(pc.POLDER)); new = [g for g in getattr(land.difference(L.buffer(.02)), 'geoms', []) if g.contains(pr(shapely.Point(5.5, 52.45)))]; won = unary_union([L, P, *new]); print('Holland: shut waters', round(L.area / k ** 2), 'km2, land won', round(sum(g.area for g in new) / k ** 2), flush=True)
    sea = unary_union([won, z.difference(land)]).buffer(.9 * k).buffer(-.9 * k).intersection(won.buffer(2.5 * k)); sea = unary_union([sea, won])
    for i in hit:
        g = G[i].difference(sea); G[i] = unary_union([q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and (q.area > 1.5 * k * k or not q.intersects(sea.buffer(.05)))])
    return G
OLD = set()
if what in ('land', 'lakes'):
    G = []; r = shapefile.Reader(shp(f'{D}/coast/' + ('land4326.zip' if what == 'land' else 'hydrolakes.zip')), encoding='latin1'); F = [f[0] for f in r.fields[1:]]
    for i, s in enumerate(r.iterShapes(bbox=[W, S, E, N])):
        b = s.bbox; w = (b[2] - b[0]) * 70 * (b[3] - b[1]) * 111
        if b[2] < W or b[0] > E or b[3] < S or b[1] > N or w < 0.02: continue
        rec = r.record(s.oid) if what == 'lakes' else None
        if rec is not None and pc.YISROEL[0] < b[0] < pc.YISROEL[2] and pc.YISROEL[1] < b[1] < pc.YISROEL[3] and rec[F.index('Lake_name')] != 'Tiberias': continue   # (fishponds, the Dead Sea cut up; its old shape below)
        if rec is not None and (rec[F.index('Lake_type')] == 2 and not natural(rec, s) or rec[F.index('Lake_area')] < 0.6): continue   # (2: a reservoir, dammed since)
        if rec is not None and shut(rec, b): continue
        g = shape(s.__geo_interface__); g = g if g.is_valid else shapely.make_valid(g); g = g.intersection(view) if not view.contains(box(*b)) else g
        if not g.is_empty:
            G.append(pr(g))
            if rec is not None and natural(rec, s): OLD.add(len(G) - 1)
    if what == 'land':
        t = shapely.STRtree(G)                                         # (the big continents are cut at each box's edge first: only what is in the box is worked on)
        for q, k in pc.WALLS:
            z = pr(shapely.segmentize(box(*q), 0.05)); k *= 1 if AREA == 'east' else 1 / np.cos(np.radians(q[1]))
            for i in t.query(z, predicate='intersects'):
                g = G[i]; p = g.intersection(z.buffer(4 * k)); n = p.buffer(-k / 2).buffer(k / 2 * 1.02).intersection(p); bad = p.difference(n).intersection(z)   # (worked out on a wider piece, or the box's own corners would be cut off as if they were walls)
                if not bad.is_empty: G[i] = g.difference(bad.buffer(0.001))
        G = [g for g in holland(G) if not g.is_empty]
    elif AREA == 'west': Y = json.load(open(f'{D}/atlas/yisroel.json')); G += [pr(Polygon(Y['dead_sea'])).buffer(0), pr(Polygon(pc.HULA))]
    print(what, len(G), flush=True); O = {}; f = f'{D}/atlas/reservoirs_{AREA}.json'
    if what == 'lakes' and os.path.exists(f):                          # out with what was dammed in our time
        X = shapely.STRtree([pr(shapely.Point(q[0], q[1])) for q in json.load(open(f))]); keep = [i in OLD or len(X.query(g, predicate='dwithin', distance=1.0)) == 0 for i, g in enumerate(G)]
        print('dammed, left out:', len(G) - sum(keep), flush=True); G = [g for g, k in zip(G, keep) if k]
    for sc, tol in LOD.items():
        out = []; cut = None
        if isinstance(tol, tuple): cut = pr(shapely.segmentize(box(*tol[1]), 0.5)); tol = tol[0]
        for g in G:
            if cut is not None:
                if not shapely.box(*g.bounds).intersects(cut): continue
                g = g.intersection(cut)
            if g.area < ((3.2 / sc) ** 2 if what == 'lakes' else (tol * 1.5) ** 2): continue
            rings(shapely.simplify(g, tol, preserve_topology=False), out)
        O[sc] = out; print(sc, len(out), sum(len(q) for p in out for q in p), flush=True)
    pickle.dump(O, open(f'{OUT}/{what}.pkl', 'wb'), 4)
elif what == 'rivers':
    # each river from its spring to its mouth as one line with the water it carries on the way (HydroRIVERS: NEXT_DOWN, UPLAND_SKM), rounded off as a whole and only then cut into
    # classes, four to a doubling of the water: so a small one thins out and fades toward its spring, instead of ending all at once with a blunt end (note 320)
    LEAST = 1.5 if AREA == 'east' else 6.; CL = lambda q: np.clip(np.floor(4 * np.log2(np.maximum(q, 1e-3) / 12)) / 4 - .25, -4, 7)
    def smooth(c):                                                     # the rivers come from a 500 m grid: its steps rounded off, the ends kept
        c = np.asarray(c, np.float64)
        if len(c) > 4: k = np.array([1, 2, 3, 2, 1]) / 9; e = np.concatenate([np.repeat(c[:1], 2, 0), c, np.repeat(c[-1:], 2, 0)]); m = np.stack([np.convolve(e[:, d], k, 'valid') for d in range(c.shape[1])], 1); m[0], m[-1] = c[0], c[-1]; c = m
        for _ in range(2):
            if len(c) > 2: q = np.empty((2 * len(c) - 2, c.shape[1])); q[0::2] = c[:-1] * .75 + c[1:] * .25; q[1::2] = c[:-1] * .25 + c[1:] * .75; c = np.concatenate([c[:1], q, c[-1:]])
        return c
    O = {}
    def put(c):
        """a river (n, 3): x, y in km and its water -> O"""
        c = smooth(c); k = CL(np.maximum.accumulate(c[:, 2]))                                   # (downstream never thinner)
        n = np.r_[0, np.flatnonzero(np.diff(k)) + 1, len(c)]
        for i, j in zip(n, n[1:]):
            q = c[max(0, i - 1):j, :2] if i else c[i:j, :2]
            if len(q) > 1: O.setdefault(float(k[i]), []).append(np.float32(q))
    for name in ('eu', 'na', 'af') if W < -30 else ('eu',):
        r = shapefile.Reader(shp(f'{D}/coast/rivers_{name}.zip'), encoding='latin1'); A = np.array([(q['HYRIV_ID'], q['NEXT_DOWN'], q['DIS_AV_CMS'], q['UPLAND_SKM']) for q in r.iterRecords(fields=['HYRIV_ID', 'NEXT_DOWN', 'DIS_AV_CMS', 'UPLAND_SKM'])]); G_ = {}
        for i in np.flatnonzero(A[:, 2] >= LEAST):
            s = r.shape(int(i)); b = s.bbox
            if b[2] < W or b[0] > E or b[3] < S or b[1] > N: continue
            if AREA == 'west' and pc.YISROEL[0] < b[0] < pc.YISROEL[2] and 30.9 < b[1] < 33.5: continue
            if name == 'af' and b[0] > 29.9 and b[1] > 30.1: continue      # (the Nile's two branches: below)
            p = np.array(s.points); x, y = T.transform(p[:, 0], p[:, 1]); G_[int(A[i, 0])] = np.stack([x / 1000, -y / 1000], 1), int(A[i, 1]), A[i, 2], A[i, 3]
        up = {}
        for h, (_, d, q, u) in G_.items():
            if d in G_: up.setdefault(d, []).append((u, h))
        main = {d: max(v)[1] for d, v in up.items()}; print(name, 'stretches of river', len(G_), flush=True)      # (of what flows together, the one with the most land behind it is the river itself)
        for h in G_:
            if h in main: continue
            C = []; g = h
            while True:
                P_, d, q, _ = G_[g]; C.append(np.c_[P_[1:] if C else P_, np.full(len(P_) - bool(C), q)])
                if main.get(d) != g: break
                g = d
            put(np.concatenate(C))
    if W < -30:                                                            # the Nile below Cairo: the grid has it as one river; its two branches are in Natural Earth
        r = shapefile.Reader(f'{D}/ne/ne_10m_rivers_lake_centerlines', encoding='utf8')
        for s in r.iterShapes(bbox=(29.9, 30.0, 32.4, 31.7)):
            if r.record(s.oid)['name_en'] in ('Rosetta Branch', 'Damietta Branch'): O.setdefault(6., []).extend(np.float32(smooth(np.asarray(l.coords))) for g in [pr(LineString(s.points))] for l in getattr(g, 'geoms', [g]))
    if AREA == 'west':
        for n, _, l in json.load(open(f'{D}/atlas/yisroel.json'))['rivers']:   # (the dry wadis left out)
            if re.search('Jordan|Yarmuk|Yarkon|Kishon|Litani|Hasban|Snir|Nahal Dan|Zarqa', n): O.setdefault(1. if 'Jordan' in n else 0., []).append(np.asarray(pr(LineString(l)).coords, np.float32))
        O[0.].append(np.float32(pr(LineString([(35.16694, 32.642629), (35.1745, 32.6395), (35.183625, 32.636859)])).coords))   # (the Kishon has a gap in the source)
    O = scraps(O, OUT)
    if AREA == 'west': O = nile(O)
    O = meet(O)
    for k in sorted(O): print(f'class {k} ({12 * 2 ** k:.1f} m3/s and up): {len(O[k])} lines', flush=True)
    pickle.dump(O, open(f'{OUT}/rivers.pkl', 'wb'), 4)
elif what == 'sizes':
    # how big each lake and island is (km2, a thread of a lake counting for less): one size for all the levels, taken from the finest, so that it comes in with the zoom and not when the level changes (notes 195, 197)
    def big(q): r = np.asarray(q[0], float); x, y = r[:, 0], r[:, 1]; a = abs(float(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))) / 2; l = float(np.hypot(*np.diff(np.vstack([r, r[:1]]), axis=0).T).sum()); return a * (min(1, max(.25, 12 * a / max(1e-9, l * l) * 3)) if n == 'lakes' else 1)
    for n in ('lakes', 'land'):
        q = pickle.load(open(f'{OUT}/{n}.pkl', 'rb')); ks = sorted(k for k in q if not isinstance(LOD[k], tuple)); o = {}; P = {k: [shapely.Polygon(g[0]) for g in q[k]] for k in q}; f = ks[-1]; z = np.array([big(g) for g in q[f]]); t = shapely.STRtree(P[f])
        for k in q:
            if k == f: o[k] = z; continue
            i, j = t.query([p.representative_point() for p in P[k]], predicate='within'); o[k] = np.array([big(g) for g in q[k]]); m = np.zeros(len(P[k])); np.maximum.at(m, i, z[j]); e = np.nonzero(m == 0)[0]; i, j = t.query([P[k][v].buffer(0) for v in e], predicate='intersects'); np.maximum.at(m, e[i], z[j]); g = m > 0; print(n, k, len(o[k]), 'not found again in the finest', int((~g).sum()), 'changed by over half', int((np.abs(np.log2(np.maximum(o[k][g], 1e-9) / m[g])) > .5).sum()), flush=True); o[k][g] = m[g]
        pickle.dump(o, open(f'{OUT}/{n}_size.pkl', 'wb'), 4)
elif what == 'along':
    # which rivers the borders of each day run on (note 167): the borders' own points, close together, that lie on a river, as lines by the river's class; prep.py AREA along [again]
    from scipy.spatial import cKDTree; from multiprocessing import Pool
    q = pickle.load(open(f'{OUT}/rivers.pkl', 'rb')); near = .4; f = max(k for k in LOD if not isinstance(LOD[k], tuple)); os.makedirs(f'{OUT}/along', exist_ok=True)
    def dense(l, d): l = np.asarray(l, float); u = np.r_[0, np.cumsum(np.hypot(*np.diff(l, axis=0).T))]; v = np.linspace(0, u[-1], max(2, int(u[-1] / d) + 1)); return np.stack([np.interp(v, u, l[:, 0]), np.interp(v, u, l[:, 1])], 1)
    L = [(k, dense(l, .3)) for k in q for l in q[k] if len(l) > 1]; T = cKDTree(np.concatenate([l for _, l in L])); K = np.concatenate([np.full(len(l), k) for k, l in L])
    def one(n):
        g = f'{OUT}/along/{n}.pkl'
        if os.path.exists(g) and sys.argv[-1] != 'again': return 0
        o = {}
        for l in pickle.load(open(f'{OUT}/states/{n}.pkl', 'rb'))['lines'][f]:
            if len(l) < 2: continue
            P = dense(l, .3); d, j = T.query(P, distance_upper_bound=near); on = d < near; on = np.convolve(np.pad(on.astype(float), 3, 'edge'), np.ones(7) / 7, 'valid') > .5; e = np.diff(np.r_[0, on.astype(int), 0])
            for a, b in zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0]):
                if b - a < 10: continue
                c = K[j[a:b][d[a:b] < near]]
                if len(c): Q = P[a:b]; o.setdefault((lambda u, n: float(u[n.argmax()]))(*np.unique(c, return_counts=True)), []).append(np.float32(shapely.simplify(LineString(Q), .02).coords))
        pickle.dump(o, open(g, 'wb'), 4); return sum(len(v) for v in o.values())
    N = sorted({x[2] for x in json.load(open(f'{OUT}/states/states.json'))})
    with Pool(int(os.environ.get('JOBS', 3))) as p: R = p.map(one, N, chunksize=2)
    print(AREA, 'days', len(N), 'stretches of border on rivers', sum(R))
