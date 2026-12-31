# the l'chaim and wedding posts on the tree (owner, Dec 31: "you can use lchaims and stuff ... it's extremely useful for younger like today")
# data/lchaims.json: 3,822 couples, COLlive and Anash.org, 2008 till now: [his names, family name, "of" where], hers, the day, the link.
# Reads the exported tree (after the doubles are joined), writes lch.json, which keep2.py puts in:
#   name: a nameless wife or daughter gets her name; marry: two who are both on the tree; add: a wife, a husband or a child who isn't.
# Who's who: the family name, the given names (Mushky is Chaya Mushka), the year, and either both families, or the town, or a name nobody else has.
import sys,re,json,pickle,collections,math
sys.argv=['x']
from twice import P,H,IDS,X,G,PL,KID,SZ,age,nm,R,S,HE,q_,ONE,TOT
E=json.load(open(R+'data/lchaims.json'))
HJ=json.load(open(R+'web/data/he.json'))
# ---- names
from told import nick as k1
DROP={'halevi','hacohen','hakohen',''}
def gk(s): return frozenset(z for z in(k1(w) for w in re.split(r'[\s\-]+',s) if w.lower() not in DROP and len(re.sub('[^A-Za-z]','',w))>1) if z)
vow=lambda w:re.sub(r'(.)\1+',r'\1',re.sub(r"[^a-z]",'',w.lower()))
def sk(w):
    w=re.sub(r"[^a-z]",'',w.lower()); w=re.sub('sch|sh|sz|cz','s',w.replace('tch','c').replace('tsch','c')); w=re.sub('tz|ts|z','z',w).replace('ch','h').replace('kh','h').replace('ph','f').replace('ck','k').replace('w','v').replace('c','k').replace('dt','t').replace('q','k')
    return re.sub(r'(.)\1+',r'\1',re.sub('(?!^)[aeiouyh]','',re.sub('^[aeiouy]+','a',w)))
import difflib
def sur(a,b):
    a,b=a.split('-')[-1].strip(),b.split('-')[-1].strip()
    return bool(a and b) and (vow(a)==vow(b) or sk(a)==sk(b) and difflib.SequenceMatcher(None,vow(a),vow(b)).ratio()>=.6)
ok=lambda a,b:bool(a) and bool(b) and (a<=b or b<=a)
# ---- each person: given names (all the ways), family names, towns
def fam(i):
    x=P[i]; k=x.get('k',[1,1])[0]; w=x['n'][0].split(); o=[]
    if k and len(w)>k: o.append(' '.join(w[-k:]))
    if x.get('m'): o.append(x['m'][0])
    return o
def giv(i):
    x=P[i]; k=x.get('k',[1,1])[0]; w=x['n'][0].split(); a=w[:-k] if k and len(w)>k else w; r=[gk(' '.join(a))]
    for c in x.get('c',[]): r.append(gk(' '.join(c[1].split()[:-1])))
    return [z for z in r if z]
GV=[giv(i) if P[i]['n'][0] else [] for i in range(len(P))]; FA=[fam(i) if P[i]['n'][0] else [] for i in range(len(P))]
C2=collections.defaultdict(set)
SYN={'jerusalem':'yerushalayim','jerusalem israel':'yerushalayim','brooklyn':'crown heights','new york':'crown heights','sao paulo':'s paulo','safed':'tzfas','tzfat':'tzfas','tsfas':'tzfas','migdal haemek':'migdal ha emek','kfar habad':'kfar chabad','vaughan':'toronto','thornhill':'toronto','bondi':'sydney','cote saint luc':'montreal','cote st luc':'montreal','manhattan':'new york city','leeds':'leeds','natzrat illit':'nof hagalil','north miami beach':'miami','miami beach':'miami','north miami':'miami','aventura':'miami','surfside':'miami','encino':'los angeles','tarzana':'los angeles','oak park':'detroit','west bloomfield':'detroit','southfield':'detroit','bal harbour':'miami','bal harbor':'miami','golders green':'london','hendon':'london','edgware':'london','stamford hill':'london','ilford':'london','caulfield':'melbourne','st kilda':'melbourne','squirrel hill':'pittsburgh','rogers park':'chicago','skokie':'chicago','north york':'toronto','nyc':'new york city','ch':'crown heights'}
def twn(s):
    o=set()
    for z in re.split(r'/| and | & |;|\bformerly\b|\boriginally\b',s):
        z=z.split(',')[0]; z=re.sub(r"[^a-z ]",' ',z.lower().replace("'",'').replace('é','e').replace('ã','a')); z=re.sub(r'\s+',' ',z).strip()
        if z and z not in('israel','florida','new jersey','california','canada','australia','england','france','brazil','usa','uk','ny','nj','connecticut','ohio','texas','russia','ukraine','south africa','italy','germany'): o.add(SYN.get(z,z))
    return o
