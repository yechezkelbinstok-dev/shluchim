# the l'chaim and wedding posts on the tree (owner, Dec 31: "you can use lchaims and stuff ... it's extremely useful for younger like today")
# data/lchaims.json: 3,822 couples, COLlive and Anash.org, 2008 till now: [his names, family name, "of" where], hers, the day, the link.
# Reads the exported tree (after the doubles are joined), writes lch.json, which keep2.py puts in:
#   name: a nameless wife or daughter gets her name; marry: two who are both on the tree; add: a wife, a husband or a child who isn't.
# data/mazal.json: the mazal tov lists of the two sites (mazal.py): engagements with the fathers' names ("ben R' Shuey", "bas R' Avreml"),
#   put to the same couple's l'chaim or in their own right, and births, with the mother's family name. A father named settles whose child it is.
# Who's who: the family name, the given names (Mushky is Chaya Mushka), the year, and either both families, or the town, or a name nobody else has.
import sys,re,json,pickle,collections,math
sys.argv=['x']
from twice import P,H,IDS,X,G,PL,KID,SZ,age,nm,R,S,HE,q_,ONE,TOT
E=json.load(open(R+'data/lchaims.json'))
try: MZ=json.load(open(R+'data/mazal.json'))
except FileNotFoundError: MZ={'e':[],'b':[]}
HJ=json.load(open(R+'web/data/he.json'))
# ---- names
import difflib
from same import *
# ---- the mazal tov lists put with the l'chaims: the fathers' names to the couple already there, the other couples after them, the births last
def same_(a,b,m=14): return (m is None or abs(int(a['d'][:4])*12+int(a['d'][5:7])-int(b['d'][:4])*12-int(b['d'][5:7]))<=m) and all(ok(gk(a[z][0]),gk(b[z][0])) and sur(a[z][1],b[z][1]) for z in 'gk')
def key2(e): return sk(e['g'][1].split('-')[-1]),sk(e['k'][1].split('-')[-1])
BK_=collections.defaultdict(list)
for e in E: BK_[key2(e)].append(e)
for x in MZ['e']:
    h=[e for e in BK_[key2(x)] if same_(e,x)]
    for e in h:
        for z in('gf','kf'):
            if x.get(z) and len(x[z])>len(e.get(z,'')): e[z]=x[z]
        for z in 'gk':
            if x[z][2] and x[z][2] not in e[z][2]: e[z][2]=(e[z][2]+' / '+x[z][2]).strip(' /')   # (Stanford by the one site, Palo Alto by the other)
    if not h: x={'w':0,**x}; E.append(x); BK_[key2(x)].append(x)
for x in sorted(MZ['b'],key=lambda x:x['d']):
    h=[e for e in BK_[key2(x)] if same_(e,x,None) and e['d']<=x['d']]
    if h:
        if x.get('at') and 'b' in h[0]: h[0]['at']+=' / '+x['at']
        elif x.get('at'): h[0]['at']=x['at']
        continue
    x={'w':0,'b':1,**x}; E.append(x); BK_[key2(x)].append(x)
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
SYN={'jerusalem':'yerushalayim','jerusalem israel':'yerushalayim','brooklyn':'crown heights','new york':'crown heights','sao paulo':'s paulo','safed':'tzfas','tzfat':'tzfas','tsfas':'tzfas','migdal haemek':'migdal ha emek','kfar habad':'kfar chabad','vaughan':'toronto','thornhill':'toronto','bondi':'sydney','cote saint luc':'montreal','cote st luc':'montreal','manhattan':'new york city','leeds':'leeds','natzrat illit':'nof hagalil','north miami beach':'miami','miami beach':'miami','north miami':'miami','aventura':'miami','surfside':'miami','encino':'los angeles','tarzana':'los angeles','oak park':'detroit','west bloomfield':'detroit','southfield':'detroit','bal harbour':'miami','bal harbor':'miami','golders green':'london','hendon':'london','edgware':'london','stamford hill':'london','ilford':'london','caulfield':'melbourne','st kilda':'melbourne','squirrel hill':'pittsburgh','rogers park':'chicago','skokie':'chicago','north york':'toronto','nyc':'new york city','ch':'crown heights','upland':'rancho cucamonga','inland empire':'rancho cucamonga','claremont':'rancho cucamonga'}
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
def when(i,y,born=0):
    """could he be marrying that year? (his own years, his children's, his parents'); born: having a child then"""
    x=P[i]
    if born:
        if x.get('d'): return False
        if x.get('b'): return 18<=y-x['b']<=(50 if x.get('x') else 62)
        for k in(0,1):
            q=par(i,k)
            if q>=0 and P[q].get('b') and not 35<=y-P[q]['b']<=108: return False
        a=age(i); return a is None or 14<=y-a<=62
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
HANDF=[l.split()[:4] for l in open(R+'scripts/family/lchaim-fathers.txt',encoding='utf8') if l.strip() and l[0]!='#']
NOTHIM=collections.defaultdict(set)   # (day, family) -> the people of that name whose l'chaim it isn't, by a house of theirs on the map ("not:117632")
for d_,z_,s_,w_ in HANDF:
    if w_[:4]=='not:':
        q=[i for i,x in enumerate(P) if any(str(c[0])==w_[4:] for c in x.get('c') or []) and any(sur(s_,v) for v in FA[i])]
        NOTHIM[d_,s_]|=set(q)
        if not q: print('NOT HIM, NOBODY THERE',d_,s_,w_)
