# The rivers, roads and railways of Eretz Yisroel in full detail (an OpenStreetMap extract), and the Dead Sea as it stood in 1929 (its shore at 392 m below the sea, from the elevation tiles).
#   python3 -I yisroel_get.py EXTRACT.pbf DEMDIR OUT.json
import sys, json, math, numpy as np, cv2, osmium
P, D, OUT = sys.argv[1:4]; O = {'rivers': [], 'rail': [], 'roads': []}
for w in osmium.FileProcessor(P, osmium.osm.NODE | osmium.osm.WAY).with_locations().with_filter(osmium.filter.EntityFilter(osmium.osm.WAY)).with_filter(osmium.filter.KeyFilter('waterway', 'railway', 'highway')):
    t = w.tags; k = 'rivers' if t.get('waterway') == 'river' else 'rail' if t.get('railway') in ('rail', 'abandoned', 'disused', 'razed', 'narrow_gauge') else 'roads' if t.get('highway') in ('motorway', 'trunk', 'primary', 'secondary', 'tertiary') else None
    if k:
        c = [[round(n.lon, 6), round(n.lat, 6)] for n in w.nodes if n.location.valid()]
        if len(c) > 1: O[k].append([t.get('name:en') or t.get('name') or '', t.get('railway') or t.get('highway') or '', c])
z = 11; k = 2 ** z; x0, x1 = int((35.3 + 180) / 360 * k), int((35.75 + 180) / 360 * k); ty = lambda la: int((1 - math.log(math.tan(math.radians(la)) + 1 / math.cos(math.radians(la))) / math.pi) / 2 * k); y0, y1 = ty(31.85), ty(30.85)
E = np.vstack([np.hstack([cv2.imread(f'{D}/{z}/{x}_{y}.png').astype(np.float32) for x in range(x0, x1 + 1)]) for y in range(y0, y1 + 1)]); E = E[..., 2] * 256 + E[..., 1] + E[..., 0] / 256 - 32768
E = cv2.GaussianBlur(E, (0, 0), 1.2); m = cv2.morphologyEx((E < -392).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); C, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(C, key=cv2.contourArea)[:, 0].astype(float)
O['dead_sea'] = [[a, b] for a, b in zip(((c[:, 0] + .5) / 256 + x0) / k * 360 - 180, np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * ((c[:, 1] + .5) / 256 + y0) / k)))))]
print({k: len(v) for k, v in O.items()}, sorted({r[0] for r in O['rivers']})[:60]); json.dump(O, open(OUT, 'w'), ensure_ascii=False)
