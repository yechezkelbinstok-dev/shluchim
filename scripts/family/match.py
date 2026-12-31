import json,re,collections,sys,math
S=__import__('os').environ.get('FAM','/home/user/shluchim/work/family')+'/'; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from names import *
W='/home/user/shluchim/'
H=json.load(open(W+'web/data/he.json')); HF,HL,HC,HA=H['first'],H['last'],H['cities'],H['areas']
G=json.load(open(W+'web/data/centers.geojson'))['features']
O=json.load(open(S+'graph.json'))
from functools import lru_cache
@lru_cache(None)
def pl(s): 
    s=cl(s).translate(FIN); s=re.sub('יי+','י',s); s=re.sub('וו+','ו',s); return re.sub(r'\s+',' ',s)
FEMT=re.compile(r'^(Mrs|Ms|Miss|Rebbetzin)')
# --- the map's people: a name's listings joined as the site joins them
L=[]
for f in G:
    lon,lat=f['geometry']['coordinates']
    for c in f['properties']['centers']:
        here=[]
        for p in c.get('personnel') or []:
            k=f"{(p.get('firstName') or '').strip()} {(p.get('lastName') or '').strip()}".strip()
            l={'p':p,'c':c,'k':k,'fem':bool(FEMT.match((p.get('title') or '').strip()) or p.get('husband')),'lon':lon,'lat':lat,'reg':f['properties'].get('region'),'cty':f['properties'].get('country'),'sp':None}
            here.append(l); L.append(l)
        for l in here:
            if l['p'].get('husband'):
                h=next((x for x in here if not x['fem'] and x['k']==l['p']['husband']),None)
                if h: l['sp']=h; h['sp']=h['sp'] or l
def km(a,b):
    r=math.pi/180; x=math.sin((b['lat']-a['lat'])*r/2)**2+math.cos(a['lat']*r)*math.cos(b['lat']*r)*math.sin((b['lon']-a['lon'])*r/2)**2; return 12742*math.asin(min(1,math.sqrt(x)))
def ht(fn): return toks(' '.join(HF.get(w,'') for w in (fn or '').replace('.','').split()))
bk=collections.defaultdict(list)
for l in L: bk[(l['k'],l['fem'])].append(l)
T=re.compile(r'^((rabbi|reb|rav|harav|dr|mr|r)\.?\s+)+',re.I)
MP=[]
def nees(l):
    p=l['p'] if l['fem'] else l['sp']['p']; return p.get('neeHe') or HL.get(p.get('nee') or '') or p.get('nee')
def fa(l): return T.sub('',(l['p'].get('father') or '')).lower()
for (k,fem),ls in bk.items():
    up=list(range(len(ls)))
    def top(i):
        while up[i]!=i: i=up[i]
        return i
    for i in range(len(ls)):
        for j in range(i+1,len(ls)):
            a,b=ls[i],ls[j]
            if a['c']['id']==b['c']['id']: ok=True
            elif fa(a) and fa(b): ok=fa(a)==fa(b) and not (a['p'].get('parentsAt') and b['p'].get('parentsAt') and a['p']['parentsAt']!=b['p']['parentsAt'] and a['sp'] and b['sp'] and not compat(ht(a['sp']['p']['firstName']),ht(b['sp']['p']['firstName'])))
            elif a['sp'] and b['sp'] and nees(a) and nees(b) and not (skel(nees(a))&skel(nees(b))): ok=False
            elif a['sp'] and b['sp']: ok=compat(ht(a['sp']['p']['firstName']),ht(b['sp']['p']['firstName']))
            else: ok=km(a,b)<=60
            if ok: up[top(j)]=top(i)
    for r in {top(i) for i in range(len(ls))}: MP.append({'k':k,'fem':fem,'ls':[ls[i] for i in range(len(ls)) if top(i)==r]})
for i,m in enumerate(MP):
    for l in m['ls']: l['m']=i
frq=collections.Counter(x for m in MP for t in ht(m['ls'][0]['p'].get('firstName')) for x in t)
# --- the graph's people, by last name
def split(n):
    n=cl(n); w=n.split()
    if len(w)<2: return n,''
    if len(w)>=3 and w[-2] in('שם','בן','אבו','בר','די','דה','משי','הלוי','הכהן'): return ' '.join(w[:-2]),' '.join(w[-2:]).replace('הלוי ','').replace('הכהן ','')
    return ' '.join(w[:-1]),w[-1]