def cand(g,s,f,y,born=0,day=''):
    return sorted({i for i in BYS[f].get(sk(s.split('-')[-1]),[]) if any(sur(s,z) for z in (FA[i] if not f else ([P[i]['m'][0]] if P[i].get('m') else FA[i]))) and any(ok(g,t) for t in GV[i]) and when(i,y,born)}-NOTHIM.get((day,s),set()))
MM_=gk('Menachem Mendel'); YL_=gk('Yehuda'),gk('Leib'),gk('Yehudah')
def fg(e,z):
    w=(e.get(z+'f') or '').split(' of ')[0].split()   # (without the family's name, where it's told again)
    if len(w)>1 and sur(w[-1],e[z][1]): w=w[:-1]
    return gk(' '.join(w))
def okm(f,t): return ok(f,t) or len(f)==len(t)==1 and (f|t==MM_ or f==YL_[1] and t in YL_)   # (Yehudah L.)
def fok(i,f):
    """is he (she) that father's child? None: not known"""
    q=par(i,0)
    if not f or q<0 or not GV[q]: return None
    return any(okm(f,t) for t in GV[q])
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
for e in E:
    if not e.get('b'): GROOM[sk(e['g'][1].split('-')[-1])].append((gk(e['g'][0]),ypost(e),e['g'][1],e))
def groomed(i,s,y):
    """himself a groom in the posts less than 19 years before? (not one with another father, or another wife, unless he's of the same town)"""
    return any(any(ok(g,v) for v in GV[i]) and y-w<19 and sur(s,n) and fok(i,fg(e,'g')) is not False and (twn(e['g'][2])&T1[i]-MANY or not(any(GV[z] for z in P[i].get('s',[])) and wifeok(i,gk(e['k'][0]),e['k'][1],1)[0]=='no')) for g,w,n,e in GROOM[sk(s.split('-')[-1])])
NAMED=collections.defaultdict(list)
for e in E:
    for z in 'gk':
        if fg(e,z):
            for q in twn(e[z][2])-MANY: NAMED[sk(e[z][1].split('-')[-1]),q].append((fg(e,z),e[z][1]))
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
        if groomed(i,s,y): continue
        o.append(i)
    # (the couple's own brothers on shlichus there with the father, of whom the tree knows nothing else, aren't fathers to choose among)
    if len(o)>1: o=[i for i in o if not lone(i)] or o
    # (another father of that family there, by the lists: whose child it is isn't known)
    if len(o)==1 and any(sur(s,n) and not any(okm(v,w) for w in GV[o[0]]) for q in t for v,n in NAMED[sk(s.split('-')[-1]),q]): return []
    return o
