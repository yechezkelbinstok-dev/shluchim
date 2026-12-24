# Part 3's political map: the countries of 1947 to today out of Natural Earth's 1:10m units, joined and split by date (OWN below), coasts out of GSHHG and,
# where the camera comes near, OpenStreetMap's land. -> $ATLAS_DATA/atlas/world/{units,land,lakes,states}.pkl.   python3 prep_world.py [units|land|all]
import sys, os, json, pickle, zipfile, collections, numpy as np, shapefile, shapely; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import shape, box
S = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad'); O = S + '/atlas/world'; os.makedirs(O, exist_ok=True); NE = S + '/ne10/'
CSH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../data/history-borders-cshapes-world.geojson')      # CShapes 2.0, 1946-2019
R = 6378.137; LON0 = 10.                                               # Mercator in km at the equator, cut at 170 W
E1 = 0.0818191908426                                                   # (the earth as in the maps of Parts 1 and 2, so the picture carries over to the pixel)
def merc(la): f = np.radians(la); e = E1 * np.sin(f); return -R * np.log(np.tan(np.pi / 4 + f / 2) * ((1 - e) / (1 + e)) ** (E1 / 2))
def cut(g):                                                            # split at the edge of the map, so nothing runs across it
    e = LON0 - 180; a = shapely.intersection(g, box(-180, -90, e - 1e-9, 90)); b = shapely.intersection(g, box(e, -90, 180, 90)); return b if a.is_empty else shapely.GeometryCollection([a, b])
