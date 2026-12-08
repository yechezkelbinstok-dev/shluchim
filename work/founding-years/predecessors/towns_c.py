# Town level, center records: a Rebbe's Impact center in a town at least 2 years before every year we have there,
# whose name shares no distinctive word with any listing in that town today.
import json, re
from collections import defaultdict, Counter
exec(open('/tmp/claude-0/-home-user-shetachim/8b929c7b-b716-5996-b14d-06dc4cddbb01/scratchpad/prev/towns.py').read().split('out=[]')[0])
STOP=set('chabad lubavitch jabad habad beth beit beis bet of the and center centre jewish house for in at de la le du del des community synagogue shul school rabbi house'.split())
def words(s, extra=()):
    return {w for w in re.findall(r'[a-z]{3,}', asc(s)) if w not in STOP and w not in extra}
cen=[r for r in recs if r['cat']=='Chabad Center']
out=[]
for s in cen:
    t=norm(s['city'])
    if not t or t not in town: continue
    ks=[k for k in town[t] if km(s['lat'],s['lon'],geo[k][0],geo[k][1])<=30]
    yrs=[(FY[k]['year'],k) for k in ks if k in FY and FY[k].get('year')]
    if not yrs: continue
    y0,k0=min(yrs)
    if s['year']>y0-2: continue
    tw=set(re.findall(r'[a-z]{3,}',asc(s['city'])))
    w=words(s['title'],tw)
    if any(w & words(geo[k][2].get('name','')+' '+(geo[k][2].get('nativeName') or ''),tw) for k in near_listings(s['lat'],s['lon'],15)): continue
    out.append((s['city'], s['year'], s['title'], y0, k0, FY[k0]['name'], FY[k0]['confidence'], len(ks)))
out.sort()
print(len(out))
for o in out: print(f"{o[4]} | {o[0]} | {o[5][:34]} | {o[3]} {o[6]} | n{o[7]} | {o[1]} {o[2]}")
json.dump(out, open('/tmp/claude-0/-home-user-shetachim/8b929c7b-b716-5996-b14d-06dc4cddbb01/scratchpad/prev/towns_c.json','w'), ensure_ascii=False, indent=1)