import difflib
from functools import lru_cache
@lru_cache(None)
def surok(a,b):
    if cl(b) in SPEL.get(cl(a),()): return True
    a,b=pl(a).replace(' ',''),pl(b).replace(' ',''); return difflib.SequenceMatcher(None,a,b).ratio()>=.6
uf=list(range(len(O)))
def tp(i):
    while uf[i]!=i: uf[i]=uf[uf[i]]; i=uf[i]
    return i
def nm(i): return O[tp(i)].get('he','')
def above(i,j):
    # is j a forefather of i?
    seen=set(); q=[tp(i)]
    while q and len(seen)<60:
        x=q.pop()
        for k in('pf','pm'):
            if O[x].get(k) is not None:
                y=tp(O[x][k])
                if y==tp(j): return True
                if y not in seen: seen.add(y); q.append(y)
    return False
def clash(i,j,deep=True):
    a,b=O[tp(i)],O[tp(j)]
    if a is b: return False
    if above(i,j) or above(j,i): return True
    if a.get('art') and b.get('art'): return True
    if bool(a.get('f'))!=bool(b.get('f')): return True
    if a.get('fn') and b.get('fn') and not any(compat(x,y) for x in a['fn'] for y in b['fn']): return True
    for k in('b','d'):
        if a.get(k) and b.get(k) and abs(a[k]-b[k])>1: return True
    if deep:
        for k in('pf','pm'):
            if a.get(k) is not None and b.get(k) is not None and nm(a[k]) and nm(b[k]) and clash(a[k],b[k],False): return True
            if a.get(k) is not None and b.get(k) is not None and nm(a[k]) and nm(b[k]) and not a.get('f') and not surok(split(nm(a[k]))[1],split(nm(b[k]))[1]): return True
        wa=[O[tp(x)] for x in a['sp']]; wb=[O[tp(x)] for x in b['sp']]
        for x in wa:
            for y in wb:
                if x is y: continue
                if x.get('fn') and y.get('fn') and not any(compat(p,q) for p in x['fn'] for q in y['fn']): return True
                if x.get('pf') is not None and y.get('pf') is not None and nm(x['pf']) and nm(y['pf']) and (clash(x['pf'],y['pf'],False) or not surok(split(nm(x['pf']))[1],split(nm(y['pf']))[1])): return True
    return False
joined=[0]
def join(i,j):
    i,j=tp(i),tp(j)
    if i==j: return i
    a,b=O[i],O[j]
    if a.get('art') and b.get('art'): return None
    if b.get('art') or (not a.get('art') and len(b.get('he',''))>len(a.get('he',''))): i,j,a,b=j,i,b,a
    uf[j]=i; joined[0]+=1
    for k in('desc','src','alt','fn','wife','fw'): 
        if b.get(k): a[k]=list(a.get(k,[]))+[x for x in b[k] if x not in a.get(k,[])]
    if b.get('he') and b['he']!=a.get('he'): a.setdefault('alt',[]).append(b['he'])
    a.pop('_d',None); a.pop('_p',None)
    for k in('pf','pm'):
        if b.get(k) is not None:
            if a.get(k) is None: a[k]=b[k]
            else: join(a[k],b[k])
    a['sp']=sorted({tp(x) for x in list(a['sp'])+list(b['sp'])})
    # (two of his wives' entries that are one woman)
    w=a['sp']
    for x in list(w):
        for y in list(w):
            if tp(x)<tp(y) and not clash(x,y,False): join(x,y)
    a['sp']=sorted({tp(x) for x in a['sp']})
    return i
inv=collections.defaultdict(list)
for i,o in enumerate(O): o['i']=i
def forms(o): return [n for n in {o.get('he','')}|set(o.get('alt',[])) if n]
for o in O:
    if o.get('f'):
        # a woman: by her husband's last name; her own words may hold it, or her father's
        fn=[];
        for n in forms(o):
            fn.append(toks(n)); 
            if len(cl(n).split())>1: fn.append(toks(split(n)[0]))
        o['fn']=[x for x in fn if x]; continue
    o['fn']=[]
    for n in forms(o):
        a,b=split(n)
        if not b: continue
        o['fn'].append(toks(a))
        for s in skel(b): inv[s].append(o)
