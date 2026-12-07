# World: new founding-years entries from decided-world.json's 'use' rows (therebbesimpact.com, Merkos), skipping a year
# after the center's chabad.org listing went up (estimated from its listing number, which runs in order of creation)
import json, bisect
from collections import Counter
D = '/tmp/claude-0/s/938014850218/scratchpad/tri/'
P = '/home/user/shetachim/data/founding-years.json'
res = json.load(open(D + 'decided-world.json')); data = json.load(open(P, encoding='utf-8'))
pts = json.load(open(D + 'idyear.json')); ids = [p[0] for p in pts]; ys = [p[1] for p in pts]
def listed(k):
    k = int(k); i = bisect.bisect_left(ids, k)
    if i == 0: return ys[0]
    if i >= len(ids): return ys[-1]
    a, b = pts[i - 1], pts[i]
    return a[1] + (b[1] - a[1]) * (k - a[0]) / max(1, b[0] - a[0])
OWNER = "owner, Dec 7: 'therebbes impact is takeh sourced form merkoz ... use that when there isn't currently a better source'"
n = Counter(); late = []
for k, r in res.items():
    if r['decision'] != 'use' or k in data['centers']: continue
    rec = r['rec']; L = listed(k) if k.isdigit() else 9999
    if rec['year'] > int(L) + 1:
        late.append((k, r['name'], r['country'], rec['year'], round(L, 1))); n['skipped: after its listing'] += 1; continue
    kind = "'Chabad Center' record" if rec['kind'] == 'center' else "'Shliach / Emissary' record (the director and his wife)"
    data['centers'][k] = {
        'name': r['name'], 'city': r['city'], 'shetach': r['shetach'], 'year': rec['year'], 'how': 'list',
        'source': 'https://therebbesimpact.com/', 'confidence': 'medium',
        'note': (f"therebbesimpact.com, from Merkos L'Inyonei Chinuch's records (the site names Merkos as the source of its center "
                 f"and shliach records; {OWNER}): its {kind} '{rec['title']}' gives {rec['year']} (the record's confidence: high). "
                 f"Medium until a source from the time turns up; no other source looked for yet."),
        'people': []}
    n['added'] += 1
open(P, 'w', encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
json.dump(late, open(D + 'late-world.json', 'w'), ensure_ascii=False)
print(n); print(late[:15])