H2E=collections.defaultdict(set)
for a,b in HJ['cities'].items(): H2E[ONE.get(q_(b),q_(b))]|=twn(a)
def tw1(i):
    o=set()
    for v in PL[i]: o|=H2E.get(v,set())
    for c in P[i].get('c',[]): o|=twn(H.get(str(c[0]),['',''])[0])
    return o
T1=[tw1(i) for i in range(len(P))]
def par(i,k): return P[i].get('p',[-1,-1])[k]
BIG={'crown heights'}
def towns(i):
    o=set(T1[i])
    for k in(0,1):
        if par(i,k)>=0: o|=T1[par(i,k)]
    return o
TC=collections.Counter(t for i in range(len(P)) if P[i]['n'][0] for t in towns(i)); TN=sum(1 for i in range(len(P)) if towns(i))
BYS=[collections.defaultdict(list),collections.defaultdict(list)]
for i in range(len(P)):
    for f in FA[i]: BYS[1 if P[i].get('x') else 0][sk(f.split('-')[-1])].append(i)
SN=collections.Counter(sk(f.split('-')[-1]) for i in range(len(P)) if not P[i].get('x') for f in FA[i][:1])
FQ=[collections.Counter(),collections.Counter()]
for i in range(len(P)):
    if GV[i]: FQ[1 if P[i].get('x') else 0][GV[i][0]]+=1
_pg={}
def pg(g,f):
    if (g,f) not in _pg: _pg[g,f]=max(3,sum(c for t,c in FQ[f].items() if ok(g,t)))/sum(FQ[f].values())
    return _pg[g,f]
gone=lambda i:bool(P[i].get('d')) 
ypost=lambda e:int(e['d'][:4])+3760+(1 if e['d'][5:]>'09-15' else 0)
def when(i,y):
    """could he be marrying that year? (his own years, his children's, his parents')"""
    x=P[i]
    if x.get('d') and x['d']>1 and x['d']<y: return False
    if x.get('d')==1: return False
    if x.get('b'): return 17<=y-x['b']<=45
    if any(P[k].get('b') and P[k]['b']<y or P[k].get('s') or KID[k] for k in KID[i]): return False
    for k in(0,1):
        q=par(i,k)
        if q>=0 and P[q].get('b') and not 34<=y-P[q]['b']<=90: return False
        if q>=0 and (P[q].get('d') or 0)>1 and P[q]['d']<y-45: return False
        for z in(0,1):
            r=par(q,z) if q>=0 else -1
            if r>=0 and P[r].get('b') and not 52<=y-P[r]['b']<=150: return False
    a=age(i); return a is None or 12<=y-a<=50
def cand(g,s,f,y):
    return sorted({i for i in BYS[f].get(sk(s.split('-')[-1]),[]) if any(sur(s,z) for z in (FA[i] if not f else ([P[i]['m'][0]] if P[i].get('m') else FA[i]))) and any(ok(g,t) for t in GV[i]) and when(i,y)})
def wifeok(i,g,s,f):
    """i's husband (wife) as the tree has: '' none, 'yes' the same, 'blank' the family fits a nameless one, 'no'"""
    r=''
    for w in P[i].get('s',[]):
        fs=[P[w]['m'][0]] if P[w].get('m') else []
        q=par(w,0)
        if q>=0 and FA[q]: fs+=FA[q][:1]
        if not f: fs=FA[w][:1]
        if GV[w]:
            if any(ok(g,t) for t in GV[w]) and (not fs or any(sur(s,z) for z in fs)): return 'yes',w
            r='no'
        elif fs and any(sur(s,z) for z in fs): return 'blank',w
        elif not fs: r=r or 'open'
        else: r='no'
    return r,None
def ev(i,e,z,f):
    """how many others like him you'd expect: the family's size, the names, the town"""
    g=gk(e[z][0]); t=twn(e[z][2]); h=towns(i); m=t&h; l=2*max(1,SN[sk(e[z][1].split('-')[-1])])*pg(g if len(g)<len(GV[i][0]) else GV[i][0],f)
    if m: l*=min(TC[v] for v in m)/TN
    return l,m,bool(t and h and not m)
