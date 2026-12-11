# Cut Cliopatria (Seshat, CC BY 4.0) to the history video's years (1745-1950) and region, simplified.
import json, sys
from shapely.geometry import shape, mapping, box
from shapely import set_precision
src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))
B = box(-130, 10, 75, 75)   # North America to the Urals and Central Asia's edge; Europe, North Africa, the Middle East
feats = []
for f in d['features']:
    p = f['properties']
    if p['ToYear'] < 1745 or p['FromYear'] > 1950: continue
    g = shape(f['geometry'])
    if not g.intersects(B): continue
    g = g.intersection(B)
    g = set_precision(g, 0.001)
    if g.is_empty: continue
    feats.append(dict(type='Feature', properties={k: p[k] for k in ('Name', 'FromYear', 'ToYear', 'Type', 'MemberOf', 'Wikipedia')},
                      geometry=mapping(g)))
json.dump(dict(type='FeatureCollection',
               about='Borders 1745-1950 for the history video, cut from Cliopatria v0.2.2 (Seshat Global History Databank, CC BY 4.0, '
                     'https://doi.org/10.5281/zenodo.24518977). Each feature is a polity between FromYear and ToYear; clipped only; '
                     'clipped to 130W-75E, 10N-75N. Cut with work/history/cut_clio.py, then made topological and simplified with mapshaper (see that file).',
               features=feats), open(out, 'w'), separators=(',', ':'))
print(len(feats), 'features')
# Then, so neighbouring polities share one simplified border (no slivers) and repeated year-slices share arcs:
#   mapshaper <out> -rename-layers borders -simplify interval=1500 keep-shapes -o format=topojson quantization=200000 data/history-borders.topojson
