# Rivers with their size rank kept, so the page can draw big rivers heavier than small ones.
import json, sys, numpy as np
from pyproj import Transformer
from shapely.geometry import shape, box
W, H = 1920, 1080
RIV = [(f['properties'].get('scalerank', 9), shape(f['geometry'])) for f in json.load(open('rivers8.json'))['features'] if f['geometry']]
SPECS = {s['name']: s for s in json.load(open('frames.json'))}
for n in sys.argv[1:]:
    s = SPECS[n]; F = json.load(open(f'out/{n}.json'))
    W, H = s.get('W', 1920), s.get('H', 1080)
    T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    VB = box(*s['vb']) if s.get('vb') else box(s['center'][0] - 30, s['center'][1] - 16, s['center'][0] + 30, s['center'][1] + 16); out = []
    for r, g in RIV:
        if r > s.get('river_rank', 7) or not g.intersects(VB): continue
        g = g.intersection(VB)
        for l in getattr(g, 'geoms', [g]):
            if l.geom_type != 'LineString' or len(l.coords) < 2: continue
            c = np.asarray(l.coords); x, y = T.transform(c[:, 0], c[:, 1])
            out.append([r, [[round(W / 2 + (a - xc) * k, 1), round(H / 2 - (b - yc) * k, 1)] for a, b in zip(x, y)]])
    F['rivers2'] = out; json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False); print(n, len(out), 'rivers')
