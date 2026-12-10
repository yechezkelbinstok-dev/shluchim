# Dec 10, owner: "please use the video for those ones. Keep it low because it doesn't necessarily establish a particular
# center. We're just assuming." The five countries whose first center's year rested only on The Rebbe's Impact take the
# roll call's year established, LOW. python3 -I work/founding-years/rollcall/apply3.py (run once)
import json
SP = 'data/sources/kinus-5787-roll-call.json'
by = {r['name']: r for r in json.load(open(SP, encoding='utf-8'))['countries']}
path = 'data/founding-years.json'
data = json.load(open(path, encoding='utf-8')); C = data['centers']
for i, country in (('117877', 'Tunisia'), ('3252539', 'New Caledonia'), ('117868', 'Scotland'),
                   ('117872', 'South Africa'), ('118417', 'Estonia')):
    c = C[i]; y = by[country]['since']
    if c['year'] == y: print('done', i); continue
    before = f"Before: {c['year']} ({c.get('confidence')}, {c.get('source')})."
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): c.pop(k, None)
    c.update(year=y, how='list', confidence='low', source=SP)
    c['note'] = (f"Kinus roll calls 2024-2026: {country}, established {y}; taken as this center's year because it is the "
                 f"country's first center (owner, Dec 10: 'use the video for those ones. Keep it low because it doesn't "
                 f"necessarily establish a particular center. We're just assuming.'). {before} " + c.get('note', '')).strip()
    print(i, c['name'], y)
open(path, 'w', encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
