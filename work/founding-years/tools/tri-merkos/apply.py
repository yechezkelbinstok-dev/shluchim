# Apply decided.json's 'use' rows to data/founding-years.json
import json
D = '/tmp/claude-0/s/938014850218/scratchpad/tri/'
P = '/home/user/shetachim/data/founding-years.json'
res = json.load(open(D + 'decided.json')); data = json.load(open(P, encoding='utf-8'))
OWNER = "owner, Dec 7: 'therebbes impact is takeh sourced form merkoz ... use that when there isn't currently a better source'"
n = 0
for k, r in res.items():
    if r['decision'] != 'use': continue
    e = data['centers'][k]; rec = r['rec']
    kind = "'Chabad Center' record" if rec['kind'] == 'center' else "'Shliach / Emissary' record (the director and his wife)"
    before = e.get('note') or ''
    was = {'low-directory': f"Before: LOW {e.get('year')}", 'range': 'Before: only a range', 'open': 'Before: open',
           'fallback': 'Before: no year (listing fallback)', 'low-tri': 'Before: the same year as an interim LOW'}[r['target']]
    note = (f"therebbesimpact.com, from Merkos L'Inyonei Chinuch's records (the site names Merkos as the source of its center "
            f"and shliach records; {OWNER}): its {kind} '{rec['title']}' gives {rec['year']} (the record's confidence: high). "
            f"Medium until a source from the time turns up. {was}. {before}").strip()
    new = {}
    for key, val in e.items():
        if key == 'year': new['year'] = rec['year']
        elif key == 'how': new['how'] = 'list'
        elif key == 'confidence': new['confidence'] = 'medium'
        elif key == 'source': new['source'] = 'https://therebbesimpact.com/'
        elif key == 'note': new['note'] = note
        else: new[key] = val
    for key, val in (('year', rec['year']), ('how', 'list'), ('confidence', 'medium'), ('source', 'https://therebbesimpact.com/'), ('note', note)):
        new.setdefault(key, val)
    if r['target'] in ('open', 'fallback'): new.pop('lead', None)
    data['centers'][k] = new; n += 1
ab = data['about']
old = "list (a published list of institutions with years; therebbesimpact.com, unsourced, counts only as a lead, so 'low')"
assert old in ab
data['about'] = ab.replace(old, "list (a published list of institutions with years; therebbesimpact.com's 'Chabad Center' and 'Shliach / Emissary' records come from Merkos L'Inyonei Chinuch, which the site names as their source (owner, Dec 7: 'therebbes impact is takeh sourced form merkoz ... use that when there isn't currently a better source'): where nothing better has been found, its year for the center, or for the director's couple at their only center, is used when the record's own confidence is 'high', as 'medium')")
open(P, 'w', encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
print(n, 'entries updated')
