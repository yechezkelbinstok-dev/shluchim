# Eretz Yisroel in 1929: the Dead Sea was one sea (its southern basin full, joined by the Lynch Strait past the Lisan;
# today's data shows the north basin and the modern evaporation ponds apart), and the Hula lake was not yet drained (1950s).
# Outlines drawn from the known shores (approximate). python3 -I fix_lakes_il.py w1929il
import json, sys, numpy as np
from pyproj import Transformer
from shapely.geometry import Polygon
DEAD = [(35.470, 31.765), (35.520, 31.775), (35.560, 31.765), (35.585, 31.73), (35.590, 31.66), (35.580, 31.58), (35.565, 31.50), (35.560, 31.42),
        (35.565, 31.37), (35.540, 31.355), (35.500, 31.345), (35.470, 31.330), (35.455, 31.300), (35.470, 31.265), (35.510, 31.250), (35.540, 31.225),
        (35.545, 31.17), (35.520, 31.10), (35.480, 31.05), (35.430, 31.03), (35.395, 31.06), (35.385, 31.12), (35.395, 31.20), (35.405, 31.27),
        (35.395, 31.33), (35.385, 31.40), (35.390, 31.47), (35.405, 31.54), (35.425, 31.62), (35.440, 31.70), (35.455, 31.745)]
HULA = [(35.590, 33.115), (35.615, 33.120), (35.630, 33.105), (35.632, 33.085), (35.620, 33.065), (35.600, 33.060), (35.588, 33.075), (35.585, 33.098)]
for n in sys.argv[1:]:
    S = {s['name']: s for s in json.load(open('frames.json'))}[n]; F = json.load(open(f'out/{n}.json'))
    W, H = S['W'], S['H']; T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
    def ring(cs): x, y = T.transform([c[0] for c in cs], [c[1] for c in cs]); return [[round(W / 2 + (a - xc) * k, 1), round(H / 2 - (b - yc) * k, 1)] for a, b in zip(x, y)]
    dead = Polygon(ring(DEAD)).buffer(40)
    keep = [p for p in F['lakes'] if not Polygon(p[0]).buffer(0).centroid.within(dead)]
    print(n, 'lakes', len(F['lakes']), '->', len(keep) + 2)
    F['lakes'] = keep + [[ring(DEAD)], [ring(HULA)]]
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'))
