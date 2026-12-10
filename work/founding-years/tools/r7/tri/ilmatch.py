import json, math, re, sys, unicodedata
R='/home/user/shluchim/'; S='/tmp/claude-0/s/934799549803/scratchpad/'
recs=json.load(open(S+'r7tri/recs.json'))
recs=[r for r in recs if r['cat'] in ('Chabad Center','Shliach / Emissary')]
fy=json.load(open(R+'data/founding-years.json'))['centers']
pos={}; info={}
for f in json.load(open(R+'web/data/centers.geojson'))['features']:
    lon,lat=f['geometry']['coordinates'][:2]
    for c in f['properties'].get('centers') or []:
        pos[str(c['id'])]=(lat,lon); info[str(c['id'])]=c
asc=lambda s: unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
stop=set(('chabad jabad habad the jewish center centre house lubavitch and for rabbi of at in on inc community synagogue shul congregation new beit bait beis bet beth bais kneset hakneset knesset merkaz kollel colel '
 'israel city haifa jerusalem tel aviv neve kiryat kiriat ramat givat shchunat schunat shikun ruchani lyahadut yahadus youth young school gan yeshiva yeshivat talmud torah mikvah mikveh activities hamerkazi beit ohel').split())
words=lambda s: set(w for w in re.findall(r'[a-z]{4,}',asc(s)) if w not in stop)
def dist(a,b):
    la1,lo1=map(math.radians,a); la2,lo2=map(math.radians,b)
    return 6371*2*math.asin(math.sqrt(math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))
ids=[l.split('|')[1].strip() for l in open(S+'undated-all.txt') if l.startswith('IL')]
n=0
for i in ids:
    e=fy.get(i)
    if not e or e.get('year') is not None: continue
    c=info.get(i,{}); p=pos.get(i)
    if not p: continue
    sur={asc(x.get('lastName')) for x in c.get('personnel',[]) if x.get('lastName')}
    fn={(asc(x.get('firstName')).split()[0] if x.get('firstName') else '',asc(x.get('lastName'))) for x in c.get('personnel',[])}
    w=words(e['name'])
    hits=[]
    for r in recs:
        d=dist(p,(r['lat'],r['lon']))
        if d>20: continue
        t=asc(r['title'])
        if r['cat'].startswith('Shliach'):
            parts=re.split(r'\s*&\s*',r['title']); last=asc(parts[-1]).split()[-1] if parts else ''
            if last in sur:
                first=asc(parts[0]).split()[0] if parts[0] else ''
                hits.append((d,r,'couple'+('*' if (first,last) in fn else '')))
        else:
            if w and len(w & words(r['title']))>=1 and d<8:
                hits.append((d,r,'name:'+','.join(sorted(w & words(r['title'])))))
    if hits:
        n+=1
        ppl=', '.join(f"{x.get('firstName')} {x.get('lastName')}" for x in c.get('personnel',[]))
        print(f"\n## {i} | {e['name']} | {c.get('nativeName','')} | {e.get('city')} | {e.get('confidence')} {e.get('listed') or ''} | {c.get('type','')} | {ppl}")
        for d,r,k in sorted(hits,key=lambda x:x[0])[:6]:
            print(f"   {d:5.2f}km {r['year']} {k} :: {r['title']}")
print('\n',n,'with hits')