DADS={(d_,z_,s_):w_ for d_,z_,s_,w_ in HANDF if w_[:4]!='not:'}
def fathers2(e,z):
    """the father the post names: a man by that name and family, of the right age, in that town, or a name nobody else would have"""
    f=fg(e,z); s=e[z][1]; t=twn(e[z][2]); y=ypost(e); c=[]
    if DADS.get((e['d'],z,s))=='yes':
        q=[i for i in BYS[0].get(sk(s.split('-')[-1]),[]) if any(sur(s,v) for v in FA[i][:1]) and any(okm(f,v) for v in GV[i])]
        if len(q)==1: return q
        print('HAND FATHER, NOT ONE',e['d'],s,[nm(i) for i in q])
    for i in BYS[0].get(sk(s.split('-')[-1]),[]):
        x=P[i]
        if not any(sur(s,v) for v in FA[i][:1]) or not any(okm(f,v) for v in GV[i]): continue
        if x.get('b') and not 38<=y-x['b']<=88 or (x.get('d') or 0)>1 and x['d']<y-25 or x.get('d')==1: continue
        a=age(i)
        if a and not 34<=y-a<=92 or not a and not T1[i] and not x.get('s'): continue
        if groomed(i,s,y): continue
        g=min(GV[i],key=len); h=T1[i]; m=t&h; l=2*max(1,SN[sk(s.split('-')[-1])])*pg(f if len(f)<=len(g) else g,0)
        if m: l*=min(TC[v] for v in m)/TN
        c.append((l*(1 if m or not(t and h) else 4),i,m))
    c.sort()
    if not c or c[0][0]>(.12 if c[0][2] else .04) or any(q[0]<=(max(.05,c[0][0]*8) if c[0][2]-MANY and not q[2] else max(.3,c[0][0]*4)) and not(lone(q[1]) and not lone(c[0][1]) and c[0][2] and not q[2]) for q in c[1:]): return []   # (one in that town, the others not)
    return [c[0][1]]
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
    f=1 if z=='k' else 0; o='g' if f else 'k'; g=gk(e[z][0]); y=ypost(e); c=[]; fa=fg(e,z)
    for i in cand(g,e[z][1],f,y,e.get('b'),e['d']):
        if fok(i,fa) is False: continue
        if f and P[i].get('m') and FA[i] and not sur(FA[i][0],P[i]['m'][0]) and difflib.SequenceMatcher(None,vow(FA[i][0]),vow(e['g'][1])).ratio()<.6: continue   # (she has another husband's name)
        if wifeok(i,gk(e[o][0]),e[o][1],1-f)[0] not in('','open') and i!=hide: continue
        l,m,bad=ev(i,e,z,f)
        if fok(i,fa): l*=2*pg(fa,0); bad=False
        c.append((l,i,m,bad))
    c.sort(); good=[q for q in c if q[2] and q[0]<=(.06 if f else .05) or not q[2] and not q[3] and q[0]<=.02]
    if good and not any(q[1]!=good[0][1] and not q[3] and q[0]<=max(.3,good[0][0]*4) for q in c): return good[0][1],'person'
    if good: return None,'two could be'
    if e.get('b'): return None,'no'
    r=kin(e,z,[q[1] for q in c]); return r or (None,'no' if not c else 'not sure')
