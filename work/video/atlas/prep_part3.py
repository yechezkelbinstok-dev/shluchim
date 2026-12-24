# Part 3's own data -> atlas/world/{dots,nyc}.pkl: the dots by day (his site's list), the yeshivas of 1940-45, Morocco's schools, New York's streets and parks (US Census, TIGER 2023, public domain).
import os, sys, json, pickle, collections, numpy as np, shapefile, shapely; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import shape, box; from prep_world import S, O, pr, fix; REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')
D = json.load(open(S + '/jw/design/out/world_dots.json'))['dots']; R = json.load(open(REPO + '/data/history-records.json'))['records']
def near(a, b): return np.hypot((a[0] - b[0]) * np.cos(np.radians(a[1])), a[1] - b[1]) * 111.2
if 'look' in sys.argv:
    print(list(R[0])); M = [r for r in R if 'orocc' in json.dumps(r)]; print(len(M)); print(json.dumps(M[0], ensure_ascii=False)[:900]); sys.exit()
Q, M = [], []                                                          # Morocco: each place once, from its school's first day to its last (morocco_closings.py: the Joint's own lists)
for r in R:
    c = r.get('place') or {}; f = str(r.get('from') or '')
    if r['id'].startswith('mor-') and r['id'] != 'mor-network' and c.get('lon') and -13.5 < c['lon'] < -.9 and 27 < c['lat'] < 36 and '1950' <= f[:4] <= '1960': Q.append(((c['lon'], c['lat']), f, r.get('end'), c['name']))
for y in sorted({q[1] for q in Q if len(q[1]) == 4}):                  # (where only the year is known they come one after another over that year)
    k = [i for i, q in enumerate(Q) if q[1] == y]; k = list(np.random.default_rng(int(y)).permutation(k))
    for n, i in enumerate(k): m = (n + .5) / len(k) * (12 if y > '1950' else 6) + (0 if y > '1950' else 6); Q[i] = (Q[i][0], f'{y}-{int(m) + 1:02d}-{int(m % 1 * 27) + 1:02d}', *Q[i][2:])
Q = [(c, '1950-05-01' if n == 'Meknes' and f < '1951' else f + '-15' if len(f) == 7 else f, (e + '-12-28' if len(e) == 4 else (e + '-28')[:10]) if e else None, n) for c, f, e, n in Q]
for c, f, e, n in sorted(Q, key=lambda q: q[1]):
    k = next((m for m in M if near(m[0], c) < 5), None)
    if k is None: M.append([c, f, e, n])
    elif e is None or (k[2] and e > k[2]): k[2] = e
print('Morocco', len(M), sum(m[1] < '1953' for m in M), [m[1:] for m in M][:12])
T = []                                                                  # (a mosad of today in a town of that list: its dot goes on from where the school's ends, or it is the school's own)
for x, y, d, q, *e in D:
    m = next((m for m in M if near(m[0], (x, y)) < 6), None); d = max(d, '1950-05-01') if -13.5 < x < -.9 and 27 < y < 36 else d
    if m and d < '1970' and not m[2]: continue
    T.append((x, y, max(d, m[2]) if m and d < '1970' else d, bool(q), e[0] if e else None))
pickle.dump({'dots': T, 'morocco': [(*c, f, e, n) for c, f, e, n in M]}, open(O + '/dots.pkl', 'wb'))
if 'dots' in sys.argv: sys.exit()
def city(C, B, area, side):
    st = collections.defaultdict(list); B = box(*B)
    for c in C:
        r = shapefile.Reader(f'{S}/nyc/r{c}.zip'); F = [f[0] for f in r.fields[1:]]; i = F.index('MTFCC'); n = F.index('FULLNAME')
        for a, g in zip(r.records(), r.shapes()):
            if a[i] in ('S1100', 'S1200', 'S1400') and len(g.points) > 1 and B.bounds[0] < g.points[0][0] < B.bounds[2] and B.bounds[1] < g.points[0][1] < B.bounds[3]: st[a[i]].append((c + (a[n] or ''), np.asarray(g.points)))
    out = {}
    for k, v in st.items():
        P = [pr(shapely.LineString(p)) for _, p in v]
        if k == 'S1400':                                               # the long avenues apart from the side streets
            L = collections.defaultdict(float); [L.__setitem__(n, L[n] + q.length) for (n, _), q in zip(v, P)]; out['ave'] = [q for (n, _), q in zip(v, P) if len(n) > 5 and L[n] > side[0] and any(w in n for w in (' Ave', ' Blvd', ' Pkwy', 'Broadway', ' Tpke'))]; out['side'] = [q for (n, _), q in zip(v, P) if n[:5] in side[1]]
        else: out[k] = P
    out = {k: [np.asarray(z.coords, np.float32) for q in [shapely.line_merge(shapely.union_all([shapely.simplify(x, .012) for x in v]))] for z in shapely.get_parts(q)] for k, v in out.items() if v}
    r = shapefile.Reader(f'{S}/nyc/{area}.zip'); F = [f[0] for f in r.fields[1:]]; G = []
    for a, g in zip(r.records(), r.shapes()):
        if a[F.index('MTFCC')] in ('K2180', 'K2181', 'K2182', 'K2183', 'K2184', 'K2185', 'K2186', 'K2187', 'K2188', 'K2189', 'K2190', 'K2582') and shapely.box(*g.bbox).intersects(B):
            q = shapely.simplify(pr(fix(shape(g.__geo_interface__))), .012); G += [[np.asarray(p.exterior.coords, np.float32)] + [np.asarray(h.coords, np.float32) for h in p.interiors] for p in shapely.get_parts(q) if p.geom_type == 'Polygon' and p.area > .08]
    print({k: len(v) for k, v in out.items()}, len(G)); return {'roads': out, 'parks': G}
N = city(('36047', '36061', '36081', '36005', '36085', '36059', '36119', '34017', '34013', '34039', '34003'), (-74.45, 40.42, -73.35, 41.05), 'a36047', (7, ('36047', '36061', '36081')))
pickle.dump({'nyc': N, 'ca': city(('06037', '06059'), (-119.0, 33.5, -117.4, 34.45), 'a06', (22, ()))}, open(O + '/nyc.pkl', 'wb'))
