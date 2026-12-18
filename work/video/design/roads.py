# Route a journey along a road (or rail) network: shortest way between each pair of stops.
# Networks: GeoJSON line files with a weight each (lower = preferred). Gaps up to GAP_KM between lines are bridged.
import json, sys, math, numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
GAP_KM = 4.0
HUBS = []                                            # (lon, lat) of towns to join roads at; set before building a Net
def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))
class Net:
    # ends_km: road ends this near a town are joined to its centre. true_ends: only real dead ends count as ends (a traced
    # network split into pieces at every junction, as data/roads_1933_palestine is, would otherwise have an 'end' at every
    # junction, each joined straight to towns up to ends_km off and across small gaps to other roads: the 1929 rides took
    # those straight links instead of the roads)
    # gap_km: line ends bridged to other lines this near; hub_km: roads passing this near a town go through its centre
    def __init__(self, files, box=None, ends_km=12.0, true_ends=False, gap_km=GAP_KM, hub_km=2.5):
        ids, P, E, ends = {}, [], [], []
        def nid(c):
            k = (round(c[0], 3), round(c[1], 3))
            if k not in ids: ids[k] = len(P); P.append(k)
            return ids[k]
        for path, w in files:
            for f in json.load(open(path))['features']:
                g = f['geometry']
                if not g: continue
                lines = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates'] if g['type'] == 'MultiLineString' else []
                for L in lines:
                    if box and not any(box[0] <= x <= box[2] and box[1] <= y <= box[3] for x, y in L[:: max(1, len(L) // 8)] + [L[-1]]): continue
                    prev = None
                    dense = [L[0]]
                    for c0, c1 in zip(L, L[1:]):          # a point every km or so, so stops and gaps find the road
                        n_ = max(1, int(hav(c0, c1) / 1.0))
                        dense += [[c0[0] + (c1[0] - c0[0]) * j / n_, c0[1] + (c1[1] - c0[1]) * j / n_] for j in range(1, n_ + 1)]
                    for c in dense:
                        n = nid(c)
                        if prev is not None and prev != n: E.append((prev, n, hav(P[prev], P[n]) * w))
                        prev = n
                    ends += [nid(L[0]), nid(L[-1])]
        if true_ends:
            nb = {}
            for a_, b_, _ in E: nb.setdefault(a_, set()).add(b_); nb.setdefault(b_, set()).add(a_)
            ends = [e for e in ends if len(nb.get(e, ())) <= 1]
        self.P = np.array(P); self.tree = cKDTree(self.P * [math.cos(math.radians(54)), 1])
        # bridge small gaps: each line end to the nearest point of another line nearby
        for e in set(ends):
            q = self.P[e] * [math.cos(math.radians(54)), 1]
            for j in self.tree.query_ball_point(q, gap_km / 111):
                if j != e: E.append((e, j, hav(self.P[e], self.P[j]) * 1.5))
        # towns: roads on old atlases often stop at a town's edge; join every road end near a town centre to that centre
        raw = cKDTree(np.array(P) * [math.cos(math.radians(54)), 1])
        for lo, la in HUBS:
            q = np.array([lo, la]) * [math.cos(math.radians(54)), 1]
            near = set(raw.query_ball_point(q, hub_km / 111))                  # roads through the town
            dd, j = raw.query(q); near.add(int(j)) if dd * 111 < 30 else None   # or the nearest road, if not too far
            near |= {e for e in set(ends) if hav(P[e], (lo, la)) < ends_km}        # and roads that stop at its edge
            h = nid([lo, la])
            for e in near: E.append((e, h, hav(P[e], (lo, la))))
        self.P = np.array(P); self.tree = cKDTree(self.P * [math.cos(math.radians(54)), 1])
        self.E = np.array(E); self.n = len(P); self.G = self.graph()
    def graph(self, avoid=()):
        a = self.E
        if avoid:
            bad = np.zeros(self.n, bool)
            for lo, la, r in avoid:
                for j in self.tree.query_ball_point(np.array([lo, la]) * [math.cos(math.radians(54)), 1], r / 111): bad[j] = True
            a = a[~(bad[a[:, 0].astype(int)] | bad[a[:, 1].astype(int)])]
        n = self.n
        return coo_matrix((np.r_[a[:, 2], a[:, 2]], (np.r_[a[:, 0], a[:, 1]].astype(int), np.r_[a[:, 1], a[:, 0]].astype(int))), shape=(n, n)).tocsr()
    def snap(self, c):
        d, i = self.tree.query(np.array(c) * [math.cos(math.radians(54)), 1]); return i, d * 111
    def route(self, a, b, avoid=()):
        ia, da = self.snap(a); ib, db = self.snap(b)
        dist, pred = dijkstra(self.graph(avoid) if avoid else self.G, indices=ia, return_predecessors=True)
        if not np.isfinite(dist[ib]): return None, da, db
        path = [ib]
        while path[-1] != ia: path.append(pred[path[-1]])
        mid = [list(map(float, self.P[i])) for i in path[::-1]]
        # cut where the road passes closest to each town, so a leg never overshoots a town and comes back
        ka = int(np.argmin([hav(q, a) for q in mid[: max(1, len(mid) // 2)]])); kb = len(mid) // 2 + int(np.argmin([hav(q, b) for q in mid[len(mid) // 2:]]))
        pts = [list(a)] + mid[ka:kb + 1] + [list(b)]
        return pts, da, db
if __name__ == '__main__':
    R = json.load(open('route1812.json'))
    HUBS[:] = [(37.62, 55.75), (32.05, 54.78), (39.74, 54.63), (41.45, 52.72), (38.50, 52.62), (36.08, 52.97), (36.19, 51.73), (40.41, 56.13), (34.30, 55.21), (33.30, 54.91), (36.02, 55.51)] + [(r['lon'], r['lat']) for r in R]
    net = Net([('../roads/post_roads.geojson', 1.0), ('../roads/carriage_roads.geojson', 1.3)], box=(20, 48, 45, 60))
    MOSCOW = [(37.62, 55.75, 45)]                     # held by the French 14 Sep - 19 Oct: the legs of those weeks keep clear
    # where the 1820s atlas has no road between two stops (Vladimir-Ryazan across the Meshchera, Yelets-Livny, Pena-Haditch),
    # the main road of today (Natural Earth 10m roads) stands in: these mostly follow the old tracts
    HUBS[:] = [(r['lon'], r['lat']) for r in R]
    net2 = Net([('../ne_roads/roads_box.geojson', 1.0)], box=(28, 48, 45, 58))
    legs, report = [], []
    for i, (a, b) in enumerate(zip(R, R[1:])):
        A, B = (a['lon'], a['lat']), (b['lon'], b['lat'])
        avoid = MOSCOW if '1812-09-14' <= (a.get('end') or a['date']) <= '1812-10-19' else ()   # legs that set out while the French held Moscow
        straight = hav(A, B); cand = []
        for nt, src in ((net, 'road 1820s'), (net2, 'road today (Natural Earth)')):
            pts, da, db = nt.route(A, B, avoid)
            km = sum(hav(p, q) for p, q in zip(pts, pts[1:])) if pts else None
            if pts is not None and km < 1.9 * straight + 25: cand.append((km, src, pts, da, db))
        # the 1820s atlas is the first choice; but it misses many roads, so where its way is a long detour (over 1.15 times
        # today's main road between the same towns) today's road, which mostly follows the old tract, is nearer the truth
        if len(cand) == 2 and cand[0][0] > 1.15 * cand[1][0]: cand = cand[1:]
        ok = bool(cand)
        if ok: km, src, pts, da, db = cand[0]
        legs.append(pts if ok else None)
        report.append(f"{a['he']} -> {b['he']}: {src if ok else 'direct'} {round(km) if km else '-'} km (straight {round(straight)}), snap {da:.1f}/{db:.1f} km")
    print('\n'.join(report))
    json.dump(legs, open('route1812_roads.json', 'w'))