BIG={'ברוקלין','ניו יורק','ירושלים','תל אביב','בני ברק','כפר חבד','קראון הייטס','לוד','צפת','קרית מלאכי'}
@lru_cache(None)
def prx(a): return re.compile(r'(?<![א-ת])[ובלמהש]{0,3}'+re.escape(a)+r'(?![א-ת])')
def descs(o):
    if '_d' not in o: o['_d']=[pl(x) for x in o.get('desc',[]) if x]
    return o['_d']
PLS={pl(v) for v in list(HC.values())+list(HA.values()) if len(v)>2}|{pl(x) for x in ('קראון הייטס','כפר חב"ד','לוד','צפת','ניו יורק','ארגנטינה','ברזיל','קנדה','צרפת','אנגליה','אוסטרליה','איטליה','דרום אפריקה','וירג\'יניה','קליפורניה','פלורידה')}
CXY=collections.defaultdict(list)
for l in L:
    v=pl(HC.get(l['c'].get('city') or '') or '')
    if len(v)>2 and not any(km({'lat':q[1],'lon':q[0]},l)<30 for q in CXY[v]): CXY[v].append((l['lon'],l['lat']))
for a,b in (('קראונ היטס','ברוקלינ'),('ניו יורק','ברוקלינ')):
    if pl(b) in CXY: CXY[pl(a)]=CXY[pl(b)]
def places(o):
    if '_p' not in o:
        out=set()
        for d in descs(o):
            w=re.sub(r"[^א-ת ]",' ',d).split()
            for i in range(len(w)):
                for n in(3,2,1):
                    x=' '.join(w[i:i+n])
                    if len(w[i:i+n])<n: continue
                    for y in(x,x[1:] if x[:1] in 'במלשהו' else ''):
                        if len(y)>2 and y in PLS: out.add(y)
        o['_p']=out
    return o['_p']
def score(m,o):
    """the man m of the map, the graph's o: how sure"""
    why=[]; sc=0
    if o.get('d') and o['d']<5750 and not any(l['p'].get('isDeceased') for l in m['ls']): return -9,['dead']
    if o.get('b') and o['b']<5675: return -9,['old']
    if o.get('d') and not any(l['p'].get('isDeceased') for l in m['ls']): sc-=3; why.append('dead since')
    mf=ht(m['ls'][0]['p'].get('firstName')); 
    if not any(compat(mf,f) for f in o['fn']): return -9,['name']
    if len(mf)>=2 and any(len(f)>=2 and all(any(x&y for y in f) for x in mf) for f in o['fn']): sc+=1; why.append('fullname')
    # his wife
    sps=[l['sp']['p'] for l in m['ls'] if l['sp']]; os=[O[tp(x)] for x in o['sp']]
    if sps:
        sf=ht(sps[0].get('firstName')); named=[x for x in os if x.get('fn')]
        for w in o.get('wife',[]): named.append({'fn':[toks(w),toks(split(w)[0])],'he':w})
        good=[x for x in named if any(compat(sf,f) for f in x['fn'])]
        if good:
            c=min((frq[y] for t in sf for y in t),default=999); r=5 if c<40 else 4 if c<160 else 3
            sc+=r; why.append('wife '+good[0].get('he',''))
        elif named and any(len(x['fn']) for x in named): sc-=5; why.append('otherwife '+named[0].get('he',''))
        nee=next((p.get('neeHe') or HL.get(p.get('nee') or '') for p in sps if p.get('nee')),None)
        if nee:
            fs=[O[tp(x['pf'])] for x in os if x.get('pf') is not None]
            fsn=[f for f in fs if split(f.get('he',''))[1]]
            if fsn:
                if any(skel(split(f['he'])[1])&skel(nee) for f in fsn): sc+=5; why.append('nee')
                else: sc-=3; why.append('othernee')
    # his place
    best=0
    for l in m['ls']:
        c=pl(HC.get(l['c'].get('city'),'')); 
        for d in descs(o):
            if len(c)>2 and c in d and prx(c).search(d):
                v=1 if c in BIG else 5; 
                if v>best: best=v; w='city '+c
            else:
                for a in {HA.get(l['reg'] or ''),HA.get(l['cty'] or '')}-{None}:
                    a=pl(a)
                    if l['cty'] not in('ISR',) and l['reg'] not in('US-NY',) and a in d and prx(a).search(d) and best<2.5: best=2.5; w='area '+a
    if best: sc+=best; why.append(w)
    # (the source has him somewhere else: his wife's first name alone won't do)
    elif 'nee' not in why and places(o):
        P_=places(o); mine={pl(v) for l in m['ls'] for v in (HA.get(l['reg'] or ''),HA.get(l['cty'] or ''))-{None} if 0} if 0 else {pl(v) for l in m['ls'] for v in {HA.get(l['reg'] or ''),HA.get(l['cty'] or '')}-{None}}
        if any(d<=70 for x in P_ if x in CXY for d in [min(km({'lat':q[1],'lon':q[0]},l) for q in CXY[x] for l in m['ls'])]): sc+=1.5; why.append('near')
        elif not P_&mine: sc-=2; why.append('elsewhere '+'/'.join(sorted(P_)[:3]))
    if any(re.search('שליח|משלוחי|שלוחי',d) for d in descs(o)): sc+=.5
    # his father, from the news posts
    fx=[l['p'] for l in m['ls'] if l['p'].get('fatherHe') and FSRC.get((l['c']['id'],m['k']),'').startswith(('COLlive','Anash'))]
    if fx and o.get('pf') is not None and O[tp(o['pf'])].get('he'):
        F=O[tp(o['pf'])]
        if any(compat(toks(split(re.sub(r"^((הרב|ר׳|ר')\s+)+",'',p['fatherHe']))[0]),toks(split(F['he'])[0])) for p in fx): sc+=3; why.append('father')
        else: sc-=4; why.append('otherfather '+F['he'])
    return sc,why
