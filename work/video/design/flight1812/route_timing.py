# The Alter Rebbe's whereabouts by date in the 1812 clip: the whole route as one line (roads where known, gentle arcs where not),
# and (moment, distance along it) knots from the dated stops. Then a check that he is never inside French-held land.
import json, datetime, math, numpy as np
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
A = json.load(open('out/w1812_anim.json')); R = A['route']
# the legs along the roads (roads.py), in world pixels (as anim1812.py does), so a reroute needs no rebuild of the French area
from pyproj import Transformer
from shapely.geometry import LineString
S = {s['name']: s for s in json.load(open('frames.json'))}['w1812']; W, H_ = S['W'], S['H']
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); kpx = S['k'] / 1000
for i, L in enumerate(json.load(open('route1812_roads.json'))):
    R[i].pop('road', None)
    if L:
        X, Y = T.transform([q[0] for q in L], [q[1] for q in L])
        line_ = LineString([(W / 2 + (x - xc) * kpx, H_ / 2 - (y - yc) * kpx) for x, y in zip(X, Y)]).simplify(0.7)
        R[i]['road'] = [[round(x, 1), round(y, 1)] for x, y in line_.coords]
def arc(a, b, bow, n=40):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
    cx, cy = mx + dy / L * L * bow, my - dx / L * L * bow
    return [[(1 - t) ** 2 * a[0] + 2 * (1 - t) * t * cx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * cy + t * t * b[1]] for t in np.linspace(0, 1, n)]
path, at = [], []
for i in range(len(R) - 1):
    seg = R[i]['road'] if R[i].get('road') else arc([R[i]['x'], R[i]['y']], [R[i + 1]['x'], R[i + 1]['y']], 0.1 if i % 2 else -0.1)
    if path: seg = seg[1:]
    at.append(len(path) - 1 if path else 0); path += [[round(x, 1), round(y, 1)] for x, y in seg]
at.append(len(path) - 1)
# at each town, the leg in and the leg out often share the last stretch of road (into the town centre and back out), or
# the road passes the town a little way off: cut such a dead end, joining the two legs where they come closest
def junctions(path, at):
    P = np.array(path, float); C = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    keep = np.ones(len(P), bool); moved = 0
    for m in at[1:-1]:
        best = None
        for a in range(m, -1, -1):
            if C[m] - C[a] > 60: break
            for b in range(m, len(P)):
                if C[b] - C[m] > 60: break
                arc = C[b] - C[a]; d = math.hypot(*(P[b] - P[a]))
                if arc > 6 and d < 0.3 * arc and (best is None or arc - d > best[0]): best = (arc - d, a, b)
        if best: keep[best[1] + 1:best[2]] = False; moved += 1
    idx = np.cumsum(keep) - 1; new_at = []
    for a in at:
        b = a
        while not keep[b]: b -= 1
        new_at.append(int(idx[b]))
    return [path[k] for k in range(len(P)) if keep[k]], new_at, moved
path, at, ncut = junctions(path, at)
print('dead ends cut at', ncut, 'towns')
cum = [0.0]
for p, q in zip(path, path[1:]): cum.append(cum[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
D = [cum[i] for i in at]                                   # distance of each stop along the route
# moments: arrive and leave each stop; if the dates leave no time for the road, keep a pace of 70 km a day (2.2 px per km)
H = lambda s, h=12: datetime.datetime.fromisoformat(s) + datetime.timedelta(hours=h)
OVR = {0: (None, H('1812-08-07', 7)), 1: (H('1812-08-09', 14), H('1812-08-14', 7)), 2: (H('1812-08-15', 8), H('1812-08-15', 20)),
       14: (None, H('1812-12-27', 10))}                    # Liadi left Friday morning; Krasny left Friday 6 Elul; Shabbos in Smolensk
knots = []; prev = None
for i, r in enumerate(R):
    arr, lv = H(r['arrive']), H(r['leave'])
    o = OVR.get(i, (None, None)); arr = o[0] or arr; lv = o[1] or lv
    if prev is not None:
        need = prev[0] + datetime.timedelta(days=(D[i] - prev[1]) / (70 * 2.2))
        if arr < need: arr = need
    if lv < arr: lv = arr
    if i == 0: arr = lv
    knots += [[arr.isoformat(), round(D[i], 1)], [lv.isoformat(), round(D[i], 1)]]
    prev = (lv, D[i])
A['path'] = path; A['pathd'] = [round(c, 1) for c in cum]; A['knots'] = knots
A['stops'] = [{'name': r['name'], 'd': round(D[i], 1), 'x': path[at[i]][0], 'y': path[at[i]][1], 'key': r['name'] in ('Liadi', 'Smolensk', 'Vladimir', 'Kursk', 'Piena', 'Haditch')} for i, r in enumerate(R)]
json.dump(A, open('out/w1812_anim.json', 'w'), separators=(',', ':'), ensure_ascii=False)
# the check: every 3 hours, is he inside the French-held land?
def where(t):
    ks = [(datetime.datetime.fromisoformat(a), b) for a, b in knots]
    if t <= ks[0][0]: dist = ks[0][1]
    elif t >= ks[-1][0]: dist = ks[-1][1]
    else:
        for (t0, d0), (t1, d1) in zip(ks, ks[1:]):
            if t0 <= t <= t1: dist = d0 + (d1 - d0) * ((t - t0).total_seconds() / max(1, (t1 - t0).total_seconds())); break
    j = int(np.searchsorted(cum, dist)); j = min(max(j, 1), len(path) - 1)
    u = (dist - cum[j - 1]) / max(1e-6, cum[j] - cum[j - 1]); return (path[j - 1][0] + (path[j][0] - path[j - 1][0]) * u, path[j - 1][1] + (path[j][1] - path[j - 1][1]) * u)
q0 = datetime.datetime.fromisoformat(A['q0'].replace('Z', '')); bad = []
t = datetime.datetime(1812, 8, 7, 7)
while t <= datetime.datetime(1812, 12, 27):
    n = int(round((t - q0).total_seconds() / 3600 / A['qstep']))
    if 0 <= n < len(A['q']) and A['q'][n]['held']:
        g = unary_union([Polygon(p[0], p[1:]).buffer(0) for p in A['q'][n]['held']])
        x, y = where(t)
        if g.buffer(4).contains(Point(x, y)): bad.append((t.isoformat(), round(g.exterior.distance(Point(x, y)) if g.geom_type == 'Polygon' else 0, 1)))
    t += datetime.timedelta(hours=3)
print('knots', len(knots), 'route px', round(cum[-1]), '| moments he is inside or within 2 km of French land:', len(bad), bad[:8])
