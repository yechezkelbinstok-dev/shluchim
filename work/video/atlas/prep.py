# Vector data for the atlas, projected once to km in the map's projection and kept at four levels of detail (each about a third of a pixel at its scale).
#   python3 -I prep.py WHAT OUT W S E N ['PROJ']      WHAT: land | lakes | rivers | borders      (paths: ATLAS_DATA = the scratch folder)
import sys, os, json, re, glob, pickle, zipfile, numpy as np, shapefile, shapely
from shapely.geometry import shape, box, Polygon, LineString, MultiLineString
from shapely.ops import polygonize, linemerge, unary_union
from pyproj import Transformer
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); what, OUT = sys.argv[1:3]; W, S, E, N = map(float, sys.argv[3:7])
PROJ = sys.argv[7] if len(sys.argv) > 7 else '+proj=lcc +lat_1=45 +lat_2=60 +lat_0=52 +lon_0=28 +datum=WGS84'
T = Transformer.from_crs('EPSG:4326', PROJ, always_xy=True); LOD = {1.2: 0.3, 2.6: 0.13, 5.5: 0.06, 20: 0.018}; os.makedirs(OUT, exist_ok=True)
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
        if rec is not None and (rec[F.index('Lake_type')] == 2 or rec[F.index('Lake_area')] < 0.6): continue   # (2: a reservoir, dammed since)
        g = shape(s.__geo_interface__); g = g if g.is_valid else shapely.make_valid(g); g = g.intersection(view) if not view.contains(box(*b)) else g
        if not g.is_empty: G.append(pr(g))
    print(what, len(G), flush=True); O = {}; f = sys.argv[8] if len(sys.argv) > 8 else ''
    if what == 'lakes' and os.path.exists(f):                          # out with what was dammed in our time
        X = shapely.STRtree([pr(shapely.Point(q[0], q[1])) for q in json.load(open(f))]); keep = [len(X.query(g, predicate='dwithin', distance=1.0)) == 0 for g in G]
        print('dammed, left out:', len(G) - sum(keep), flush=True); G = [g for g, k in zip(G, keep) if k]
    for sc, tol in LOD.items():
        out = []
        for g in G:
            if g.area < ((3.2 / sc) ** 2 if what == 'lakes' else (tol * 1.5) ** 2): continue
            rings(shapely.simplify(g, tol, preserve_topology=False), out)
        O[sc] = out; print(sc, len(out), sum(len(q) for p in out for q in p), flush=True)
    pickle.dump(O, open(f'{OUT}/{what}.pkl', 'wb'), 4)
elif what == 'rivers':
    r = shapefile.Reader(shp(f'{D}/coast/rivers_eu.zip'), encoding='latin1'); F = [f[0] for f in r.fields[1:]]; R = []
    A = np.array([(x[0], x[1]) for x in ((rec['DIS_AV_CMS'], rec['ORD_FLOW']) for rec in r.iterRecords(fields=['DIS_AV_CMS', 'ORD_FLOW']))]); keep = np.where(A[:, 0] >= 12)[0]; print('rivers over 12 m3/s', len(keep), flush=True)
    B = {}
    for i in keep:
        s = r.shape(int(i)); b = s.bbox
        if b[2] < W or b[0] > E or b[3] < S or b[1] > N: continue
        q = float(A[i, 0]); B.setdefault(min(7, int(np.log2(q / 12))), []).append(LineString(s.points))
    def smooth(c):                                                     # the rivers come from a 500 m grid: its steps rounded off, the ends kept
        c = np.asarray(c, np.float64)
        if len(c) > 4: k = np.array([1, 2, 3, 2, 1]) / 9; e = np.concatenate([np.repeat(c[:1], 2, 0), c, np.repeat(c[-1:], 2, 0)]); m = np.stack([np.convolve(e[:, d], k, 'valid') for d in (0, 1)], 1); m[0], m[-1] = c[0], c[-1]; c = m
        for _ in range(2):
            if len(c) > 2: q = np.empty((2 * len(c) - 2, 2)); q[0::2] = c[:-1] * .75 + c[1:] * .25; q[1::2] = c[:-1] * .25 + c[1:] * .75; c = np.concatenate([c[:1], q, c[-1:]])
        return np.float32(c)
    O = {k: [smooth(l.coords) for g in [pr(linemerge(MultiLineString(v)) if len(v) > 1 else v[0])] for l in getattr(g, 'geoms', [g])] for k, v in B.items()}
    for k in sorted(O): print(f'class {k} ({12 * 2 ** k} m3/s and up): {len(O[k])} lines', flush=True)
    pickle.dump(O, open(f'{OUT}/rivers.pkl', 'wb'), 4)
