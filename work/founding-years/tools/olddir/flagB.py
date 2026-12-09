# Cities whose first Chabad year in our data comes after an old directory's Chabad line for that city.
import json, sys
L = json.load(open(sys.argv[1])); B = json.load(open('setB.json'))
out = []
for b in B:
    if b['first'] > 2004: continue
    rows = [r for r in L.get(b['city'], []) if r['lines']]
    if not rows: continue
    early = [r for r in rows if r['year'] < b['first']]
    if not early: continue
    out.append((b, sorted(early, key=lambda r: r['year'])))
print(len(out), 'cities flagged')
for b, rows in sorted(out, key=lambda x: (x[0]['country'], x[0]['city'])):
    print(f"\n### {b['country']} {b['city']}: our first {b['first']}")
    for i, name, typ, conf, y in b['listings']:
        if y and y <= 2004: print(f"   ours: {i} {name} | {typ} | {y} {conf}")
    seen = set()
    for r in rows:
        for l in r['lines'][:2]:
            if l[:60] in seen: continue
            seen.add(l[:60]); print(f"   {r['year']} {r['book'][:32]:32} {l[:220]}")