def pr(g): return shapely.transform(g, lambda c: np.stack([np.radians(np.where(c[:, 0] < LON0 - 180, c[:, 0] + 360, c[:, 0]) - LON0) * R, merc(np.clip(c[:, 1], -80, 83.6))], 1))
# scale of the picture (px a km of the projection at the equator) up to which -> how far a line may stray (km)
LOD = {.07: 5., .16: 2.2, .4: .9, 1.: .38}
# where the camera comes nearer: (W S E N): (tolerance km, coast)
REG = {'us': ((-93, 36, -66, 50), .16, 'h'), 'nyc': ((-75.6, 39.9, -72.4, 41.9), .012, 'osm'), 'ey': ((29, 26.5, 40, 35), .03, 'osm'), 'fr': ((-6, 41, 13, 53), .16, 'h'), 'ma': ((-19, 24, 2, 38), .16, 'h'), 'ca': ((-126, 30.5, -110, 40), .05, 'osm'), 'eu': ((-12, 34, 62, 66), .3, 'h')}
def recs(f): r = shapefile.Reader(f); F = [x[0] for x in r.fields[1:]]; return [(dict(zip(F, a)), g) for a, g in zip(r.records(), r.shapes())]
fix = lambda g: g if g.is_valid else shapely.make_valid(g)
def poly(g): return shapely.union_all([fix(p) for p in shapely.get_parts(shapely.get_parts(g)) if p.geom_type in ('Polygon', 'MultiPolygon')] or [shapely.Polygon()])
def units():
    U = {}
    for a, g in recs(NE + 'ne_10m_admin_0_map_units/ne_10m_admin_0_map_units.shp'):
        k = a['GU_A3']
        k = {'KNX': 'KOR', 'KNZ': 'PRK', 'SOX': 'SOM', 'SOP': 'SOM', 'SOL': 'SOM', 'SYU': 'SYR', 'SYX': 'SYR', 'BFR': 'BEL', 'BWR': 'BEL', 'BCR': 'BEL', 'GEG': 'GEO', 'GEA': 'GEO', 'NIR': 'GBR', 'WLS': 'GBR', 'ENG': 'GBR', 'SCT': 'GBR', 'IRK': 'IRQ', 'IRR': 'IRQ', 'SRV': 'SRB', 'SRS': 'SRB', 'BHF': 'BIH', 'BIS': 'BIH', 'BHB': 'BIH', 'USG': 'CUB', 'BRI': 'BRA', 'PRX': 'PRT', 'KAB': 'KAZ', 'WSB': 'CYP', 'ESB': 'CYP', 'CNM': 'CYP', 'CYN': 'CYP', 'SPI': 'CHL', 'BRT': 'SDN', 'KAS': 'IND', 'PNX': 'PNG', 'PNB': 'PNG', 'TZZ': 'TZA', 'FXX': 'FRA', 'NLX': 'NLD', 'NOW': 'NOR'}.get(k, k)
        if k in ('ATA', 'PGA', 'SCR', 'SER', 'BJN'): continue
        U.setdefault(k, []).append(fix(shape(g.__geo_interface__)))
    U = {k: shapely.union_all(v) for k, v in U.items()}
    A = collections.defaultdict(dict)
    for a, g in recs(S + '/ne/ne_10m_admin_1_states_provinces.shp'):
        if a['adm0_a3'] in ('DEU', 'EGY', 'YEM', 'MYS', 'CAN', 'IDN'): A[a['adm0_a3']][a['name']] = fix(shape(g.__geo_interface__))
    D = {}
    for a, g in recs(NE + 'ne_10m_admin_0_disputed_areas/ne_10m_admin_0_disputed_areas.shp'): D.setdefault((a['NAME'], a['ADM0_A3']), []).append(fix(shape(g.__geo_interface__)))
    def split(k, new, names=None, geom=None):
        g = shapely.union_all([A[k][n] for n in names]) if names else geom; g = shapely.intersection(g.buffer(1e-4), U[k]); g = poly(shapely.GeometryCollection([g])); U[k] = poly(shapely.GeometryCollection([shapely.difference(U[k], g)])); U[new] = shapely.union_all([U[new], g]) if new in U else g
    split('DEU', 'DDR', ['Sachsen', 'Brandenburg', 'Mecklenburg-Vorpommern', 'Thüringen', 'Sachsen-Anhalt', 'Berlin']); split('EGY', 'SINAI', geom=sinai()); split('YEM', 'YMD', ['Hadramawt', 'Al Mahrah', 'Lahij', '`Adan', 'Abyan', 'Shabwah', "Al Dali'"])
    split('MYS', 'BORNEO', ['Sabah', 'Sarawak', 'Labuan']); split('CAN', 'NFL', ['Newfoundland and Labrador']); split('IDN', 'WNG', ['Papua', 'Papua Barat'])
    split('VNM', 'VNS', geom=box(100, 5, 112, 17.0)); split('RUS', 'UKR', geom=shapely.union_all(D[('Crimea', 'RUS')])); split('ISR', 'GOLAN', geom=shapely.union_all(D[('Golan Heights', 'ISR')]))
    # what was not Israel's between 1948 and June 1967: East Yerushalayim, and the strips between the two lines of 1949 there and at Latrun (the owner, notes 140 and 160). Mount Scopus, held inside Jordan's side, is too small to be read as anything but a mistake: with the rest
    split('ISR', 'EJ', geom=shapely.union_all([g for k in ('East Jerusalem', "No Man's Land (Jerusalem)", "No Man's Land (Fort Latrun)", 'Mount Scopus') for g in D[(k, 'ISR')]]))
    # Jordan and Saudi Arabia before their exchange of 1965: the Hadda Agreement of 1925 and the British note of 1927 (US State Department, International Boundary Study 60)
    J = shapely.Polygon([(34.90, 29.4995), (34.98, 29.4968), (36.0, 29.29), (38, 29.5833), (38, 30), (37, 31.4167), (37, 31.5), (39, 32), (39.5, 32), (39.5, 34), (34.90, 34)])
    split('JOR', 'JSA', geom=shapely.difference(U['JOR'], J)); split('SAU', 'JSB', geom=shapely.intersection(U['SAU'], shapely.intersection(J, box(34, 29, 38.1, 31.42))))
    C = [(q['properties'], fix(shape(q['geometry']))) for q in json.load(open(CSH))['features']]; cs = lambda name, day: shapely.union_all([g for p, g in C if p['name'] == name and p['start'] <= day <= p['end']])
    split('SINAI', 'SINAIW', geom=shapely.Polygon([(33.88, 31.6), (33.88, 31.13), (34.25, 27.6), (32, 27.2), (31.5, 31.6)]))      # (back with Egypt by January 1980, up to the line of the peace treaty from El Arish to Ras Muhammad; the rest in April 1982)
    b = max(shapely.get_parts(shapely.intersection(cs('British Cameroons', '1950-01-01'), box(8, 3, 11.4, 7.3))), key=lambda q: q.area); split('CMR', 'CMS', geom=shapely.union_all([shapely.transform(b, lambda c, k=k: c - [k, 0]) for k in (0, .12, .24)]))
    U['YEM'] = shapely.union_all([U['YEM'], U.pop('YMD')]); split('YEM', 'YMD', geom=shapely.intersection(U['YEM'], cs("Yemen, People's Republic of", '1970-01-01').buffer(.01)))
    split('UKR', 'CRM', geom=shapely.union_all(D[('Crimea', 'RUS')])); split('UKR', 'UKE', geom=fix(shape(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ukraine_held.json'))))))      # (as on the website's map: Crimea from March 2014, the rest that Russia holds from the decrees of September 2022)
    return {k: v for k, v in U.items() if not v.is_empty}
def sinai():                                                           # east of the Suez Canal, by the canal itself (OpenStreetMap's land is in two there)
    b = (31.9, 27.5, 35.2, 31.6); G = [shapely.intersection(fix(shape(q.__geo_interface__)), box(*b)) for q in shapefile.Reader(S + '/coast/land4326/land_polygons.shp').iterShapes(bbox=b)]; g = next(p for p in shapely.get_parts(shapely.union_all(G)) if p.contains(shapely.Point(33.5, 30.2)))
    a = shapely.segmentize(shapely.simplify(shapely.Polygon(g.exterior), .002), .004); e = [c for c in a.exterior.coords if 29.85 < c[1] < 31.3 and c[0] < 32.75]; w = [(min((c[0] for c in e if abs(c[1] - y) < .012), default=None), y) for y in np.arange(29.93, 31.26, .01)]; w = [q for q in w if q[0]]
    return shapely.Polygon([(32.56, 29.6), *w, (32.36, 31.6), (35.4, 31.6), (35.4, 27.4), (34.0, 27.4), (32.7, 29.0)])
def one(G):
    """the same land, with every border one line, point for point the same on its two sides (else a line has holes where a piece was cut out)"""
    P = [(p, i) for i, g in enumerate(G) for p in shapely.get_parts(g) if p.geom_type == 'Polygon' and p.area > 0]; T = shapely.STRtree([p for p, _ in P]); F = shapely.get_parts(shapely.polygonize([q for q in shapely.get_parts(shapely.union_all([shapely.boundary(p) for p, _ in P], grid_size=.001))]))
    a, b = T.query(shapely.point_on_surface(F), predicate='intersects'); own = {}
    for i, j in zip(a, b): own[i] = min(own.get(i, 10 ** 9), P[j][1])
    E = shapely.boundary(F); T = shapely.STRtree(F)                    # (a hair of land between two pieces that is in neither: to the one it touches most)
    for i in range(len(F)):
        if i in own or 2 * F[i].area / E[i].length > .1: continue
        n = [(shapely.intersection(E[i], E[j]).length, own[j]) for j in T.query(F[i], predicate='intersects') if j in own]
        if len({o for v, o in n if v > 0}) > 1: own[i] = max(n)[1]
    H = collections.defaultdict(list); [H[o].append(F[i]) for i, o in own.items()]; print(len(F), 'faces', flush=True); return [shapely.coverage_union_all(H[i]) if H[i] else shapely.Polygon() for i in range(len(G))]
def build_units():
    U = units(); K = sorted(U); G = [pr(cut(U[k])) for k in K]; G = [poly(shapely.GeometryCollection([g])) for g in G]; G = [shapely.set_precision(g, .001) for g in G]; print(len(K), 'units', flush=True); out = {}; G = one(G)
    P, own = [], []
    for i, g in enumerate(G):
        for p in shapely.get_parts(g):
            if p.geom_type == 'Polygon' and p.area > 0: P.append(p); own.append(i)
    P = np.array(P); own = np.array(own); print(len(P), 'pieces', shapely.get_num_coordinates(P).sum(), flush=True)
    def lod(P, own, tol, clip=None):
        if clip is not None: q = shapely.intersection(P, clip); P2, o2 = [], []; [(P2.append(z), o2.append(o)) for x, o in zip(q, own) for z in shapely.get_parts(x) if z.geom_type == 'Polygon' and z.area > 0]; P, own = np.array(P2), np.array(o2)
        Q = shapely.coverage_simplify(P, tol) if shapely.geos_version >= (3, 12, 0) else shapely.simplify(P, tol); T = shapely.STRtree(P); a, b = T.query(P, predicate='intersects'); m = (a < b) & (own[a] != own[b]); L = collections.defaultdict(list)
        for i, j in zip(a[m], b[m]):                                   # the line two countries share
            l = shapely.intersection(shapely.boundary(Q[i]), shapely.boundary(Q[j])); l = [z for z in shapely.get_parts(l) if z.geom_type == 'LineString']
            if not l: continue
            l = shapely.line_merge(shapely.MultiLineString(l)); L[tuple(sorted((K[own[i]], K[own[j]])))] += [np.asarray(z.coords, np.float32) for z in shapely.get_parts(l)]
        F = collections.defaultdict(list)
        for q, o in zip(Q, own):
            for z in shapely.get_parts(q):
                if z.geom_type == 'Polygon' and not z.is_empty: F[K[o]].append([np.asarray(z.exterior.coords, np.float32)] + [np.asarray(r.coords, np.float32) for r in z.interiors])
        return dict(F), dict(L)
    for k, tol in LOD.items(): out[k] = lod(P, own, tol); print(k, sum(len(r) for v in out[k][0].values() for p in v for r in p), 'points', len(out[k][1]), 'borders', flush=True)
    for n, (b, tol, _) in REG.items(): out[n] = lod(P, own, tol, pr(box(*b))); print(n, sum(len(r) for v in out[n][0].values() for p in v for r in p), 'points', flush=True)
    pickle.dump(out, open(O + '/units.pkl', 'wb'))
    s = {}; L = []                                                     # the inner lines: the states, provinces
    for a, g in recs(NE + 'ne_10m_admin_1_states_provinces_lines/ne_10m_admin_1_states_provinces_lines.shp'):
        if a['ADM0_A3'] in ('USA', 'CAN', 'AUS'): L.append((a['ADM0_A3'], pr(shape(g.__geo_interface__))))
    for k, tol in list(LOD.items()) + [(n, v[1]) for n, v in REG.items()]:
        c = pr(box(*REG[k][0])) if k in REG else None; s[k] = [np.asarray(z.coords, np.float32) for _, l in L for q in [shapely.simplify(l if c is None else shapely.intersection(l, c), tol)] for z in shapely.get_parts(q) if z.geom_type == 'LineString' and len(z.coords) > 1]
    pickle.dump(s, open(O + '/states.pkl', 'wb')); print('states', {k: len(v) for k, v in s.items()})
# harbors built since then, taken off the coast of Eretz Yisroel: between two latitudes the shore runs straight (Ashdod's port, the marinas of Ashkelon, Tel Aviv and Herzliya, Hadera's power station)
SHORE = [(31.783, 31.875), (31.673, 31.697), (31.622, 31.652), (32.078, 32.101), (32.150, 32.178), (32.455, 32.482)]
def shore(land):
    """land: the 'ey' land as rings; the same with the harbors off"""
    P = [fix(shapely.Polygon(q[0], q[1:])) for q in land]; i = max(range(len(P)), key=lambda j: P[j].contains(shapely.Point(pr(shapely.Point(35.0, 32.0)).coords[0]))); g = P[i]
    for a, b in SHORE:
        e = []
        for la in (a, b): l = shapely.intersection(g, pr(shapely.LineString([(34.2, la), (35.0, la)]))); e.append((l.bounds[0], l.bounds[1]))
        (x0, y0), (x1, y1) = e; z = shapely.box(min(x0, x1) - 6, min(y0, y1), max(x0, x1) + 3, max(y0, y1)); r = max(x0, x1) + 3; g = shapely.union(shapely.difference(g, z), shapely.Polygon([(x0, y0), (x1, y1), (r, y1), (r, y0)]), grid_size=1e-4)
        P = [p if j == i or not p.intersects(z) else shapely.difference(p, z) for j, p in enumerate(P)]
    P[i] = max(shapely.get_parts(g), key=lambda q: q.area); return [[np.asarray(q.exterior.coords, np.float32)] + [np.asarray(r.coords, np.float32) for r in q.interiors] for p in P for q in shapely.get_parts(p) if q.geom_type == 'Polygon' and not q.is_empty]
def rims(land):                                                        # a marsh island of which only the rim is left today (Jamaica Bay): whole again
    o = []
    for q in land:
        g = fix(shapely.Polygon(q[0], q[1:])); h = shapely.convex_hull(g)
        if .3 < h.area < 3 and g.area < .16 * h.area and g.area / g.length < .03: g = max(shapely.get_parts(g.buffer(.35).buffer(-.35)), key=lambda z: z.area); q = [np.asarray(shapely.Polygon(g.exterior).exterior.coords, np.float32)]
        o.append(q)
    return o
def yenisei(land):
    """the river Yenisei: from afar its long mouth is a thin line down the middle of Russia, like a border. Land from Dudinka up"""
    import world; a, b = world.xy(79.5, 70.6), world.xy(93, 58); B = box(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])); t = shapely.Point(world.xy(92, 65)); o = []
    for q in land:
        g = shapely.Polygon(q[0], q[1:]); g = fix(g)
        if not g.contains(t): o.append(q); continue
        c = shapely.union_all([p for p in shapely.get_parts(shapely.intersection(g, B)) if p.geom_type == 'Polygon']); c = shapely.intersection(c.buffer(24, quad_segs=4).buffer(-24, quad_segs=4), B); g = shapely.union_all([g, c]); o += [[np.asarray(p.exterior.coords, np.float32)] + [np.asarray(r.coords, np.float32) for r in p.interiors] for p in shapely.get_parts(g) if p.geom_type == 'Polygon']
    return o
