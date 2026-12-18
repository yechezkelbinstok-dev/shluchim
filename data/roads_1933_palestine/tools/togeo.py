# traced road lines (scan pixels) -> GeoJSON in lon/lat, via the printed Palestine Grid
import sys, json
sys.path.insert(0, sys.argv[4])
from geo import Geo
G = Geo(sys.argv[1]); lines = json.load(open(sys.argv[2]))
feats = []
for L in lines:
    c = [[round(v, 5) for v in G.lonlat(x, y)] for x, y in L]
    feats.append({'type': 'Feature', 'properties': {'source': 'Survey of Palestine Motor Map, 2nd ed., 1933, 1:500,000 (motor roads, first and second class)'},
                  'geometry': {'type': 'LineString', 'coordinates': c}})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(sys.argv[3], 'w'), separators=(',', ':'))
print(len(feats), 'lines')
