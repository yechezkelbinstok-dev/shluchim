# Add town names to a built canvas (out/NAME.json 'towns'), placed by lon/lat with the canvas's own spec in frames.json.
#   python3 -I add_towns.py NAME "lon,lat,Name,rank" ...     (a name already there is moved, not doubled)
import json, sys
from pyproj import Transformer
n = sys.argv[1]; S = {s['name']: s for s in json.load(open('frames.json'))}[n]
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
F = json.load(open(f'out/{n}.json'))
for a in sys.argv[2:]:
    lon, lat, nm, rk = a.split(','); x, y = T.transform(float(lon), float(lat))
    F['towns'] = [t for t in F['towns'] if t[2] != nm] + [[round(S['W'] / 2 + (x - xc) * k, 1), round(S['H'] / 2 - (y - yc) * k, 1), nm, int(rk)]]
    print(n, nm, F['towns'][-1][:2])
json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
