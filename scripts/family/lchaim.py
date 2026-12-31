# the l'chaim and wedding posts on the tree (owner, Dec 31: "you can use lchaims and stuff ... it's extremely useful for younger like today")
# data/lchaims.json: 3,822 couples, COLlive and Anash.org, 2008 till now: [his names, family name, "of" where], hers, the day, the link.
# Reads the exported tree (after the doubles are joined), writes lch.json, which keep2.py puts in:
#   name: a nameless wife or daughter gets her name; marry: two who are both on the tree; add: a wife, a husband or a child who isn't.
# Who's who: the family name, the given names (Mushky is Chaya Mushka), the year, and either both families, or the town, or a name nobody else has.
import sys,re,json,pickle,collections,math
sys.argv=['x']
from twice import P,H,IDS,X,G,PL,KID,SZ,age,nm,R,S,HE,q_,ONE,TOT
from own import key
E=json.load(open(R+'data/lchaims.json'))
HJ=json.load(open(R+'web/data/he.json'))
# ---- names
NK={'mendy':'mendel','mendi':'mendel','mush':'mushka','mussie':'mushka','mussi':'mushka','mushky':'mushka','mushkie':'mushka','mushki':'mushka','moussia':'mushka','musya':'mushka','musia':'mushka','moussie':'mushka','chayale':'chaya','chayala':'chaya'}
def k1(w):
    w=re.sub(r"[^a-z]",'',w.lower()); return key(NK.get(w,w))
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
if __name__=='__main__':
    # how right the rules are: on the couples the tree has already by name
    t=collections.Counter(); wr=[]
    for e in E:
        y=ypost(e); 
        for z,f in(('g',0),('k',1)):
            o='k' if z=='g' else 'g'
            for i in cand(gk(e[z][0]),e[z][1],f,y):
                r,w=wifeok(i,gk(e[o][0]),e[o][1],1-f)
                if r!='yes': continue
                j,h=who(e,z,i); 
                if h=='person': t['person '+('right' if j==i else 'wrong')]+=1; j!=i and wr.append((e,z,i,j,h))
                elif h=='family':
                    p=par(i,0)
                    t['family '+('father not told' if p<0 else 'right' if p==j else 'wrong')]+=1; p>=0 and p!=j and wr.append((e,z,p,j,h))
                else: t[h]+=1
                break
    print(t); show=lambda e:f"{e['d']} {e['g'][0]} {e['g'][1]} ({e['g'][2]}) + {e['k'][0]} {e['k'][1]} ({e['k'][2]})"
    for e,z,i,j,h in wr[:40]: print(show(e),z,h,'| tree',i,nm(i),'<',nm(par(i,0)),'| rule',j,nm(j),'<',nm(par(j,0)))
