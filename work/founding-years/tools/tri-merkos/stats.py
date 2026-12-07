# Share of listings / dots with a founding year, outside the US, Canada and Israel
import json
from collections import Counter
g = json.load(open('/home/user/shetachim/web/data/centers.geojson'))
fy = json.load(open('/home/user/shetachim/data/founding-years.json'))['centers']
tot = yr = dots = dyr = 0; conf = Counter(); byc = Counter(); byy = Counter()
for f in g['features']:
    p = f['properties']
    if p['country'] in ('US', 'CA', 'ISR'): continue
    cs = [c for c in p['centers'] if not c.get('mushroom') and not c.get('formerly')]
    if not cs: continue
    dots += 1; got = False
    for c in cs:
        tot += 1; e = fy.get(str(c['id'])); byc[p['country']] += 1
        if e and e.get('year'): yr += 1; got = True; conf[e.get('confidence')] += 1; byy[p['country']] += 1
    dyr += got
print(f'listings {yr}/{tot} = {100*yr/tot:.1f}%   dots {dyr}/{dots} = {100*dyr/dots:.1f}%'); print(conf)
print([(c, byc[c], byy[c], f'{100*byy[c]/byc[c]:.0f}%') for c, _ in byc.most_common(15)])
