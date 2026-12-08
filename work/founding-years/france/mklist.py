import json, collections
S = 'work/founding-years/france'  # reads api/<id>.json; meta/<id>.txt (chabad.org listing-date pages) were not kept
r = json.load(open('web/data/research.json'))
rows = [x for x in r['rows'] if x[3] == 'france']
ext = [x for x in rows if x[0].startswith('extra')]
print('extras', len(ext), [e[:3] for e in ext[:5]])
out = []
for x in rows:
    i = x[0]
    d = {'id': i, 'name': x[1], 'city': x[2], 'country': x[4], 'year': x[7], 'status': x[10], 'how': x[11], 'source': x[12]}
    if not i.startswith('extra'):
        a = json.load(open(f'{S}/api/{i}.json'))
        m = open(f'{S}/meta/{i}.txt').read().strip()
        d['listed'] = m.split(':')[-1].strip('"') if m else None
        d['site'] = a.get('url')
        ad = a.get('address') or {}
        d['addr'] = ', '.join(str(ad.get(k)) for k in ('address-line1', 'city', 'zip-code') if ad.get(k)) if isinstance(ad, dict) else str(ad)
        d['personnel'] = [' '.join(str(p.get(k) or '') for k in ('title', 'first-name', 'last-name')).strip() for p in a.get('personnel') or []]
        par = a.get('parent') or a.get('parent-mosad') or {}
        d['parent'] = par.get('name') if isinstance(par, dict) else par
        d['type'] = (a.get('center-type') or {}).get('name')
    out.append(d)
json.dump(out, open(f'{S}/list.json', 'w'), indent=1, ensure_ascii=False)
a = json.load(open(f'{S}/api/{rows[0][0]}.json')); print(sorted(a.keys()))
print(collections.Counter(d['status'] for d in out))
und = [d for d in out if d['status'] == 'none']
print(collections.Counter((d.get('listed') or 'extra')[:4] for d in und))
print(collections.Counter(d.get('type') for d in und))
