# All the borders of an area, 1745-1950, ready to draw: every way once, cut to end at the coast; every country's shape; both at the atlas's levels of detail.
#   python3 prep_borders.py AREA W S E N      -> atlas/AREA/borders.pkl {ways: {id: {lod: [lines]}}, rel: {id: (name, from, to, [way ids], {lod: polys})}}
import sys, os, json, pickle, time, numpy as np, shapely, multiprocessing as mp; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_common as pc, borders as bo
from shapely.ops import unary_union
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); O = D + '/ohm'; AREA = sys.argv[1]; pc.AREA = AREA; B = tuple(map(float, sys.argv[2:6])); LOD = {1.2: 0.3, 2.6: 0.13, 5.5: 0.06, 20: 0.018}
SKIP = ('culture', 'Culture', 'Roman ', 'Carthag', 'Neolithic', 'Empire of Trebizond', 'Boundary ', 'Граница')
def rel(i):
    e = json.load(open(f'{O}/rel/{i}.json')); b = e.get('bounds')
    if b and (b['minlon'] > B[2] or b['maxlon'] < B[0] or b['minlat'] > B[3] or b['maxlat'] < B[1]): return None
    try: P, W = bo.poly(O, i)
    except Exception as x: return i, None, str(x)[:80], None
    v = pc.pr(shapely.segmentize(shapely.box(*B), 0.5)); P = shapely.make_valid(P).intersection(v)
    if P.is_empty: return None
    G = {}
    for s, t in LOD.items():
        q = shapely.simplify(P, t); G[s] = [[np.asarray(r.coords, np.float32) for r in (g.exterior, *g.interiors)] for g in getattr(q, 'geoms', [q]) if g.geom_type == 'Polygon' and g.area > (2 * t) ** 2]
    return i, G, None, {k: l for k, l in W.items() if l.intersects(v)}
LP = IN = None
def land():
    global LP, IN
    p = pickle.load(open(f'{D}/atlas/{AREA}/land.pkl', 'rb'))[5.5]; g = [shapely.make_valid(shapely.Polygon(q[0], [r for r in q[1:] if len(r) > 3])) for q in p if len(q[0]) > 3]; g = [x for x in g if x.area > 3]
    LP = shapely.STRtree(g); IN = g
def way(a):
    k, l = a; near = [IN[i] for i in LP.query(l, predicate='intersects')]; o = []
    b = l.bounds; bx = shapely.box(b[0] - 8, b[1] - 8, b[2] + 8, b[3] + 8)
    for g in near:
        g = shapely.clip_by_rect(g, *bx.bounds)                          # (only the land around it: against the whole of Eurasia it took far too long)
        if g.area > bx.area * 0.99999: o.append(l); continue
        g = shapely.make_valid(g); m = l.intersection(g); inner = g.buffer(-0.9); edge = m.difference(inner)
        along = [x for x in getattr(edge, 'geoms', [edge]) if x.length > 6]                 # (a stretch that runs along the shore is the coast's, not a border)
        if along: m = m.difference(unary_union(along).buffer(0.002))
        o += [x for x in getattr(m, 'geoms', [m]) if x.geom_type == 'LineString' and x.length > 0.4 and x.intersects(inner)]
    return (k, {s: [np.asarray(shapely.simplify(x, t).coords, np.float32) for x in o] for s, t in LOD.items()}) if o else None
if __name__ == '__main__':
    t0 = time.time(); L = json.load(open(O + '/list.json')); I = []
    for i, t in L.items():
        a, b = bo.day(t.get('start_date')) or '0000', bo.day(t.get('end_date')) or '9999'; n = t.get('name:en') or t.get('name') or '?'
        if b > '1745' and a < '1951' and os.path.exists(f'{O}/rel/{i}.json') and not any(s in n for s in SKIP) and (a > '1500' or b < '9999'): I.append((i, n, a, b))
    N = {i: (n, a, b) for i, n, a, b in I}; R, WY = {}, {}
    with mp.Pool(4) as p:
        for r in p.imap_unordered(rel, [i for i, *_ in I], 4):
            if not r: continue
            i, G, er, w = r
            if er: print('bad', i, N[i], er, flush=True); continue
            R[i] = (*N[i], list(w), G); WY.update(w)
    print('countries', len(R), 'ways', len(WY), round(time.time() - t0), 's', flush=True); land()
    with mp.Pool(4) as p: Q = dict(x for x in p.imap_unordered(way, WY.items(), 64) if x)
    pickle.dump({'ways': Q, 'rel': R}, open(f'{D}/atlas/{AREA}/borders.pkl', 'wb'), 4); print('border lines', len(Q), round(time.time() - t0), 's', flush=True)
