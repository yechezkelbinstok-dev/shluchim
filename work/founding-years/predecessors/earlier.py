# Earlier couples in The Rebbe's Impact records near each dated center, whose surname runs nothing nearby today
import json, re, math, unicodedata, sys
from collections import Counter, defaultdict
R='/home/user/shetachim/'; C=R+'.cache/therebbesimpact'
D_NEAR=float(sys.argv[1]) if len(sys.argv)>1 else 3.0
def inner(n):
    o=json.load(open(f'{C}/resp-{n}.txt')); s=o['p']['v'][0]['p']['v'][0]['s']
    try: return json.loads(s)
    except Exception: return json.loads(json.loads('"'+s+'"'))
o=json.load(open(f'{C}/resp-1.txt')); catname={x['p']['v'][0]['s']:x['p']['v'][1]['s'] for x in o['p']['v'][0]['a']}
d2=inner(2); d3=inner(3); cats=[catname.get(c,'?') for c in d2['categories']]
S=d2['strings']
asc=lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii','ignore').decode().lower()
recs=[]
for i,p in enumerate(d2['rplace']):
    c=d2['rcat'][i]
    if c<0: continue
    cat=cats[c]
    if cat not in ('Shliach / Emissary','Chabad Center'): continue
    city=S[d2['pcity'][p]] if d2['pcity'][p]>=0 else (S[d2['ploc'][p]].split(',')[0] if d2['ploc'][p]>=0 else '')
    recs.append(dict(cat=cat, lat=d2['plat'][p], lon=d2['plng'][p], year=d2['ryear'][i], title=d3['titles'][d3['rtitle'][i]], city=city, place=p))
cou=[r for r in recs if r['cat']=='Shliach / Emissary']
def km(a,b,c,d): return math.hypot((a-c)*111,(b-d)*111*math.cos(math.radians(a)))
geo={}
for f in json.load(open(R+'web/data/centers.geojson'))['features']:
    lon,lat=f['geometry']['coordinates'][:2]
    for c in f['properties']['centers']: geo[str(c['id'])]=(lat,lon,c)
def surnames(c):
    return {asc(x.get('lastName')) for x in c.get('personnel') or [] if x.get('lastName') and len(x['lastName'])>=3}
# grid index of listings for "explained" check
grid=defaultdict(list)
for k,(lat,lon,c) in geo.items(): grid[(round(lat),round(lon))].append(k)
def near_listings(lat,lon,r):
    out=[]
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            for k in grid[(round(lat)+dx,round(lon)+dy)]:
                if km(lat,lon,geo[k][0],geo[k][1])<=r: out.append(k)
    return out
def word_in(sn, title): return re.search(r'\b'+re.escape(sn)+r'\b', asc(title)) is not None
FY=json.load(open(R+'data/founding-years.json'))['centers']
flags=[]
for k,e in FY.items():
    y=e.get('year')
    if not y or k not in geo: continue
    lat,lon,c=geo[k]
    own=surnames(c)
    hits=[]
    for s in cou:
        if s['year']>y-2: continue
        if km(lat,lon,s['lat'],s['lon'])>D_NEAR: continue
        if any(word_in(sn,s['title']) for sn in own): continue          # same family: the Dec 7 check
        around=near_listings(s['lat'],s['lon'],15)
        if any(word_in(sn,s['title']) for k2 in around for sn in surnames(geo[k2][2])): continue  # runs something nearby now
        hits.append(s)
    if hits:
        flags.append(dict(id=k, name=e.get('name'), city=e.get('city'), shetach=e.get('shetach'), year=y, conf=e['confidence'],
                          staff=sorted(own), n_near=len(near_listings(lat,lon,D_NEAR)),
                          earlier=sorted([(h['year'],h['title'],round(km(lat,lon,h['lat'],h['lon']),1)) for h in hits])))
json.dump(flags, open(f'/tmp/claude-0/-home-user-shetachim/8b929c7b-b716-5996-b14d-06dc4cddbb01/scratchpad/prev/flags_{D_NEAR}.json','w'), ensure_ascii=False, indent=1)
print('couples',len(cou),'flags',len(flags))
print(Counter(f['conf'] for f in flags))
print(Counter(min(f['n_near'],5) for f in flags))
