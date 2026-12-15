# Cut the CShapes Europe set (ETH Zurich ICR, the European state system 1816 on, by year, with each unit's Holder and Status;
# CC BY-NC-SA 4.0, https://icr.ethz.ch/data/cshapes/) to the film's years before CShapes 2.0 takes over (units alive
# 1816-1886) and to Europe (12W-60E, 34N-72N). Clipped only, not simplified. The film's maps take their borders from it from
# the Congress of Vienna until 1886 (the owner, Dec 14: Cliopatria before 1816, CShapes Europe 1816-1885, CShapes 2.0 from 1886).
#   python3 -I cut_cshapes_eu.py cshapes_eu.geojson data/history-borders-cshapes-eu.geojson
import json, sys
from shapely.geometry import shape, mapping, box
from shapely import set_precision
src, out = sys.argv[1], sys.argv[2]
B = box(-12, 34, 60, 72); feats = []
for f in json.load(open(src))['features']:
    p = f['properties']
    if p['To'] < 1816 or p['From'] > 1886: continue
    g = shape(f['geometry']).buffer(0)
    if not g.intersects(B): continue
    g = set_precision(g.intersection(B), 0.0005)
    if g.is_empty: continue
    feats.append({'type': 'Feature', 'properties': {'name': p['Name'], 'id': p['Id'], 'holder': p['Holder'], 'status': p['Status'],
                  'from': p['From'], 'to': p['To']}, 'geometry': mapping(g)})
json.dump({'type': 'FeatureCollection', 'about': 'CShapes Europe (ETH Zurich ICR, CC BY-NC-SA 4.0, https://icr.ethz.ch/data/cshapes/), '
           'units alive 1816-1886 by year (from, to: the first and last year), clipped to 12W-60E, 34N-72N with '
           'work/history/cut_cshapes_eu.py.', 'features': feats}, open(out, 'w'), separators=(',', ':'))
print(len(feats), 'units')
