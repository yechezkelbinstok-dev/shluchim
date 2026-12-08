# Town level: a Rebbe's Impact couple placed in a town at least 2 years before every year we have for that town,
# whose surname is on no Chabad center's staff within 15 km today.
import json, re, math, unicodedata
from collections import defaultdict, Counter
exec(open('/tmp/claude-0/-home-user-shetachim/8b929c7b-b716-5996-b14d-06dc4cddbb01/scratchpad/prev/earlier.py').read().split('FY=json.load')[0].replace("D_NEAR=float(sys.argv[1]) if len(sys.argv)>1 else 3.0","D_NEAR=3.0"))
FY=json.load(open(R+'data/founding-years.json'))['centers']
norm=lambda s: re.sub(r'[^a-z]','',asc(re.sub(r',.*','',s or '')))
town=defaultdict(list)   # (normcity) -> listing ids
for k,(lat,lon,c) in geo.items(): town[norm(c.get('city'))].append(k)
out=[]
seen=set()
for s in cou:
    t=norm(s['city'])
    if not t or t not in town: continue
    ks=[k for k in town[t] if km(s['lat'],s['lon'],geo[k][0],geo[k][1])<=30]
    if not ks: continue
    around=near_listings(s['lat'],s['lon'],15)
    if any(word_in(sn,s['title']) for k2 in around for sn in surnames(geo[k2][2])): continue
    yrs=[(FY[k]['year'],k) for k in ks if k in FY and FY[k].get('year')]
    if not yrs: continue
    y0,k0=min(yrs)
    if s['year']>y0-2: continue
    out.append(dict(town=s['city'], couple=s['title'], cyear=s['year'], first=y0, first_id=k0, first_name=FY[k0]['name'],
                    conf=FY[k0]['confidence'], shetach=FY[k0].get('shetach'), n_listings=len(ks), n_dated=len(yrs)))
# group by town
by=defaultdict(list)
for o in out: by[(o['town'],o['first_id'])].append(o)
rows=[]
for (t,k),L in by.items():
    L.sort(key=lambda o:o['cyear'])
    rows.append(dict(town=t, id=k, name=L[0]['first_name'], first=L[0]['first'], conf=L[0]['conf'], shetach=L[0]['shetach'],
                     n_listings=L[0]['n_listings'], couples=[(o['cyear'],o['couple']) for o in L]))
rows.sort(key=lambda r:(r['shetach'] or '', r['town']))
json.dump(rows, open('/tmp/claude-0/-home-user-shetachim/8b929c7b-b716-5996-b14d-06dc4cddbb01/scratchpad/prev/towns.json','w'), ensure_ascii=False, indent=1)
print(len(rows), Counter(r['conf'] for r in rows), Counter(min(r['n_listings'],4) for r in rows))
for r in rows: print(f"{r['id']} | {r['town']} | {r['name'][:34]} | {r['first']} {r['conf']} | listings {r['n_listings']} | "+'; '.join(f'{y} {c}' for y,c in r['couples'][:3]))
