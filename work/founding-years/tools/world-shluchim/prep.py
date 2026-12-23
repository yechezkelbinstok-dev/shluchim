# records (The Rebbe's Impact bulk arrays) and the weakly dated listings outside Eretz Yisroel
import json, sys, collections, re
C=sys.argv[1]+'/cache'; D=sys.argv[1]; R='.'
def inner(n):
    o=json.load(open(f'{C}/resp-{n}.txt')); s=o['p']['v'][0]['p']['v'][0]['s']
    try: return json.loads(s)
    except Exception: return json.loads(json.loads('"'+s+'"'))
o=json.load(open(f'{C}/resp-1.txt')); catname={x['p']['v'][0]['s']:x['p']['v'][1]['s'] for x in o['p']['v'][0]['a']}
A=inner(2); B=inner(3); cats=[catname.get(c,'?') for c in A['categories']]
st=A['strings']; S_=lambda i: st[i] if i is not None and i>=0 else None
recs=[]
for k,p in enumerate(A['rplace']):
    if A['rcat'][k]<0: continue
    cat=cats[A['rcat'][k]]
    if cat not in ('Chabad Center','Shliach / Emissary'): continue
    recs.append(dict(id=B['ids'][k], title=B['titles'][B['rtitle'][k]], cat='center' if cat=='Chabad Center' else 'couple', year=A['ryear'][k],
                     loc=S_(A['ploc'][p]), city=S_(A['pcity'][p]), country=S_(A['pcountry'][p]), lat=A['plat'][p], lon=A['plng'][p]))
json.dump(recs,open(D+'/recs.json','w'),ensure_ascii=False)
print(len(recs),collections.Counter(r['cat'] for r in recs), collections.Counter(r['country'] for r in recs).most_common(12))
fy=json.load(open(R+'/data/founding-years.json'))['centers']
def weak(e):
    if not e: return 'none'
    c=e.get('confidence')
    if not e.get('year') or c in ('by2004','batch','open','range'): return c or 'none'
    if c=='fallback': return 'fallback'
    if c=='low' and e.get('how') in ('directory','listing'): return 'low-listing'
    return None
und=[]
for f in json.load(open(R+'/web/data/centers.geojson'))['features']:
    p=f['properties']
    if p['country']=='ISR': continue
    lon,lat=f['geometry']['coordinates'][:2]
    for c in p.get('centers') or []:
        k=str(c['id']); e=fy.get(k); w=weak(e)
        if not w: continue
        und.append(dict(id=k, name=c.get('name'), native=c.get('nativeName'), city=c.get('city'), country=p['country'], shetach=(e or {}).get('shetach') or p.get('region'),
                        type=c.get('type'), conf=w, year=(e or {}).get('year'), listed=(e or {}).get('listed'), by=(e or {}).get('by'), after=(e or {}).get('after'),
                        people=[(x.get('firstName'),x.get('lastName'),x.get('position'),bool(x.get('isDirector')),x.get('title')) for x in c.get('personnel') or []],
                        pos=(lat,lon)))
json.dump(und,open(D+'/und.json','w'),ensure_ascii=False)
print(len(und),'weak listings outside Israel',collections.Counter(u['conf'] for u in und))
print('no entry at all, sample:',[ (u['id'],u['name'],u['country']) for u in und if u['conf']=='none'][:8])