FSRC={}
for x in json.load(open(W+'data/fathers.json'))['people']:
    for c in x['centers']: FSRC[(c,x['person'])]=x['source']
BEST={}
for rnd in range(3):
    res={}; amb=[]; j0=joined[0]
    for i,m in enumerate(MP):
        if m['fem']: continue
        ln=m['ls'][0]['p'].get('lastName') or ''; h=HL.get(ln)
        if not h: continue
        c={}
        for s in skel(h):
            for o in inv.get(s,()):
                o=O[tp(o['i'])]
                if o['i'] not in c and any(surok(h,split(n)[1]) for n in forms(o)): c[o['i']]=o
        r=sorted(((*score(m,o),o['i']) for o in c.values()),key=lambda x:-x[0]); r=[x for x in r if x[0]>-9]
        if not r: continue
        BEST[i]=[(x[0],x[1],x[2]) for x in r[:3]]
        top_=[x for x in r if x[0]>=4.5]
        # (told of twice, in his father's article and in his father-in-law's: one man where nothing says otherwise)
        if len(top_)>1:
            pls=lambda x:{w for w in x[1] if w.startswith('city')}
            ok=all(pls(x)&pls(y) or any(w=='nee' or w.startswith('wife') for w in x[1]) and any(w=='nee' or w.startswith('wife') for w in y[1]) for a_,x in enumerate(top_) for y in top_[a_+1:])
            if ok and not any(clash(x[2],y[2]) for a_,x in enumerate(top_) for y in top_[a_+1:]):
                k=top_[0][2]
                for x in top_[1:]: k=join(k,x[2]) if k is not None else None
                if k is not None: k=tp(k); res[i]=(*score(m,O[k]),k); continue
        if r[0][0]>=4.5 and (len(r)<2 or r[0][0]-r[1][0]>=2): res[i]=r[0]
        elif r[0][0]>=3 and (len(r)==1 or r[1][0]<0 and any(w.startswith(('area','city')) for w in r[0][1]) and not any(w.startswith('other') for w in r[0][1])): res[i]=(r[0][0],r[0][1]+['only one'],r[0][2])   # (nobody else of that name in all of it)
        elif r[0][0]>=2.5: amb.append((m['k'],[l['c']['city'] for l in m['ls']][:3],[(x[0],O[x[2]]['he'],x[1],(O[x[2]].get('desc') or [''])[0][:60]) for x in r[:3]]))
    res={i:(v[0],v[1],tp(v[2])) for i,v in res.items()}
    print('round',rnd,'matched',len(res),'joined',joined[0])
    if joined[0]==j0: break
