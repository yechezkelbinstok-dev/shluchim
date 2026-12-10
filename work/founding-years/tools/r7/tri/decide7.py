# Same rules as tools/tri-merkos/decide.py, applied to the Round 7 undated houses
import json, math, re, sys, unicodedata
from collections import Counter
R='/home/user/shluchim/'; S='/tmp/claude-0/s/934799549803/scratchpad/'
recs=[r for r in json.load(open(S+'r7tri/recs.json')) if r['cat'] in ('Chabad Center','Shliach / Emissary')]
fy=json.load(open(R+'data/founding-years.json'))['centers']
asc=lambda s: unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
stop=set(('chabad jabad habad the jewish judaica center centre centro house lubavitch lubavitz and for rabbi of at in on a an '
 'inc community synagogue shul congregation new beit bait beis bet beth bais casa maison del de la le les des du el '
 'los las di und der das').split())
words=lambda s: set(w for w in re.findall(r'[a-z]{3,}',asc(s)) if w not in stop)
TYPE=set('shul synagogue congregation cong beit bais beth mikvah mikveh camp school academy preschool yeshiva yeshivas mesivta kollel kolel colel teen cteen friendship student campus israeli russian'.split())
tw=lambda s: set(re.findall(r'[a-z]{3,}',asc(s)))&TYPE
pos={}; info={}; geo_dirs=Counter()
for f in json.load(open(R+'web/data/centers.geojson'))['features']:
    lon,lat=f['geometry']['coordinates'][:2]
    for c in f['properties'].get('centers') or []:
        pos[str(c['id'])]=(lat,lon); info[str(c['id'])]=c
        if c.get('mushroom') or c.get('formerly'): continue
        for x in c.get('personnel') or []:
            if x.get('lastName') and (x.get('isDirector') or x.get('title')=='Rabbi'):
                geo_dirs[(x.get('firstName') or '').lower(),x['lastName'].lower()]+=1
def dist(a,b):
    la1,lo1=map(math.radians,a); la2,lo2=map(math.radians,b)
    return 6371*2*math.asin(math.sqrt(math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))
ids=[]
for fn in ('undated-all.txt','row58.txt'):
    for l in open(S+fn):
        p=[x.strip() for x in l.split('|')]
        if len(p)<4: continue
        i=p[1] if fn=='undated-all.txt' else p[0]
        if i in fy and fy[i].get('year') is None: ids.append(i)
out={}; why=Counter()
for i in ids:
    e=fy[i]; c=info.get(i,{}); p=pos.get(i)
    if not p: why['nopos']+=1; continue
    conf=e.get('confidence'); lim=None; lo=None
    if conf=='by2004': lim=2004
    elif e.get('listed'): lim=int(e['listed'][:4])
    if conf=='range':
        lim=int(str(e['by'])[:4]) if e.get('by') else None; lo=int(str(e['after'])[:4]) if e.get('after') else None
    near=[(dist(p,(r['lat'],r['lon'])),r) for r in recs]; near=[(d,r) for d,r in near if d<25]
    w=words(e['name']); pick=None; k=''
    cs=[(d,r) for d,r in near if r['cat']=='Chabad Center' and w and words(r['title'])==w and (len(w)>=2 or d<3) and tw(r['title'])==tw(e['name'])]
    ys=sorted({r['year'] for d,r in cs})
    if len(ys)==1: pick=cs[0]; k='center'
    elif ys: k='center years disagree '+str(ys)
    if not pick and not k:
        dirs=[(x.get('firstName'),x.get('lastName')) for x in c.get('personnel',[]) if x.get('lastName') and (x.get('isDirector') or x.get('title')=='Rabbi')]
        sh=[]
        for d,r in near:
            if r['cat']!='Shliach / Emissary' or d>20: continue
            t=asc(r['title'])
            for fn,ln in dirs:
                if fn and ln and re.search(r'\b'+re.escape(asc(ln))+r'\b',t) and t.startswith(asc(fn).split()[0]) and geo_dirs[(fn.lower(),ln.lower())]==1:
                    sh.append((d,r))
        ys=sorted({r['year'] for d,r in sh})
        if len(ys)==1: pick=sh[0]; k='shliach'
        elif ys: k='couple years disagree '+str(ys)
    if not pick: why[(k or 'no match').split(' ')[0]]+=1; continue
    d,r=pick; y=r['year']
    if y==2026: why['2026']+=1; continue
    if lim and y>lim: why['after listing']+=1; print('  after:',i,e['name'],y,lim); continue
    if lo and y<lo: why['before range']+=1; continue
    if k=='shliach' and lim and lim>=2005 and conf!='by2004' and y<lim-5: why['long before']+=1; print('  longbefore:',i,e['name'],y,lim); continue
    out[i]=dict(year=y,kind=k,title=r['title'],rid=r['id'],km=round(d,2),name=e['name'],city=e.get('city'),conf=conf,lim=lim)
print(why); print(len(out),'use')
for i,v in out.items(): print(i,'|',v['name'],'|',v['city'],'|',v['conf'],v['lim'],'->',v['year'],v['kind'],'::',v['title'],v['km'])
json.dump(out,open(S+'r7tri/use.json','w'),ensure_ascii=False,indent=0)
