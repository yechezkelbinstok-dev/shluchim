# The same center in The Rebbe's Impact records (same town, same name) with a year at least 2 before ours
import json, re
from collections import defaultdict, Counter
exec(open('/tmp/claude-0/-home-user-shetachim/8b929c7b-b716-5996-b14d-06dc4cddbb01/scratchpad/prev/towns.py').read().split('out=[]')[0])
key=lambda s: re.sub(r'[^a-z0-9]','',asc(s))
cen=[r for r in recs if r['cat']=='Chabad Center']
out=[]
for k,e in FY.items():
    y=e.get('year')
    if not y or k not in geo: continue
    lat,lon,c=geo[k]
    names={key(c.get('name','')), key(c.get('nativeName') or '')}-{''}
    best=None
    for s in cen:
        if key(s['title']) not in names: continue
        if km(lat,lon,s['lat'],s['lon'])>15: continue
        if not best or s['year']<best['year']: best=s
    if best and best['year']<=y-2:
        out.append(dict(id=k, name=e['name'], city=e.get('city'), shetach=e.get('shetach'), year=y, conf=e['confidence'],
                        how=e.get('how'), src=(e.get('source') or '')[:70], tri=best['year'], staff=sorted(surnames(c))))
out.sort(key=lambda o:(o['conf'],o['shetach'] or ''))
json.dump(out, open('/tmp/claude-0/-home-user-shetachim/8b929c7b-b716-5996-b14d-06dc4cddbb01/scratchpad/prev/same.json','w'), ensure_ascii=False, indent=1)
print(len(out), Counter(o['conf'] for o in out), Counter('tri' if 'therebbesimpact' in o['src'] else 'other' for o in out))
for o in out: print(f"{o['id']} | {o['name'][:34]} | {o['city']} | ours {o['year']} {o['conf']} | TRI {o['tri']} | {','.join(o['staff'])[:20]} | {o['src'][:55]}")
