import json, math, re, sys, unicodedata
R='/home/user/shluchim/'; C='/tmp/claude-0/s/934799549803/scratchpad/tri'; S='/tmp/claude-0/s/934799549803/scratchpad/'
def inner(n):
    o=json.load(open(f'{C}/resp-{n}.txt')); s=o['p']['v'][0]['p']['v'][0]['s']
    try: return json.loads(s)
    except Exception: return json.loads(json.loads('"'+s+'"'))
o=json.load(open(f'{C}/resp-1.txt')); catname={x['p']['v'][0]['s']:x['p']['v'][1]['s'] for x in o['p']['v'][0]['a']}
d2,d3=inner(2),inner(3); cats=[catname.get(c,'?') for c in d2['categories']]
recs=[]
for i,p in enumerate(d2['rplace']):
    if d2['rcat'][i]<0: continue
    cat=cats[d2['rcat'][i]]
    if not d2['ryear'][i] or cat not in ('Chabad Center','Shliach / Emissary'): continue
    h=d3['ids'][i]; uid=f'{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}'
    recs.append(dict(id=uid,lat=d2['plat'][p],lon=d2['plng'][p],year=d2['ryear'][i],cat=cat,title=d3['titles'][d3['rtitle'][i]]))
json.dump(recs,open(S+'r7tri/recs.json','w'),ensure_ascii=False)
fy=json.load(open(R+'data/founding-years.json'))['centers']
pos={}; info={}
for f in json.load(open(R+'web/data/centers.geojson'))['features']:
    lon,lat=f['geometry']['coordinates'][:2]
    for c in f['properties'].get('centers') or []:
        pos[str(c['id'])]=(lat,lon); info[str(c['id'])]=c
ids=[]
for fn in ('undated-all.txt','row58.txt'):
    for l in open(S+fn):
        parts=[x.strip() for x in l.split('|')]
        if len(parts)<4: continue
        i=parts[1] if fn=='undated-all.txt' else parts[0]
        if i in fy and fy[i].get('year') is None: ids.append((parts[0] if fn=='undated-all.txt' else 'W',i))
def dist(a,b):
    la1,lo1=map(math.radians,a); la2,lo2=map(math.radians,b)
    return 6371*2*math.asin(math.sqrt(math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))
print(len(ids),'undated;', len(recs),'records', {c for c in cats})
want=set(sys.argv[1].split(',')) if len(sys.argv)>1 else None
for reg,i in ids:
    if want and reg not in want: continue
    e=fy[i]; p=pos.get(i); c=info.get(i,{})
    ppl=', '.join(f"{x.get('firstName')} {x.get('lastName')}" for x in c.get('personnel',[]))
    print(f"\n## {reg} {i} | {e['name']} | {c.get('nativeName','')} | {e.get('city')} | {e.get('confidence')} {e.get('listed') or ''} | {c.get('type','')} | {ppl}")
    if not p: print('   (no position)'); continue
    near=sorted(((dist(p,(r['lat'],r['lon'])),r) for r in recs),key=lambda x:x[0])
    for d,r in near[:8]:
        if d>4: break
        print(f"   {d:5.2f}km {r['year']} [{r['cat'][:6]}] {r['title']}")