# towns with many families by one name, not all of them on the tree
MANY=set("crown heights,kfar chabad,yerushalayim,los angeles,montreal,melbourne,toronto,london,chicago,pittsburgh,miami,monsey,sydney,detroit,paris,new york city,johannesburg,buenos aires,s paulo,moscow,morristown,manchester,new haven,lod,bnei brak,tzfas,brunoy,boro park,flatbush,nachlat har chabad,migdal ha emek,philadelphia,buffalo,five towns,antwerp,beitar illit,elad,rechovot,ramat gan,natania,petach tikva,haifa,ashdod,tel aviv,kiryat malachi,beit shemesh,safed".split(','))
GROOM=collections.defaultdict(list)
for e in E: GROOM[sk(e['g'][1].split('-')[-1])].append((gk(e['g'][0]),ypost(e),e['g'][1]))
def fathers(e,z):
    """the one family of that name on the map in that town"""
    s=e[z][1]; t=twn(e[z][2]); y=ypost(e); o=[]
    if not t: return []
    for i in BYS[0].get(sk(s.split('-')[-1]),[]):
        x=P[i]
        if not x.get('c') or not T1[i]&t or not any(sur(s,v) for v in FA[i][:1]) or not x.get('s'): continue
        if x.get('b') and not 38<=y-x['b']<=85: continue
        if (x.get('d') or 0)>1 and x['d']<y-25: continue
        a=age(i)
        if a and y-a<34: continue
        # (himself a groom in the posts less than 19 years before, or his parents too young)
        if any(any(ok(g,v) for v in GV[i]) and y-w<19 and sur(s,n) for g,w,n in GROOM[sk(s.split('-')[-1])]): continue
        o.append(i)
    # (father and son both there: the father, when the son's own year fits no wedding)
    return o
def kid_of(p,g,f):
    return [k for k in KID[p] if bool(P[k].get('x'))==bool(f) and any(ok(g,v) for v in GV[k])]
def already(p,e,z):
    """the couple stands there among the family's children, under a longer name: one of that sex, married into the other's family"""
    o='k' if z=='g' else 'g'
    for k in KID[p]:
        if bool(P[k].get('x'))!=(z=='k'): continue
        for w in P[k].get('s',[]):
            q=par(w,0); fs=([P[w]['m'][0]] if P[w].get('m') else [])+(FA[q][:1] if q>=0 else []) if z=='g' else FA[w][:1]
            if any(sur(e[o][1],f) for f in fs):
                a,b=gk(e[z][0]),gk(e[o][0]); x=any(a&t for t in GV[k]); y=any(b&t for t in GV[w])
                if x and y or x and not GV[w] or y and any({t[:1] for t in a}&{t[:1] for t in g} for g in GV[k]) or x and not any(b and t for t in GV[w]): return k,w
                if x or y: return k,w
    return None
def who(e,z,hide=None):
    """the tree's person for one side of the couple: (person, how) or (None, why not)"""
    f=1 if z=='k' else 0; o='g' if f else 'k'; g=gk(e[z][0]); y=ypost(e); c=[]
    for i in cand(g,e[z][1],f,y):
        if wifeok(i,gk(e[o][0]),e[o][1],1-f)[0] not in('','open') and i!=hide: continue
        l,m,bad=ev(i,e,z,f); c.append((l,i,m,bad))
    c.sort(); good=[q for q in c if q[2] and q[0]<=(.06 if f else .05) or not q[2] and not q[3] and q[0]<=.02]
    if good and not any(q[1]!=good[0][1] and not q[3] and q[0]<=max(.3,good[0][0]*4) for q in c): return good[0][1],'person'
    if good: return None,'two could be'
    F=fathers(e,z); t=twn(e[z][2])
    if len(F)==1 and not t&MANY:
        k=kid_of(F[0],g,f)
        if not k: return F[0],'family'
        if len(k)==1 and k[0] in [q[1] for q in c]: return k[0],'person'
        return None,'a child by that name, married to another'
    return None,'no' if not c else 'not sure'
