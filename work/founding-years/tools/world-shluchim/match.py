# candidates for each weak listing outside Eretz Yisroel: python3 -I match.py
import json, math, re, sys, unicodedata, collections
D=sys.argv[1]; R='.'
recs=json.load(open(D+'/recs.json')); und=[u for u in json.load(open(D+'/und.json')) if u['conf']!='none']
fy=json.load(open(R+'/data/founding-years.json'))['centers']
asc=lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii','ignore').decode().lower()
def skel(s):
    s=re.sub(r'[^a-z]','',asc(s))
    for a,b in (('sch','s'),('tz','z'),('ts','z'),('ch','h'),('kh','h'),('ck','k'),('sh','s'),('w','v'),('ph','f'),('c','k'),('q','k'),('j','y'),('x','ks')): s=s.replace(a,b)
    s=re.sub(r'[aeiouy]','',s); return re.sub(r'(.)\1+',r'\1',s)
NICK={'mendy':'menachem','mendel':'menachem','yossi':'yosef','yosi':'yosef','joseph':'yosef','yossy':'yosef','shmuly':'shmuel','shmulik':'shmuel','sholom':'shalom','sholem':'shalom','berel':'dov','dovid':'david','dovi':'david','levi':'levi','moishe':'moshe','moshy':'moshe','motti':'mordechai','moti':'mordechai','mordy':'mordechai','zalman':'shneur','zalmy':'shneur','shneor':'shneur','schneur':'shneur','nechemia':'nechemya','eli':'eliyahu','elie':'eliyahu','avi':'avraham','avremi':'avraham','avrohom':'avraham','abraham':'avraham','chaim':'chaim','yehuda':'yehuda','leib':'yehuda','yitzchok':'yitzchak','itchy':'yitzchak','isaac':'yitzchak','yisroel':'yisrael','israel':'yisrael','srulik':'yisrael','mushky':'chaya','mushka':'chaya','chani':'chana','chanie':'chana','chanah':'chana','rivky':'rivka','rivkah':'rivka','rebecca':'rivka','sara':'sarah','sorah':'sarah','devorah':'devora','dvora':'devora','leah':'lea','raizy':'raizel','shaina':'sheina','sheina':'sheina','esti':'esther','estie':'esther','nechama':'nechama','dini':'dina','fraidy':'freida','miriam':'miriam','shterna':'sterna','sterny':'sterna','bassie':'basya','batsheva':'basya','golda':'golda','zeldy':'zelda','hindy':'hinda','brochi':'bracha','brocha':'bracha','chavi':'chava','chaya':'chaya'}
fnk=lambda s: skel(NICK.get(asc((s or '').split()[0]) if (s or '').split() else '', (s or '').split()[0] if (s or '').split() else ''))
def dist(a,b):
    la1,lo1=map(math.radians,a); la2,lo2=map(math.radians,b)
    return 6371*2*math.asin(math.sqrt(math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))
def ppl(t):  # 'Yosef S. & Sterna Ginsburg' -> his first, her first, surname
    parts=re.split(r'\s*&\s*',t); w=parts[-1].split(); last=w[-1] if w else ''
    return (parts[0].split()[0] if parts[0].split() else ''), (w[0] if len(parts)>1 and len(w)>1 else ''), last
stop=set(('chabad jabad habad the jewish judaica center centre centro house lubavitch lubavitz and for rabbi of at in on a an inc community '
          'synagogue shul congregation new beit bait beis bet beth bais casa maison del de la le les des du el los las di und der das centre '
          'communaute communautaire association loubavitch beth habad jeunesse sur saint sainte sous rue avenue place centre gan israel camp'.split()))
def words(s):
    s=re.sub(r'(\d+)\s*(?:e|eme|er|th|st|nd|rd|e\b)\b',r'\1',asc(s))
    return set(w for w in re.findall(r'[a-z]{3,}|\d+', s) if w not in stop)
G=json.load(open(R+'/web/data/centers.geojson'))
allc=[]  # every listing on the map, to see what else a couple leads
for f in G['features']:
    lon,lat=f['geometry']['coordinates'][:2]
    for c in f['properties'].get('centers') or []:
        e=fy.get(str(c['id'])) or {}
        allc.append(dict(id=str(c['id']), name=c.get('name'), city=c.get('city'), pos=(lat,lon), year=e.get('year'), conf=e.get('confidence'), how=e.get('how'),
                         note=e.get('note') or '', people=[(x.get('firstName'),x.get('lastName')) for x in c.get('personnel') or []]))
def leads(fn,ln):
    return [a for a in allc if any(skel(y)==skel(ln) and fnk(x)==fnk(fn) for x,y in a['people'] if x and y)]
SAMEPLACE=lambda a,b: a and b and (skel(a)==skel(b) or skel(a) in skel(b) or skel(b) in skel(a)) and min(len(skel(a)),len(skel(b)))>=3
out=[]
for u in und:
    pos=tuple(u['pos']); w=words(u['name'])
    near=[(r,dist(pos,(r['lat'],r['lon']))) for r in recs if abs(r['lat']-pos[0])<1 and abs(r['lon']-pos[1])<1.5]
    cen=[]
    for r,km in near:
        if r['cat']!='center' or km>15: continue
        rw=words(r['title']); sh=w&rw
        cityw=words(u['city'] or '')
        if sh and sh<=cityw and not (u['city'] and len([a for a in allc if a['city']==u['city']])<=3): sh=set()
        town=SAMEPLACE(r['city'] or r['loc'],u['city'])
        if sh or (town and km<8): cen.append(dict(rid=r['id'],title=r['title'],year=r['year'],km=round(km,1),shared=sorted(sh),town=town,loc=r['loc']))
    dirs=[x for x in u['people'] if x[3]] or [x for x in u['people'] if (x[4] or '').startswith('Rabbi')][:2] or u['people'][:1]
    cpl=[]
    for fn,ln,pos_,isd,tit in dirs:
        if not fn or not ln: continue
        for r,km in near:
            if r['cat']!='couple': continue
            h,wf,l=ppl(r['title'])
            if skel(l)!=skel(ln) or fnk(fn) not in (fnk(h),fnk(wf)): continue
            if km>60 and not SAMEPLACE(r['city'] or r['loc'],u['city']): continue
            oth=[a for a in leads(h if fnk(h)==fnk(fn) else fn, ln) if a['id']!=u['id']]
            cpl.append(dict(rid=r['id'],title=r['title'],year=r['year'],km=round(km,1),loc=r['loc'],town=SAMEPLACE(r['city'] or r['loc'],u['city']),who=f'{fn} {ln}',
                            other=[(a['id'],a['name'],a['city'],a['year'],a['conf'],a['how'],r['title'] in a['note'],round(dist(pos,a['pos']),1)) for a in oth]))
    town_listings=sum(1 for a in allc if a['city']==u['city'] and dist(pos,a['pos'])<15)
    town_centers=[r for r,km in near if r['cat']=='center' and km<10 and SAMEPLACE(r['city'] or r['loc'],u['city'])]
    if cen or cpl: out.append(dict(u, cen=cen, cpl=cpl, town_listings=town_listings, town_centers=len(town_centers)))
json.dump(out,open(D+'/cands.json','w'),ensure_ascii=False,indent=0)
print(len(und),'targets;',len(out),'with a candidate record;',sum(1 for o in out if o['cpl']),'with a couple record;',sum(1 for o in out if o['cen']),'with a center record')
