# Vector data for the atlas, projected once to km in the map's projection and kept at four levels of detail (each about a third of a pixel at its scale).
#   python3 prep.py AREA land | lakes | rivers      (paths: ATLAS_DATA = the scratch folder)
import sys, os, json, re, glob, pickle, zipfile, numpy as np, shapefile, shapely
from shapely.geometry import shape, box, Polygon, LineString, MultiLineString
from shapely.ops import polygonize, linemerge, unary_union
from pyproj import Transformer
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import prep_common as pc
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); AREA, what = sys.argv[1:3]; pc.AREA = AREA; W, S, E, N = pc.BOX[AREA]; LOD = pc.LOD[AREA]; OUT = f'{D}/atlas/{AREA}'; os.makedirs(OUT, exist_ok=True); T = pc.tr()[0]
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
if what in ('land', 'lakes'):
    G = []; r = shapefile.Reader(shp(f'{D}/coast/' + ('land4326.zip' if what == 'land' else 'hydrolakes.zip')), encoding='latin1'); F = [f[0] for f in r.fields[1:]]
    for i, s in enumerate(r.iterShapes(bbox=[W, S, E, N])):
        b = s.bbox; w = (b[2] - b[0]) * 70 * (b[3] - b[1]) * 111
        if b[2] < W or b[0] > E or b[3] < S or b[1] > N or w < 0.02: continue
        rec = r.record(s.oid) if what == 'lakes' else None
        if rec is not None and pc.YISROEL[0] < b[0] < pc.YISROEL[2] and pc.YISROEL[1] < b[1] < pc.YISROEL[3] and rec[F.index('Lake_name')] != 'Tiberias': continue   # (fishponds, the Dead Sea cut up; its old shape below)
        if rec is not None and (rec[F.index('Lake_type')] == 2 or rec[F.index('Lake_area')] < 0.6): continue   # (2: a reservoir, dammed since)
        g = shape(s.__geo_interface__); g = g if g.is_valid else shapely.make_valid(g); g = g.intersection(view) if not view.contains(box(*b)) else g
        if not g.is_empty: G.append(pr(g))
    if what == 'land':
        t = shapely.STRtree(G)                                         # (the big continents are cut at each box's edge first: only what is in the box is worked on)
        for q, k in [*pc.WALLS, (None, 0)]:
            z = pr(shapely.segmentize(box(*q), 0.05)) if q else pr(Polygon(pc.POLDER)); k *= 1 if AREA == 'east' or not q else 1 / np.cos(np.radians(q[1]))
            for i in t.query(z, predicate='intersects'):
                g = G[i]; p = g.intersection(z.buffer(4 * k) if q else z); n = p.buffer(-k / 2).buffer(k / 2 * 1.02).intersection(p) if q else None; bad = p.difference(n).intersection(z) if q else p   # (worked out on a wider piece, or the box's own corners would be cut off as if they were walls)
                if not bad.is_empty: G[i] = g.difference(bad.buffer(0.001))
        G = [g for g in G if not g.is_empty]
    elif AREA == 'west': Y = json.load(open(f'{D}/atlas/yisroel.json')); G += [pr(Polygon(Y['dead_sea'])).buffer(0), pr(Polygon(pc.HULA))]
    print(what, len(G), flush=True); O = {}; f = f'{D}/atlas/reservoirs_{AREA}.json'
    if what == 'lakes' and os.path.exists(f):                          # out with what was dammed in our time
        X = shapely.STRtree([pr(shapely.Point(q[0], q[1])) for q in json.load(open(f))]); keep = [len(X.query(g, predicate='dwithin', distance=1.0)) == 0 for g in G]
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
    B = {}
    for name in ('eu', 'na') if W < -30 else ('eu',):
        r = shapefile.Reader(shp(f'{D}/coast/rivers_{name}.zip'), encoding='latin1'); A = np.array([rec['DIS_AV_CMS'] for rec in r.iterRecords(fields=['DIS_AV_CMS'])]); keep = np.where(A >= (12 if AREA == 'east' else 30))[0]; print(name, 'rivers', len(keep), flush=True)
        for i in keep:
            s = r.shape(int(i)); b = s.bbox
            if b[2] < W or b[0] > E or b[3] < S or b[1] > N: continue
            if AREA == 'west' and pc.YISROEL[0] < b[0] < pc.YISROEL[2] and 30.9 < b[1] < 33.5: continue
            B.setdefault(min(7, int(np.log2(A[i] / 12))), []).append(LineString(s.points))
    def smooth(c):                                                     # the rivers come from a 500 m grid: its steps rounded off, the ends kept
        c = np.asarray(c, np.float64)
        if len(c) > 4: k = np.array([1, 2, 3, 2, 1]) / 9; e = np.concatenate([np.repeat(c[:1], 2, 0), c, np.repeat(c[-1:], 2, 0)]); m = np.stack([np.convolve(e[:, d], k, 'valid') for d in (0, 1)], 1); m[0], m[-1] = c[0], c[-1]; c = m
        for _ in range(2):
            if len(c) > 2: q = np.empty((2 * len(c) - 2, 2)); q[0::2] = c[:-1] * .75 + c[1:] * .25; q[1::2] = c[:-1] * .25 + c[1:] * .75; c = np.concatenate([c[:1], q, c[-1:]])
        return np.float32(c)
    O = {k: [smooth(l.coords) for g in [pr(linemerge(MultiLineString(v)) if len(v) > 1 else v[0])] for l in getattr(g, 'geoms', [g])] for k, v in B.items()}
    if AREA == 'west':
        for n, _, l in json.load(open(f'{D}/atlas/yisroel.json'))['rivers']:   # (the dry wadis left out)
            if re.search('Jordan|Yarmuk|Yarkon|Kishon|Litani|Hasban|Snir|Nahal Dan|Zarqa', n): O.setdefault(1 if 'Jordan' in n else 0, []).append(np.asarray(pr(LineString(l)).coords, np.float32))
    for k in sorted(O): print(f'class {k} ({12 * 2 ** k} m3/s and up): {len(O[k])} lines', flush=True)
    pickle.dump(O, open(f'{OUT}/rivers.pkl', 'wb'), 4)
