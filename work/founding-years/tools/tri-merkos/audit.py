# Audit: therebbesimpact.com 'Chabad Center' years vs our sourced years (not from TRI), by exact-name match
import json, math, re, unicodedata, bisect
from collections import Counter, defaultdict
R='/home/user/shetachim/'; C=R+'.cache/therebbesimpact'; D='/tmp/claude-0/s/938014850218/scratchpad/tri/'
def inner(n):
    o=json.load(open(f'{C}/resp-{n}.txt')); s=o['p']['v'][0]['p']['v'][0]['s']
    try: return json.loads(s)
    except Exception: return json.loads(json.loads('"'+s+'"'))
o=json.load(open(f'{C}/resp-1.txt')); catname={x['p']['v'][0]['s']:x['p']['v'][1]['s'] for x in o['p']['v'][0]['a']}
d2=inner(2); d3=inner(3); cats=[catname.get(c,'?') for c in d2['categories']]
recs=[]; shl=[]
for i,p in enumerate(d2['rplace']):
    if d2['rcat'][i]<0: continue
    cat=cats[d2['rcat'][i]]; r=dict(lat=d2['plat'][p], lon=d2['plng'][p], year=d2['ryear'][i], title=d3['titles'][d3['rtitle'][i]])
    if cat=='Chabad Center': recs.append(r)
    elif cat=='Shliach / Emissary': shl.append(r)
asc=lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii','ignore').decode().lower()
stop=set(('chabad jabad habad the jewish judaica center centre centro house lubavitch lubavitz and for rabbi of at in on a an '
          'inc community synagogue shul congregation new beit bait beis bet beth bais casa maison del de la le les des du el '
          'los las di und der das').split())
words=lambda s: set(w for w in re.findall(r'[a-z]{3,}', asc(s)) if w not in stop)
pts=json.load(open(D+'idyear.json')); ids=[p[0] for p in pts]; ys=[p[1] for p in pts]
def listed(k):
    if not k.isdigit(): return None
    k=int(k); i=bisect.bisect_left(ids,k)
    if i==0: return ys[0]
    if i>=len(ids): return ys[-1]
    a,b=pts[i-1],pts[i]; return a[1]+(b[1]-a[1])*(k-a[0])/max(1,b[0]-a[0])
fy=json.load(open(R+'data/founding-years.json'))['centers']
rows=[]
for f in json.load(open(R+'web/data/centers.geojson'))['features']:
    p=f['properties']; lon,lat=f['geometry']['coordinates'][:2]
    for c in p.get('centers') or []:
        k=str(c['id']); e=fy.get(k)
        if not e or not e.get('year') or e.get('how')=='list' or e.get('confidence') not in ('high','medium'): continue
        w=words(c.get('name'))
        if not w: continue
        m=[r for r in recs if words(r['title'])==w and math.hypot((lat-r['lat'])*111,(lon-r['lon'])*111*math.cos(math.radians(lat)))<12]
        if len({r['year'] for r in m})!=1: continue
        dirs=[x for x in (c.get('personnel') or []) if x.get('lastName') and (x.get('isDirector') or x.get('title')=='Rabbi')]
        # the current director couple's own shliach records nearby
        sy=sorted({s['year'] for s in shl for x in dirs if math.hypot((lat-s['lat'])*111,(lon-s['lon'])*111*math.cos(math.radians(lat)))<15
                   and re.search(r'\b'+re.escape(asc(x['lastName']))+r'\b', asc(s['title'])) and asc(s['title']).startswith(asc(x.get('firstName') or '?').split()[0])})
        rows.append(dict(k=k, name=c.get('name'), country=p['country'], ours=e['year'], conf=e['confidence'], how=e['how'],
                         tri=m[0]['year'], title=m[0]['title'], listed=listed(k), dir_years=sy,
                         dirs=[f"{x.get('firstName')} {x.get('lastName')}" for x in dirs][:2], note=(e.get('note') or '')[:300]))
json.dump(rows, open(D+'audit.json','w'), indent=0, ensure_ascii=False)
print(len(rows), 'listings with our own sourced year and one exact-name TRI center record')
print(Counter(r['country'] for r in rows).most_common(6))
def cls(r):
    d=r['tri']-r['ours']
    return 'same' if d==0 else '±1' if abs(d)==1 else 'TRI later 2-5' if 2<=d<=5 else 'TRI later 6+' if d>5 else 'TRI earlier 2-5' if -5<=d<=-2 else 'TRI earlier 6+'
c=Counter(cls(r) for r in rows); print(c)
print('by our confidence', Counter((r['conf'],cls(r)) for r in rows))