print(len(MP),'people on the map;',sum(not m['fem'] for m in MP),'men;',len(res),'men matched;',len(amb),'unsure')
# (one person of the graph, two of the map: the far surer one; both where they're one name in one place)
by=collections.defaultdict(list)
for i,v in res.items(): by[v[2]].append(i)
for g_,ii in by.items():
    if len(ii)<2: continue
    ii.sort(key=lambda i:-res[i][0]); f0=sorted(map(sorted,ht(MP[ii[0]]['ls'][0]['p']['firstName']))); c0={l['c']['city'] for l in MP[ii[0]]['ls']}
    sp0=next((l['sp']['p']['firstName'] for l in MP[ii[0]]['ls'] if l['sp']),None)
    twins=[i for i in ii[1:] if not (sp0 and any(l['sp'] and not compat(ht(sp0),ht(l['sp']['p']['firstName'])) for l in MP[i]['ls'])) and MP[i]['k'].split()[0][:3]==MP[ii[0]]['k'].split()[0][:3] and MP[i]['k'].split()[-1][:3]==MP[ii[0]]['k'].split()[-1][:3] and MP[i]['k']!=MP[ii[0]]['k'] and sorted(map(sorted,ht(MP[i]['ls'][0]['p']['firstName'])))==f0 and c0&{l['c']['city'] for l in MP[i]['ls']}]
    sure=res[ii[0]][0]-max([res[i][0] for i in ii[1:] if i not in twins],default=0)>=3 or 'only one' not in res[ii[0]][1] and all('only one' in res[i][1] for i in ii[1:] if i not in twins)
    for i in ii:
        if i in twins and sure or i==ii[0] and sure: continue
        res.pop(i)
# (namesakes, read by eye: not the article's man. Odessa's Wolf is married to Chana, Hanover's to Shterna; London's Gedalia
# Hertz is alive, the article's passed away in 5738; Moscow's Mendy Wilansky is married to Rivky, Rabbi Lazar's son-in-law beside him is Mendel)
NOT={('Binyamin Wolf','117885'),('Gedalia Hertz','117825'),('Mendy Wilansky','249438')}
for i in list(res):
    if (MP[i]['k'],str(MP[i]['ls'][0]['c']['id'])) in NOT: print('namesake',MP[i]['k'],O[res[i][2]].get('he')); res.pop(i)
used=collections.Counter(v[2] for v in res.values()); dup=[k for k,v in used.items() if v>1]; print('one graph person, two on the map:',len(dup))
for d in dup[:25]: print('  ',O[d]['he'],[(MP[i]['k'],MP[i]['ls'][0]['c']['city'],v[0],v[1]) for i,v in res.items() if v[2]==d])
for o in O:
    for k in('pf','pm'):
        if o.get(k) is not None: o[k]=tp(o[k])
    o['sp']=sorted({tp(x) for x in o['sp']}); o.pop('_d',None); o.pop('_p',None); o.pop('fn',None)
json.dump([o if uf[o['i']]==o['i'] else {'to':tp(o['i'])} for o in O],open(S+'graph2.json','w'),ensure_ascii=False)
json.dump({'best':{str(k):v for k,v in BEST.items()},'res':{str(k):v for k,v in res.items()},'mp':[{'k':m['k'],'fem':m['fem'],'ls':[l['c']['id'] for l in m['ls']],'sp':next((l['sp']['m'] for l in m['ls'] if l['sp']),None)} for m in MP]},open(S+'match.json','w'),ensure_ascii=False)
import random; random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
for i in random.sample(sorted(res),30):
    v=res[i]; o=O[v[2]]; print(round(v[0],1),MP[i]['k'],'|',MP[i]['ls'][0]['c']['city'],'<-',o['he'],'| art' if o.get('art') else '|','f:',O[tp(o['pf'])].get('he') if o.get('pf') is not None else '-','|',v[1])
print('--- unsure'); 
for a in random.sample(amb,12): print(a)
