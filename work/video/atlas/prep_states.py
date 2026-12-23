# The countries of an area fitted together for every date from A to Z: no gaps, no overlaps, no scraps, each border once and ending at the coast.
#   python3 prep_states.py AREA W S E N FROM TO    -> atlas/AREA/states/N.pkl {fills: {lod: [(country, polys)]}, lines: {lod: [lines]}} and states.json [[from, to, N], ...]
import sys, os, json, pickle, time, numpy as np, shapely, multiprocessing as mp; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_common as pc, borders as bo, countries as co
from shapely.ops import polygonize, unary_union
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); O = D + '/ohm'; AREA = sys.argv[1]; pc.AREA = AREA; B = tuple(map(float, sys.argv[2:6])); A0, Z0 = sys.argv[6:8]; LOD = {1.2: 0.3, 2.6: 0.13, 5.5: 0.06, 20: 0.018}
OUT = f'{D}/atlas/{AREA}/states'; CACHE = f'{D}/atlas/{AREA}/rel'; VIEW = shapely.segmentize(shapely.box(*B), 0.25); parts = lambda g: [x for x in getattr(g, 'geoms', [g]) if x.geom_type == 'Polygon' and x.area > 0]
def shape_of(i):
    """a country's land on one relation, by the even-odd rule over its ways (they often meet without a common point), in km, cut to the area"""
    p = f'{CACHE}/{i}.pkl'
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    e = json.load(open(f'{O}/rel/{i}.json')); b = e.get('bounds'); r = None
    if not (b and (b['minlon'] > B[2] or b['maxlon'] < B[0] or b['minlat'] > B[3] or b['maxlat'] < B[1])):
        L = [np.array([(q['lon'], q['lat']) for q in m['geometry'] if q]) for m in e.get('members', []) if m['type'] == 'way' and m.get('geometry') and m.get('role') in ('outer', 'inner', '')]; L = [l for l in L if len(l) > 1]
        if L:
            S = np.concatenate([np.concatenate([l[:-1], l[1:]], 1) for l in L]); n = unary_union([shapely.LineString(l) for l in L]); K = []
            for f in polygonize(n):
                if f.bounds[0] > B[2] or f.bounds[2] < B[0] or f.bounds[1] > B[3] or f.bounds[3] < B[1]: continue
                q = f.representative_point(); y0, y1 = S[:, 1], S[:, 3]; m = (y0 > q.y) != (y1 > q.y); s = S[m]; x = s[:, 0] + (q.y - s[:, 1]) * (s[:, 2] - s[:, 0]) / (s[:, 3] - s[:, 1])
                if (x > q.x).sum() % 2: K.append(f)
            r = shapely.make_valid(unary_union(K)).intersection(VIEW) if K else None; r = pc.pr(shapely.make_valid(r)).buffer(0) if r is not None and not r.is_empty else None
    os.makedirs(CACHE, exist_ok=True); pickle.dump(r, open(p, 'wb'), 4); return r