# ---- the Hebrew of a name as the posts spell it: as the tree and the map have it
from en import translit
import unicodedata
HG=[collections.defaultdict(collections.Counter),collections.defaultdict(collections.Counter)]; HS=collections.defaultdict(collections.Counter)
lo=lambda w:re.sub(r"[^a-z\-]",'',unicodedata.normalize('NFD',w.lower().replace("'",'')))
for x in P:
    e,h=x['n']; k=x.get('k',[1,1]); a,b=e.split(),h.split()
    if not e or not h: continue
    if len(a)-k[0]==len(b)-k[1]>0:
        for u,v in zip(a[:len(a)-k[0]],b[:len(b)-k[1]]): HG[1 if x.get('x') else 0][lo(u)][v]+=1
    if k[0] and k[1] and len(a)>k[0]: HS[lo(' '.join(a[-k[0]:]).replace(' ','-'))][' '.join(b[-k[1]:])]+=1
    if x.get('m'): HS[lo(x['m'][0].replace(' ','-'))][x['m'][1]]+=1
for u,v in HJ['first'].items():
    if ' ' not in u: 
        for f in(0,1): HG[f][lo(u)][v]+=3
for u,v in HJ['last'].items(): HS[lo(u.replace(' ','-'))][v]+=5
HAND={}
miss=collections.Counter()
def hgiv(s,f):
    o=[]
    for w in re.split(r'[\s\-]+',s):
        if not lo(w): continue
        c=HG[f].get(lo(w)) or HG[1-f].get(lo(w))
        if lo(w) in HAND1: o.append(HAND1[lo(w)])
        elif c: o.append(c.most_common(1)[0][0])
        else: miss['1 '+w]+=1; return ''
    return ' '.join(o)
def hsur(s):
    k=lo(s.strip().replace(' ','-'))
    if k in HAND2: return HAND2[k]
    if k in HS: return HS[k].most_common(1)[0][0]
    c=[(difflib.SequenceMatcher(None,k,z).ratio(),sum(n.values()),z) for z,n in HS.items() if sk(z)==sk(k)]
    if c and max(c)[0]>=.7: return HS[max(c)[2]].most_common(1)[0][0]
    if '-' in k:
        q=[hsur(z) for z in s.replace('-',' ').split()]
        if all(q): return ' '.join(q)
    miss['2 '+s]+=1; return ''
