# Cut CShapes 2.0 (ETH Zurich ICR; Schvitz, Girardin, Ruegger, Weidmann, Cederman and Gleditsch 2022; CC BY-NC-SA 4.0,
# https://icr.ethz.ch/data/cshapes/) to the history video's years (units alive 1886-1950) and region (130W-75E, 10N-75N).
# Clipped only, not simplified. Dates as ISO (start, end: the unit's first and last day).
#   python3 -I cut_cshapes.py CShapes-2.0.geojson data/history-borders-cshapes.geojson
import json, sys
from shapely.geometry import shape, mapping, box
from shapely import set_precision
src, out = sys.argv[1], sys.argv[2]
B = box(-130, 10, 75, 75); feats = []
for f in json.load(open(src))['features']:
    p = f['properties']
    if p['gweyear'] < 1886 or p['gwsyear'] > 1950: continue
    g = shape(f["geometry"]).buffer(0)
    if not g.intersects(B): continue
    g = set_precision(g.intersection(B), 0.0005)
    if g.is_empty: continue
    feats.append({'type': 'Feature', 'properties': {'name': p['cntry_name'], 'gwcode': p['gwcode'],
                  'start': '%04d-%02d-%02d' % (p['gwsyear'], p['gwsmonth'], p['gwsday']), 'end': '%04d-%02d-%02d' % (p['gweyear'], p['gwemonth'], p['gweday'])},
                  'geometry': mapping(g)})
json.dump({'type': 'FeatureCollection', 'about': 'CShapes 2.0 (ETH Zurich ICR, CC BY-NC-SA 4.0, https://icr.ethz.ch/data/cshapes/), units alive '
           '1886-1950, clipped to 130W-75E, 10N-75N with work/history/cut_cshapes.py. Its errors for these years are put right in '
           'work/history/cshapes_sets.py.', 'features': feats}, open(out, 'w'), separators=(',', ':'))
print(len(feats), 'units')