def build_land():
    z = zipfile.ZipFile(S + '/coast/gshhg.zip'); T = S + '/coast/gshhg'; land, lakes = {}, {}
    def get(res, lv):
        f = f'GSHHS_shp/{res}/GSHHS_{res}_L{lv}'
        for e in ('.shp', '.shx', '.dbf'):
            if not os.path.exists(f'{T}/{f}{e}'): z.extract(f + e, T)
        return [fix(shape(g.__geo_interface__)) for g in shapefile.Reader(f'{T}/{f}.shp').shapes()]
    rings = lambda g, a=0: [[np.asarray(p.exterior.coords, np.float32)] + [np.asarray(r.coords, np.float32) for r in p.interiors] for q in shapely.get_parts(g) for p in shapely.get_parts(q) if p.geom_type == 'Polygon' and p.area > a]
    x180 = (180 - LON0) * np.pi / 180 * R
    def whole(G):                                                      # (the land on both sides of 180 is one: no line down it)
        G = [p for g in G for p in shapely.get_parts(shapely.get_parts(g))]; m = np.array([p.bounds[0] < x180 + .5 and p.bounds[2] > x180 - .5 for p in G]); return [p for p, k in zip(G, m) if not k] + list(shapely.get_parts(shapely.union_all([p.buffer(.4) for p, k in zip(G, m) if k])))
    def lake(g):                                                       # a lake, not a stretch of a wide river (no rivers on this map, the owner, note 101)
        q = shapely.simplify(g, 1.5); w = 2 * q.area / max(1e-9, q.length); return q.area > 0 and (w > 9 or q.length / 2 / w < 16) and 12.57 * q.area / q.length ** 2 > .011      # (and not the lower Yenisei, which the source has as a lake of 36,000 km2)
    C = {r: (whole([pr(cut(g)) for g in get(r, 1)]), [q for q in (pr(cut(g)) for g in get(r, 2)) if lake(q)]) for r in ('i', 'h')}; print('read', flush=True)
    for k, tol in LOD.items():
        r = 'i' if k < .3 else 'h'; m = (1.2 / k) ** 2; cl = {.07: 2.6, .16: 1.9}.get(k); L = [g for g in C[r][0] if g.area > m]; L = [shapely.simplify(g.buffer(cl, quad_segs=2), cl * .3).buffer(-cl, quad_segs=2) if cl else g for g in L]; land[k] = [q for g in L for q in rings(shapely.simplify(g, tol))]; lakes[k] = [(float(g.area), q) for g in C[r][1] if g.area > (6 / k) ** 2 for q in rings(shapely.simplify(g, tol))]; print(k, sum(len(x) for q in land[k] for x in q), len(land[k]), len(lakes[k]), flush=True)
    for n, (b, tol, src) in REG.items():
        B = box(*b); c = pr(B)
        F2 = [q for q in (pr(g) for g in get('f', 2) if shapely.intersects(g, B))] if src == 'osm' else C['h'][1]
        if src == 'osm': g = shapely.union_all([fix(shapely.intersection(fix(shape(q.__geo_interface__)), B)) for f in [S + '/coast/land4326'] for p in [next(os.path.join(d, x) for d, _, y in os.walk(f) for x in y if x.endswith('.shp'))] for q in shapefile.Reader(p).iterShapes(bbox=b)], grid_size=1e-7); G = [pr(g)]
        else: G = [shapely.intersection(g, c) for g in C[src][0] if shapely.intersects(g, c)]
        land[n] = [q for g in G for q in rings(shapely.simplify(g, tol), (tol * 3) ** 2)]; lakes[n] = [(float(g.area), q) for g in F2 if shapely.intersects(g, c) and g.area > (.3 if src == 'osm' else 4) for q in rings(shapely.simplify(shapely.intersection(g, c), tol))]; print(n, sum(len(x) for q in land[n] for x in q), flush=True)
    land.update({k: yenisei(land[k]) for k in LOD})
    land['ey'] = shore(land['ey'])
    land['nyc'] = rims(land['nyc'])
    pickle.dump(land, open(O + '/land.pkl', 'wb')); pickle.dump(lakes, open(O + '/lakes.pkl', 'wb'))
if __name__ == '__main__':
    w = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if w in ('units', 'all'): build_units()
    if w in ('land', 'all'): build_land()
