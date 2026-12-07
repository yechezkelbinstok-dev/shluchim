# Dec 7: therebbesimpact.com years where an earlier couple of the director's surname is in its records nearby (the
# successor pattern: the year may be when the present couple came, not the start) go from 'medium' to 'low'
import json, re, math, unicodedata
from collections import Counter
R='/home/user/shetachim/'; C=R+'.cache/therebbesimpact'; D='/tmp/claude-0/s/938014850218/scratchpad/tri/'
def inner(n):
    o=json.load(open(f'{C}/resp-{n}.txt')); s=o['p']['v'][0]['p']['v'][0]['s']
    try: return json.loads(s)
    except Exception: return json.loads(json.loads('"'+s+'"'))
o=json.load(open(f'{C}/resp-1.txt')); catname={x['p']['v'][0]['s']:x['p']['v'][1]['s'] for x in o['p']['v'][0]['a']}
d2=inner(2); d3=inner(3); cats=[catname.get(c,'?') for c in d2['categories']]
shl=[dict(lat=d2['plat'][p], lon=d2['plng'][p], year=d2['ryear'][i], title=d3['titles'][d3['rtitle'][i]]) for i,p in enumerate(d2['rplace']) if d2['rcat'][i]>=0 and cats[d2['rcat'][i]]=='Shliach / Emissary']
asc=lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii','ignore').decode().lower()
geo={}
for f in json.load(open(R+'web/data/centers.geojson'))['features']:
    lon,lat=f['geometry']['coordinates'][:2]
    for c in f['properties']['centers']: geo[str(c['id'])]=(lat,lon,c)
def earlier_family(k, y):
    lat,lon,c=geo[k]; best=None
    for x in c.get('personnel') or []:
        if not x.get('lastName'): continue
        for s in shl:
            if s['year']<=y-2 and math.hypot((lat-s['lat'])*111,(lon-s['lon'])*111*math.cos(math.radians(lat)))<15 and re.search(r'\b'+re.escape(asc(x['lastName']))+r'\b', asc(s['title'])):
                if not best or s['year']<best['year']: best=s
    return best
P=R+'data/founding-years.json'; data=json.load(open(P,encoding='utf-8'))
n=Counter()
for k,e in data['centers'].items():
    if e.get('how')!='list' or e.get('source')!='https://therebbesimpact.com/' or e.get('confidence')!='medium' or k not in geo: continue
    fam=earlier_family(k, e['year'])
    if not fam: continue
    e['confidence']='low'
    e['note']=(e.get('note') or '')+(f" LOW (Dec 7): its records also have an earlier couple of the same surname there, "
              f"'{fam['title']}' ({fam['year']}): this site's years are often when the present couple came rather than the start "
              f"(checked on 934 centers with a sourced year: off by two years or more 9% where the founders still run it, 33% "
              f"where a successor does), so this year may be the present couple's.")
    n['US/CA' if geo[k][2] and k in data['centers'] and (data['centers'][k].get('shetach') or '') and json.dumps(e).find('"city"')>=0 and False else 'all']+=1
open(P,'w',encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False)+'\n')
print(n)