HAND1={}; HAND2={}
try: HAND1,HAND2=json.load(open(R+'data/lchaims-he.json'))
except FileNotFoundError: pass
from twice import against
if __name__=='__main__':
    st=collections.Counter(); OPS=[]; USED={}; LOG=[]; NEWK={}
    show=lambda e:f"{e['d']} {e['g'][0]} {e['g'][1]} ({e['g'][2]}) + {e['k'][0]} {e['k'][1]} ({e['k'][2]})"
    d=lambda i:f"{nm(i)}{' née '+P[i]['m'][0] if P[i].get('m') else ''} < {nm(par(i,0)) if par(i,0)>=0 else '.'}"
    blankw=lambda i:[w for w in P[i].get('s',[]) if not GV[w]]
    mom=lambda F:(P[F]['s'][0] if len(P[F].get('s',[]))==1 else -1)
    res=[]
    # (one couple's l'chaim and wedding both: the wedding)
    def twice_(a,b): return abs(int(a['d'][:4])*12+int(a['d'][5:7])-int(b['d'][:4])*12-int(b['d'][5:7]))<=14 and all(ok(gk(a[z][0]),gk(b[z][0])) and sur(a[z][1],b[z][1]) for z in 'gk')
    BYK=collections.defaultdict(list)
    for e in E: BYK[sk(e['g'][1].split('-')[-1]),sk(e['k'][1].split('-')[-1])].append(e)
    SKIP_={id(min(a,b,key=lambda z:(bool(z['w']),len(twn(z['g'][2]))+len(twn(z['k'][2])),z['d']))) for v in BYK.values() for x,a in enumerate(v) for b in v[x+1:] if twice_(a,b)}
    for n,e in enumerate(E):
        if id(e) in SKIP_: st['the same couple posted twice']+=1; continue
        y=ypost(e); done=False
        # both on the tree as a couple already, or he (she) with a nameless one of that family
        for z,o,f in(('g','k',0),('k','g',1)):
            for i in cand(gk(e[z][0]),e[z][1],f,y):
                r,w=wifeok(i,gk(e[o][0]),e[o][1],1-f)
                if r in('yes','blank'): res.append((r,n,z,i,w)); done=True; break
            if done: break
        if done: continue
        a,ha=who(e,'g'); b,hb=who(e,'k')
        for z,x,h in(('g',a,ha),('k',b,hb)):
            v=already(x,e,z) if h=='family' else None
            if v: st['there already, by the family']+=1; LOG.append(('THERE',show(e),d(v[0]),'+',d(v[1]))); res.append(('yes',n,z,v[0],v[1])); done=True; break
        if done: continue
        if a is None and b is None: st['neither on the tree']+=1; continue
        res.append(('pair',n,(a,ha),(b,hb)))
    # (one man in two couples: not sure which)
    cnt=collections.Counter()
    for r in res:
        if r[0]=='pair': cnt.update(x for x,h in r[2:] if h=='person')
        else: cnt.update(r[3:5])
    I=lambda i:IDS[i]
    def new(e,z,**k):
        g=re.sub(r'\s+',' ',e[z][0]); return dict(f=1 if z=='k' else 0,g=[g,hgiv(g,1 if z=='k' else 0)],s=[e[z][1],hsur(e[z][1])],**k)
    for r in res:
        n=r[1]; e=E[n]; w8={'d':e['d'],'w':1 if e['w'] else 0,'u':e['u']}
        if r[0]!='pair':
            _,_,z,i,w=r; o='k' if z=='g' else 'g'
            if cnt[i]>1 or cnt[w]>1: st['twice in the posts']+=1; LOG.append(('TWICE',show(e),d(i))); continue
            op=dict(k='couple',a=I(i),b=I(w),**w8)
            if r[0]=='blank': op['name']=[e[o][0],hgiv(e[o][0],1 if o=='k' else 0)]; st['named']+=1; LOG.append(('NAME',show(e),d(i),'=',d(w)))
            else: st['there already']+=1
            for x,q in((i,z),(w,o)):
                # (and he, or she, again by the parents: one person)
                j,h=who(e,q,x)
                if h=='person' and j!=x and j not in(i,w) and cnt[j]==0:
                    ag=against(x,j)
                    if ag or [v for v in P[j].get('s',[]) if GV[v]]: LOG.append(('DOUBLE, LEFT',show(e),d(x),'|',d(j),ag)); st['double, left']+=1
                    else: OPS.append(dict(k='join',a=I(x),b=I(j))); st['double joined']+=1; LOG.append(('DOUBLE',show(e),d(x),'|',d(j)))
                elif h=='family' and par(x,0)<0 and j!=x and not (P[x].get('b') and P[j].get('b') and P[x]['b']-P[j]['b']<16): OPS.append(dict(k='dad',a=I(x),pf=I(j),pm=I(mom(j)) if mom(j)>=0 else None)); st['father found']+=1; LOG.append(('FATHER',show(e),d(x),'<',d(j)))
            OPS.append(op); continue
        (a,ha),(b,hb)=r[2:]
        if ha=='person' and cnt[a]>1 or hb=='person' and cnt[b]>1: st['twice in the posts']+=1; LOG.append(('TWICE',show(e),a and d(a),b and d(b))); continue
        op=dict(k='pair',**w8)
        for side,z,x,h in(('a','g',a,ha),('b','k',b,hb)):
            if h=='person':
                op[side]=I(x); bl=blankw(x)
                if bl: op['bl_'+side]=I(bl[0])
            else:
                q=new(e,z)
                if h=='family':
                    key_=(x,z,tuple(sorted(gk(e[z][0]))))
                    if any(k[0]==x and k[1]==z and ok(frozenset(k[2]),gk(e[z][0])) for k in NEWK): op=None; st['the same child twice']+=1; LOG.append(('CHILD TWICE',show(e))); break
                    NEWK[key_]=n; q['pf']=I(x); q['pm']=I(mom(x)) if mom(x)>=0 else None
                op[side]=q
        if not op: continue
        hs=tuple('person' if h=='person' else 'family' if h=='family' else '-' for h in(ha,hb)); st[f'{hs[0]} + {hs[1]}']+=1
        LOG.append((f'{hs[0].upper()} + {hs[1].upper()}',show(e),d(a) if a is not None else '','=',d(b) if b is not None else '')); OPS.append(op)
    json.dump(OPS,open(S+'lch.json','w'),ensure_ascii=False)
    print('OPS',len(OPS),dict(st)); print('NO HEBREW',len(miss),' '.join(f'{k}:{v}' for k,v in miss.most_common(900)))
    for l in LOG: print(*l,sep=' | ')