lone=lambda i:not KID[i] and max(P[i].get('p') or [-1])<0 and not P[i].get('a') and not age(i)
def kin(e,z,c,me=None):
    """the family that side is of (or the child of it by that name)"""
    f=1 if z=='k' else 0; fa=fg(e,z); F=fathers2(e,z) if fa else fathers(e,z)
    if len(F)==1 and F[0]!=me and (fa or not twn(e[z][2])&MANY):
        k=kid_of(F[0],gk(e[z][0]),f)
        if not k: return F[0],'family'
        if len(k)==1 and k[0] in c: return k[0],'person'
        return None,'a child by that name, married to another'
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
    show=lambda e:f"{e['d']} {e['g'][0]} {e['g'][1]} ({e['g'][2]}){' ben '+e['gf'] if e.get('gf') else ''} + {e['k'][0]} {e['k'][1]} ({e['k'][2]}){' bas '+e['kf'] if e.get('kf') else ''}{' BIRTH '+e.get('at','') if e.get('b') else ''}"
    d=lambda i:f"{nm(i)}{' née '+P[i]['m'][0] if P[i].get('m') else ''} < {nm(par(i,0)) if par(i,0)>=0 else '.'}"
    blankw=lambda i:[w for w in P[i].get('s',[]) if not GV[w]]
    mom=lambda F:(P[F]['s'][0] if len(P[F].get('s',[]))==1 else -1)
    res=[]
    # (one couple's l'chaim and wedding both: the wedding)
    BYK=collections.defaultdict(list)
    for e in E: BYK[key2(e)].append(e)
    cv=lambda w:re.sub(r'(.)\1',r'\1',re.sub('[aeiouyh ]','',w.lower().replace('ie','i')))
    alike=lambda a,b:abs(int(a['d'][:4])*12+int(a['d'][5:7])-int(b['d'][:4])*12-int(b['d'][5:7]))<=8 and sur(a['g'][1],b['g'][1]) and sur(a['k'][1],b['k'][1]) and any(ok(gk(a[z][0]),gk(b[z][0])) or cv(a[z][0])==cv(b[z][0]) for z in 'gk')   # (Dvori and Devorie, Shifra and Shiffy: the two families within the year)
    SKIP_=set()
    for v in BYK.values():
        for x,a in enumerate(v):
            for b in v[x+1:]:
                if not(same_(a,b) or alike(a,b)): continue
                q=min(a,b,key=lambda z:(bool(z['w']),len(twn(z['g'][2]))+len(twn(z['k'][2])),z['d'])); SKIP_.add(id(q)); o=b if q is a else a
                # (what the one left out tells goes to the one kept: the fathers, and the town by its other name)
                for z in 'gk':
                    if q.get(z+'f') and not o.get(z+'f'): o[z+'f']=q[z+'f']
                    if twn(q[z][2])-twn(o[z][2]): o[z][2]=(o[z][2]+' / '+q[z][2]).strip(' /')
    for n,e in enumerate(E):
        if id(e) in SKIP_: st['the same couple posted twice']+=1; continue
        y=ypost(e); done=False
        # both on the tree as a couple already, or he (she) with a nameless one of that family
        for z,o,f in(('g','k',0),('k','g',1)):
            for i in cand(gk(e[z][0]),e[z][1],f,y,e.get('b'),e['d']):
                r,w=wifeok(i,gk(e[o][0]),e[o][1],1-f)
                if r in('yes','blank') and (fok(i,fg(e,z)) is False or fok(w,fg(e,o)) is False):
                    st['the couple, another father']+=1; LOG.append(('OTHER FATHER',show(e),d(i),'+',d(w))); continue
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
    # (one man who might be the groom of two posts: his town tells, or his father; the others are another by his name, a child of the family they tell of)
    BYP=collections.defaultdict(list)
    for n_,r in enumerate(res):
        if r[0]=='pair' and not E[r[1]].get('b'):
            for z,(x,h) in zip('gk',r[2:]):
                if h=='person': BYP[x].append((n_,z))
        elif r[0]!='pair': BYP[r[3]].append((n_,None)); BYP[r[4]].append((n_,None))
    for x,v in BYP.items():
        if len(v)<2: continue
        sure=[(n_,z) for n_,z in v if z is None]; hit=[(n_,z) for n_,z in v if z and (fok(x,fg(E[res[n_][1]],z)) or twn(E[res[n_][1]][z][2])&T1[x]-BIG)]
        if len(sure)>1:
            both=[(n_,z) for n_,z in sure if any(twn(E[res[n_][1]][q][2])&(T1[x]-BIG) for q in 'gk') or twn(E[res[n_][1]].get('at',''))&(T1[x]-BIG)]
            if len({key2(E[res[n_][1]]) for n_,z in sure})<2: continue
            sure=both if len(both)==1 else []
        keep=sure if len(sure)==1 else hit if not sure and len(hit)==1 else []
        for n_,z in v:
            if (n_,z) in keep: continue
            r=list(res[n_]); e=E[r[1]]; 
            if r[0]!='pair':
                if e.get('b'): continue
                r=['pair',r[1],kin(e,'g',[],x) or (None,'no'),kin(e,'k',[],x) or (None,'no')]; st['another by that name']+=1; LOG.append(('ANOTHER',show(e),d(x))); res[n_]=tuple(r); continue
            if z is None: continue   # (settled already, by the other side)
            r[2 if z=='g' else 3]=kin(e,z,[],x) or (None,'no'); st['another by that name']+=1; LOG.append(('ANOTHER',show(e),d(x))); res[n_]=tuple(r)
    res=[r for r in res if r[0]!='pair' or r[2][0] is not None or r[3][0] is not None]
    # (one man in two couples: not sure which)
    cnt=collections.Counter()
    for born in(0,1):   # (a birth gives way to an engagement)
        c_=collections.Counter()
        for r in res:
            if bool(E[r[1]].get('b'))==bool(born): c_.update([x for x,h in r[2:] if h=='person'] if r[0]=='pair' else r[3:5])
        if born:
            res=[r for r in res if not E[r[1]].get('b') or not any(cnt[x]or c_[x]>1 for x in([x for x,h in r[2:] if h=='person'] if r[0]=='pair' else r[3:5]))]
            c_=collections.Counter(x for r in res if E[r[1]].get('b') for x in([x for x,h in r[2:] if h=='person'] if r[0]=='pair' else r[3:5]))
        cnt+=c_
    I=lambda i:IDS[i]
    # a father the post names who isn't on the tree at all: put there by his name, one for all his children (the same family, name and town)
    ND=[]
    def nodad(e,z,x=None):
        w=(e.get(z+'f') or '').split(' of ')[0].split(); fa=fg(e,z); fn=e[z][1]
        if len(w)>1 and sur(w[-1],fn): w=w[:-1]
        if e.get('b') or not fa or len(w)>3 or not all(re.fullmatch(r"[A-Z][a-z'’]+(?:-[A-Z]?[a-z]+)?",v) for v in w): return None
        if x is not None and par(x,0)>=0: return None
        q=[i for i in BYS[0].get(sk(fn.split('-')[-1]),[]) if any(sur(fn,q) for q in FA[i][:1]) and any(okm(fa,v) for v in GV[i])]
        if q and DADS.get((e['d'],z,fn))!='new':
            if len(q)==1 and lone(q[0]): LOG.append(('FATHER?',show(e),z,nm(q[0]),IDS[q[0]],'/'.join(sorted(T1[q[0]])),'+',' '.join(nm(w) for w in P[q[0]].get('s',[]))))
            return None
        t=twn(e[z][2])-BIG; y=ypost(e)
        for n,(f_,t_,y_,s_,_) in enumerate(ND):
            if f_==fa and sur(fn,s_) and t&t_ and abs(y-y_)<=22: ND[n][1].update(t); return n
        g=hgiv(' '.join(w),0)
        ND.append([fa,set(t),y,fn,dict(f=0,g=[' '.join(w),g],s=[fn,hsur(fn)])]); return len(ND)-1
    def new(e,z,**k):
        g=re.sub(r'\s+',' ',e[z][0]); return dict(f=1 if z=='k' else 0,g=[g,hgiv(g,1 if z=='k' else 0)],s=[e[z][1],hsur(e[z][1])],**k)
    for r in res:
        n=r[1]; e=E[n]; w8={'born':1} if e.get('b') else {'d':e['d'],'w':1 if e['w'] else 0,'u':e['u']}
        if r[0]!='pair':
            _,_,z,i,w=r; o='k' if z=='g' else 'g'
            if cnt[i]>1 or cnt[w]>1: st['twice in the posts']+=1; LOG.append(('TWICE',show(e),d(i))); continue
            op=dict(k='couple',a=I(i),b=I(w),**w8)
            if r[0]=='blank': op['name']=[e[o][0],hgiv(e[o][0],1 if o=='k' else 0)]; st['named']+=1; LOG.append(('NAME',show(e),d(i),'=',d(w)))
            else: st['there already']+=1
            # (her family's name, where the tree has none: a couple no other is likely to be, or the same town)
            h_,w_=(i,w) if z=='g' else (w,i)
            if not P[w_].get('m') and par(w_,0)<0 and GV[h_]:
                t_=twn(e.get('at','')+' / '+e['g'][2]); m_=t_&towns(h_); l_=2*max(1,SN[sk(e['g'][1].split('-')[-1])])*pg(gk(e['g'][0]),0)*(pg(gk(e['k'][0]),1) if r[0]=='yes' else 1)*(min(TC[v] for v in m_)/TN if m_ else 1)
                if l_<=.05: op['née']=[e['k'][1],hsur(e['k'][1])]; st['née']+=1; LOG.append(('NÉE',show(e),e.get('at',''),d(h_),'+',d(w_)))
                else: LOG.append(('NÉE?',show(e),e.get('at',''),d(h_),'+',d(w_)))
            for x,q in((i,z),(w,o)):
                nd=nodad(e,q,x) if GV[x] or r[0]=='blank' else None
                if nd is not None: OPS.append(dict(k='nd',a=I(x),nd=nd)); st['father put']+=1; LOG.append(('FATHER PUT',show(e),d(x),'<',ND[nd][4]['g'][0]))
                # (and he, or she, again by the parents: one person)
                j,h=who(e,q,x)
                if h=='person' and j==x and par(x,0)<0 and not e.get('b'): j,h=kin(e,q,cand(gk(e[q][0]),e[q][1],1 if q=='k' else 0,ypost(e)),x) or (None,'')   # (he himself is there: whose child he is)
                if h=='person' and j!=x and j not in(i,w) and cnt[j]==0:
                    ag=against(x,j)
                    if ag or [v for v in P[j].get('s',[]) if GV[v]]: LOG.append(('DOUBLE, LEFT',show(e),d(x),'|',d(j),ag)); st['double, left']+=1
                    else: OPS.append(dict(k='join',a=I(x),b=I(j))); st['double joined']+=1; LOG.append(('DOUBLE',show(e),d(x),'|',d(j)))
                elif h=='family' and not e.get('b') and par(x,0)<0 and j!=x and not (P[x].get('b') and P[j].get('b') and P[x]['b']-P[j]['b']<16): OPS.append(dict(k='dad',a=I(x),pf=I(j),pm=I(mom(j)) if mom(j)>=0 else None)); st['father found']+=1; LOG.append(('FATHER',show(e),d(x),'<',d(j)))
            OPS.append(op); continue
        (a,ha),(b,hb)=r[2:]
        if ha=='person' and cnt[a]>1 or hb=='person' and cnt[b]>1: st['twice in the posts']+=1; LOG.append(('TWICE',show(e),a and d(a),b and d(b))); continue
        op=dict(k='pair',**w8)
        for side,z,x,h in(('a','g',a,ha),('b','k',b,hb)):
            if h=='person':
                op[side]=I(x); bl=blankw(x)
                nd=nodad(e,z,x)
                if nd is not None: OPS.append(dict(k='nd',a=I(x),nd=nd)); st['father put']+=1; LOG.append(('FATHER PUT',show(e),d(x),'<',ND[nd][4]['g'][0]))
                if bl: op['bl_'+side]=I(bl[0])
            else:
                q=new(e,z)
                if h=='family':
                    key_=(x,z,tuple(sorted(gk(e[z][0]))))
                    if any(k[0]==x and k[1]==z and ok(frozenset(k[2]),gk(e[z][0])) for k in NEWK): op=None; st['the same child twice']+=1; LOG.append(('CHILD TWICE',show(e))); break
                    NEWK[key_]=n; q['pf']=I(x); q['pm']=I(mom(x)) if mom(x)>=0 else None
                else:
                    nd=nodad(e,z)
                    if nd is not None: q['nd']=nd; st['father put, with the child']+=1; LOG.append(('FATHER PUT, NEW',show(e),e[z][0],'<',ND[nd][4]['g'][0]))
                op[side]=q
        if not op: continue
        hs=tuple('person' if h=='person' else 'family' if h=='family' else '-' for h in(ha,hb)); st[f'{hs[0]} + {hs[1]}']+=1
        LOG.append((f'{hs[0].upper()} + {hs[1].upper()}',show(e),d(a) if a is not None else '','=',d(b) if b is not None else '')); OPS.append(op)
    OPS.insert(0,dict(k='fathers',l=[q[4] for q in ND])); st['fathers new']=len(ND)
    json.dump(OPS,open(S+'lch.json','w'),ensure_ascii=False)
    print('OPS',len(OPS),dict(st)); print('NO HEBREW',len(miss),' '.join(f'{k}:{v}' for k,v in miss.most_common(900)))
    for l in LOG: print(*l,sep=' | ')
