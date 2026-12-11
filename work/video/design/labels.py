# Country and region names for each frame, placed by longitude/latitude, written into the frame JSON in pixels.
import json, sys
from pyproj import Transformer
W, H = 1920, 1080
L = {
 'o1_birth':      [(26.6, 52.7, 'POLAND–LITHUANIA', 'c'), (36.0, 55.2, 'RUSSIAN EMPIRE', 'c')],
 'o2_lubavitch':  [(30.1, 54.62, 'POLAND–LITHUANIA', 'c'), (31.75, 55.25, 'RUSSIAN EMPIRE', 'c')],
 'o3_mezritch':   [(24.8, 53.3, 'POLAND–LITHUANIA', 'c'), (35.5, 55.0, 'RUSSIAN EMPIRE', 'c'), (23.2, 49.4, 'HABSBURG MONARCHY', 'c')],
 'a1_newyork':    [(-76.4, 42.6, 'UNITED STATES', 'c')],
 'a2_washington': [(-78.2, 40.9, 'UNITED STATES', 'c')],
 'a3_chicago':    [(-79.6, 45.3, 'CANADA', 'c'), (-84.2, 38.7, 'UNITED STATES', 'c')],
 'p1_arrest':     [(35.0, 58.6, 'RUSSIAN EMPIRE', 'c'), (21.6, 53.6, 'PRUSSIA', 'c'), (27.6, 53.2, 'PALE OF SETTLEMENT', 'pale')],
 'p2_1915':       [(38.5, 53.2, 'RUSSIAN EMPIRE', 'c'), (31.0, 49.3, 'PALE OF SETTLEMENT', 'pale'), (21.4, 54.35, 'GERMAN EMPIRE', 'c'), (22.6, 49.25, 'AUSTRIA-HUNGARY', 'c'), (24.3, 53.0, 'held by Germany', 'held'), (24.0, 50.95, 'held by Austria-Hungary', 'held')],
}
SPECS = {s['name']: s for s in json.load(open('frames.json'))}
for n in sys.argv[1:]:
    s = SPECS[n]; T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    F = json.load(open(f'out/{n}.json')); F['labels'] = []
    for lon, lat, t, kind in L.get(n, []):
        x, y = T.transform(lon, lat); F['labels'].append([round(W / 2 + (x - xc) * k), round(H / 2 - (y - yc) * k), t, kind])
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False); print(n, F['labels'])