def land(l=5.5): return [shapely.make_valid(shapely.Polygon(q[0], [r for r in q[1:] if len(r) > 3])) for q in pickle.load(open(f'{D}/atlas/{AREA}/land.pkl', 'rb'))[l] if len(q[0]) > 3]
LAND = IN = LINE = None
def one(a):
    global LAND, IN, LINE
    n, day, ids = a; t0 = time.time()
    if os.path.exists(f'{OUT}/{n}.pkl'): return n, 'done before'
    if LAND is None:                                                     # (the coast at 130 m for the fitting, at 60 m for where a border ends)
        v = pc.pr(VIEW); LAND = unary_union([shapely.clip_by_rect(g, *v.bounds) for g in land(2.6) if g.area > 60]).intersection(v); IN = LAND.buffer(-0.9); LINE = unary_union([shapely.clip_by_rect(g, *v.bounds) for g in land(5.5) if g.area > 60]); shapely.prepare(LAND); shapely.prepare(IN); shapely.prepare(LINE)
    T = {}; tick = [time.time()]
    def lap(k): T[k] = round(time.time() - tick[0], 1); tick[0] = time.time()
    G = {}
    for i, nm in ids:
        g = shape_of(i)
        if g is not None: G.setdefault(co.GROUP.get(nm, nm), []).append(g)
    G = {k: shapely.simplify(unary_union(v), 0.012) for k, v in G.items()}; lap('union')
    if 'Holy Roman Empire' in G and day < '1804':                          # the Habsburg lands inside the Empire (Austria, Bohemia, Moravia)
        h = shape_of(co.AUSTRIA_1816)
        if h is not None: G['Austria'] = unary_union([G.get('Austria', shapely.Polygon()), h.intersection(G['Holy Roman Empire']).difference(G.get('Prussia', shapely.Polygon()))]).buffer(0.2).buffer(-0.2)
    for nm, f, t, act, P in co.PATCH:                                      # corrections by hand: land given to a country for a time
        if f <= day < t: G[nm] = unary_union([G.get(nm, shapely.Polygon()), pc.pr(shapely.Polygon(P))]); [G.__setitem__(k, v.difference(pc.pr(shapely.Polygon(P)))) for k, v in list(G.items()) if k != nm]
    done = shapely.Polygon(); F = {}
    for k in sorted(G, key=lambda k: (k == 'Holy Roman Empire', G[k].area)):   # small over large where two claim the same land, the Empire last
        g = G[k].difference(done); done = unary_union([done, g]); F[k] = g
    rest = [x for x in parts(LAND.difference(done)) if x.area > 0.05]; scraps = []
    lap('fit'); P = []
    for k, g in F.items():
        for x in parts(g):
            if not x.intersects(IN) and x.area < 60 and not x.intersects(LAND): continue
            m = x.area < 220 and x.within(LAND); (scraps if m else P).append([k, x] if not m else x)
    lap('scraps'); tree = shapely.STRtree([x for _, x in P]); add = {}
    for x in scraps + rest:                                              # a scrap, or land nobody has, goes to the neighbour it touches most
        q = tree.query(x.buffer(0.3), predicate='intersects'); best = None
        for j in q: l = x.buffer(0.3).intersection(P[j][1].boundary).length; best = max(best or (0, 0), (l, int(j)))
        if best and best[0] > 0.2 * min(x.length, 400) and (x.area < 30000): add.setdefault(P[best[1]][0], []).append(x.buffer(0.05))
    K = {}
    for k, x in P: K.setdefault(k, []).append(x)
    F = {k: unary_union(v + add.get(k, [])) for k, v in K.items()}; done = shapely.Polygon(); names, geo = [], []
    for k in sorted(F, key=lambda k: F[k].area): g = shapely.make_valid(F[k]).difference(done).buffer(0); done = unary_union([done, g]); names.append(k); geo.append(shapely.multipolygons(parts(g)) if not g.is_empty else shapely.MultiPolygon())
    lap('gaps'); out = {'fills': {}, 'lines': {}}
    lines = []
    for a_ in range(len(geo)):                                           # a border is where two countries meet, on land
        for b_ in range(a_ + 1, len(geo)):
            if not shapely.box(*geo[a_].bounds).intersects(shapely.box(*geo[b_].bounds)): continue
            w = shapely.box(*geo[a_].bounds).intersection(shapely.box(*geo[b_].bounds)).buffer(1).bounds; m = shapely.clip_by_rect(geo[a_].boundary, *w).intersection(shapely.clip_by_rect(geo[b_], *w).buffer(0.06, quad_segs=1)); m = m.intersection(LINE)
            if m.is_empty: continue
            m = shapely.line_merge(unary_union([x for x in getattr(m, 'geoms', [m]) if 'Line' in x.geom_type])) if 'Collection' in m.geom_type else shapely.line_merge(m) if m.geom_type == 'MultiLineString' else m
            lines += [x for x in getattr(m, 'geoms', [m]) if x.geom_type == 'LineString' and x.length > 1.0 and x.intersects(IN)]
    lap('lines')
    for s, t in LOD.items():
        out['fills'][s] = [(k, [[np.asarray(r.coords, np.float32) for r in (x.exterior, *x.interiors)] for x in parts(shapely.simplify(g, t)) if x.area > (2 * t) ** 2]) for k, g in zip(names, geo)]; out['lines'][s] = [np.asarray(shapely.simplify(x, t).coords, np.float32) for x in lines]
    lap('simplify'); pickle.dump(out, open(f'{OUT}/{n}.tmp', 'wb'), 4); os.replace(f'{OUT}/{n}.tmp', f'{OUT}/{n}.pkl'); return n, day, round(time.time() - t0, 1), T, [k for k, g in zip(names, geo) if g.area > 3000]
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = json.load(open(O + '/list.json')); R = []; t0 = time.time()
    for i, t in L.items():
        a, b = bo.day(t.get('start_date')) or '0000', bo.day(t.get('end_date')) or '9999'; n = t.get('name:en') or t.get('name') or '?'
        if b > A0 and a < Z0 and (a > '1450' or b < '9999') and n not in co.SKIP and os.path.exists(f'{O}/rel/{i}.json'): R.append((i, n, a, b))
    with mp.Pool(4) as p:
        Q = [0 if g is None else g.area for g in p.map(shape_of, [r[0] for r in R], 2)]; R, AREAS = [r for r, q in zip(R, Q) if q > 60], [q for q in Q if q > 60]
        print(len(R), 'shapes', round(time.time() - t0), 's', flush=True); cut = sorted({A0, Z0} | {x for r, q in zip(R, AREAS) if q > 1500 for x in r[2:] if A0 < x < Z0})   # (a German statelet changing hands is no new date)
        J, S_, last = [], [], None; big = {i for (i, *_), g in zip(R, AREAS) if g > 1500}
        for a, b in zip(cut, cut[1:]):
            ids = tuple(sorted((r[0], r[1]) for r in R if r[2] <= a < r[3]))
            key = tuple(i for i, _ in ids if i in big)
            if key == last: J[-1][1] = b; continue
            last = key; J.append([a, b, a]); S_.append((a, a, ids))
        print(len(S_), 'dates', flush=True); json.dump(J, open(f'{OUT}/states.json', 'w'))
        if 'count' in sys.argv: sys.exit()
        on = [x[3:] for x in sys.argv if x.startswith('on=')]; S_ = [q for q in S_ if not on or any(j[2] == q[0] and j[0] <= d < j[1] for d in on for j in J)]   # (on=DATE: only the states of those days)
        for r in p.imap_unordered(one, S_): print(*r, flush=True)
    print('DONE', round(time.time() - t0), 's', flush=True)
