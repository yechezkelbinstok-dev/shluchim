# one person standing twice on the tree: "his son, R' Shlomo Zalman Lifshitz, Kfar Chabad" in one article, "his son-in-law, R' Shlomo Lifshitz,
# Kfar Chabad" in another (owner, Dec 31: "Same person, that means there's a lot of cases of it, so fix them where you could").
# Reads the exported tree (a first pass, NOSAME=1), writes same.json: pairs of tree2.pkl's numbers, which keep2.py joins.
# Joined: a couple whose names are both the same, or a man by the same name told of in the same town, where nothing speaks against it
# (parents, wives, years, two articles) and another man by that name there is very unlikely: how many bear the family name, times how
# common the given names are, times how common the town (or the wife's name) is.
import sys,re,json,pickle,collections
sys.argv=['x']
from en import *
from cross import FN,O
import cross as CR, names as NMS
R='/home/user/shluchim/'
P=json.load(open(R+'web/data/family.json')); H=P['h']; P=P['p']; IDS=json.load(open(S+'ids.json'))
X,up,fam,mi,SPEC=pickle.load(open(S+'tree2.pkl','rb'))
n_=max(IDS)+1-len(X)
if n_>0: up+=range(len(X),len(X)+n_); X+=[{} for _ in range(n_)]   # (cards.py reads the finished tree, with the people keep2.py put on)
def tp(i):
    while up[i]!=i: i=up[i]
    return i
N={i:n for n,i in enumerate(IDS)}; GX={x['gx']:i for i,x in enumerate(X) if 'gx' in x}
def node(g):
    while 'to' in O[g]: g=O[g]['to']
    return tp(GX[g])
TX=collections.defaultdict(list)
for k,g in FN.items():
    f=CR.F[k]
    try: n=N.get(node(g))
    except KeyError: continue
    if n is not None: TX[n].append((f[0],f[1],f[5] or ''))
# ---- names
def nz(w):
    w=re.sub(r"[\"'׳״\-]",'',w); w=re.sub('וו','ו',w); w=re.sub('יי','י',w); w=re.sub('(?<=.)א(?=.)','',w)
    return w.replace('כ','ק').replace('ת','ט').replace('ע','').rstrip('הא')
NICK={'מנדי':'מנחם מענדל','מענדי':'מנחם מענדל','מענדל':'מנחם מענדל','מנדל':'מנחם מענדל','יוסי':'יוסף','זלמן':'שניאור זלמן','לייבל':'יהודה לייב','לייב':'יהודה לייב','בערל':'דובער','ברל':'דובער','בער':'דובער',
 'שלומי':'שלמה','אבי':'אברהם','חני':'חנה','מושקי':'חיה מושקא','מושקא':'חיה מושקא','מושקה':'חיה מושקא','חנהלה':'חנה','רבקי':'רבקה','דבורי':'דבורה','שמוליק':'שמואל','איציק':'יצחק','לוי':'לוי יצחק','הירש':'צבי הירש','הערש':'צבי הירש','מיכל':'יחיאל מיכל'}
def g_(i):
    w=P[i]['n'][1].split()
    if not w: return '',frozenset()
    gi=[]; r=[z for z in w[:-1] if z not in('הלוי','הכהן','מ׳')]
    if 'דוב' in r and 'בער' in r: r=[z for z in r if z not in('דוב','בער')]+['דובער']
    for z in r: gi+=[nz(y) for y in NICK.get(z,z).split()]
    return nz(w[-1]),frozenset(gi)
G=[g_(i) for i in range(len(P))]
NM=[(set(P[i]['n'][1].split()[:-1]) if P[i]['n'][1] else set()) for i in range(len(P))]
def ok(a,b): return bool(a) and bool(b) and (a<=b or b<=a)
men=[i for i,x in enumerate(P) if not x.get('x') and G[i][1]]; wom=[i for i,x in enumerate(P) if x.get('x') and G[i][1]]
FM=collections.Counter(w for i in men for w in G[i][1]); FW=collections.Counter(w for i in wom for w in G[i][1])
SETS=(collections.Counter(G[i][1] for i in men),collections.Counter(G[i][1] for i in wom)); TOT=(len(men),len(wom)); _pg={}
def pg(s,w=0):
    """how many (a share) have all these given names"""
    if (s,w) not in _pg: _pg[s,w]=max(2,sum(c for t,c in SETS[w].items() if s<=t))/TOT[w]
    return _pg[s,w]
SZ=collections.Counter(G[i][0] for i in men)
# ---- towns
HE=json.load(open(R+'web/data/he.json'))['cities']; q_=lambda s:re.sub('["\'\\[\\]׳״]','',s)
CIT={q_(v) for v in HE.values() if len(v)>2}|{q_(z) for z in ['כפר חב"ד','קראון הייטס','נחלת הר חב"ד','ביתר','ביתר עילית','לוד','מונסי','בני ברק','מאה שערים','אלעד','נצרת עילית','נוף הגליל','מיאמי',"לוס אנג'לס",'לונדון','מנצסטר','אנטוורפן','מונטריאול','טורונטו','פריז','ברינואה','בית שמש','מודיעין עילית','קריית מלאכי','קרית מלאכי','קרית גת','קריית גת','סידני','מלבורן','רמת שלמה','נוה יעקב']}
CIT-=set('רמה שלוח חיים בעלה רבי שלום יוסף משה אור דן בר הר גן עמק בנימין אריאל שילה עלי מנחם יעקב רחל נריה מגדל יורק'.split())
ONE={'קרית מלאכי':'נחלת הר חבד','קריית מלאכי':'נחלת הר חבד','ביתר עילית':'ביתר','ביתר עלית':'ביתר','ברוקלין':'קראון הייטס','ניו יורק':'קראון הייטס','רמת שלמה':'ירושלים','נוה יעקב':'ירושלים','מאה שערים':'ירושלים','קרית גת':'קריית גת','נצרת עילית':'נוף הגליל','קרית אתא':'קריית אתא'}
def places(n):
    t=' '.join(q_(a[2]) for a in TX[n])+' '+q_(X[IDS[n]].get('desc') or ''); w=re.findall('[א-ת]+',t); o=set()
    for k in(1,2,3):
        for a in range(len(w)-k+1):
            g=' '.join(w[a:a+k])
            for v in((g,g[1:]) if g[0] in 'בלמש' else (g,)):
                if v in CIT and not(k==1 and len(v)<3): o.add(ONE.get(v,v))
    for c in P[n].get('c',[]): v=q_(H.get(str(c[0]),['',''])[1]); o.add(ONE.get(v,v))
    return o-{''}
PL=[places(i) if G[i][1] else set() for i in range(len(P))]; PC=collections.Counter(v for s in PL for v in s); PT=sum(1 for s in PL if s)
# ---- union of the pairs, the families read through it
U=list(range(len(P)))
def T(i):
    while U[i]!=i: i=U[i]
    return i
class V:
    def __init__(s,i): x=P[i]; s.p=[x.get('p',[-1,-1])[0],x.get('p',[-1,-1])[1]]; s.s=set(x.get('s',[])); s.a={x['a']} if x.get('a') else set(); s.c=bool(x.get('c')); s.b=x.get('b'); s.d=x.get('d'); s.g=[G[i][1]] if G[i][1] else []; s.pl=set(PL[i])
W=[V(i) for i in range(len(P))]; KID=collections.defaultdict(set)
for i,x in enumerate(P):
    for q in x.get('p',[]):
        if q>=0: KID[q].add(i)
def sps(i): return {T(w) for w in W[T(i)].s}
def kd(i): return {T(k) for k in KID[T(i)]}
def dif(i,j):
    """names that can't be one person's"""
    i,j=T(i),T(j); a,b=W[i].g,W[j].g
    if a and b and not any(ok(x,y) for x in a for y in b): return True
    # (two men of two families)
    u,v=P[i]['n'][1].split(),P[j]['n'][1].split()
    return not P[i].get('x') and len(u)>1 and len(v)>1 and not NMS.skel(u[-1])&NMS.skel(v[-1]) and not any(NMS.skel(z)&NMS.skel(w) for z in u[1:] for w in v[1:])
def good(i,j,lone=0): return not against(i,j,lone)
def against(i,j,lone=0):
    i,j=T(i),T(j); a,b=W[i],W[j]
    if i==j or bool(P[i].get('x'))!=bool(P[j].get('x')) or IDS[i] in SPEC or IDS[j] in SPEC: return 'one'
    if a.a and b.a: return 'two articles'
    # (chabad.org lists one man at two houses under two spellings: only with one wife, by her own family name too)
    if a.c and b.c and not any(P[u].get('m') and P[v].get('m') and nz(P[u]['m'][1])==nz(P[v]['m'][1]) and not dif(u,v) for u in P[i].get('s',[]) for v in P[j].get('s',[])): return 'two on the map'
    if not all(ok(x,y) for x in a.g for y in b.g): return 'names'
    if a.b and b.b and abs(a.b-b.b)>1 or (a.d or 0)>1 and (b.d or 0)>1 and abs(a.d-b.d)>1: return 'years'
    if a.b and (b.d or 0)>1 and b.d<a.b+12 or b.b and (a.d or 0)>1 and a.d<b.b+12: return 'years'
    for k in(0,1):
        p,q=a.p[k],b.p[k]
        if p>=0 and q>=0 and T(p)!=T(q) and (dif(p,q) or W[T(p)].a and W[T(q)].a): return 'parents'
    # (one wife each: they have to be one woman, by name and father)
    s=[w for w in sps(i)]; t=[w for w in sps(j)]
    if set(s)&set(t): return ''
    if s and t:
        def one(u,v): return not dif(u,v) and not any(W[u].p[k]>=0 and W[v].p[k]>=0 and T(W[u].p[k])!=T(W[v].p[k]) and dif(W[u].p[k],W[v].p[k]) for k in(0,1)) and not(W[u].a and W[v].a)
        if not any(one(u,v) for u in s for v in t): return 'wives'
        if not any((W[u].g and W[v].g) or not W[u].g or not W[v].g for u in s for v in t if one(u,v)): return 'wives'
    if j in {T(q) for q in a.p if q>=0} or i in {T(q) for q in b.p if q>=0} or i in kd(j) or j in kd(i): return 'father and son'
    # (his own brother by the same father isn't he; two children of one father by one name are the same child told twice only if nothing's told of one)
    return ''
def age(i):
    x=P[i]
    if x.get('b'): return x['b']
    for k in KID[i]:
        if P[k].get('b'): return P[k]['b']-28
    for q in x.get('p',[]):
        if q>=0 and P[q].get('b'): return P[q]['b']+31
    for w in x.get('s',[]):
        if P[w].get('b'): return P[w]['b']
        for q in P[w].get('p',[]):
            if q>=0 and P[q].get('b'): return P[q]['b']+34
    for k in KID[i]:
        for z in KID[k]:
            if P[z].get('b'): return P[z]['b']-56
    return None
OUT=[]; WHY={}
def join(i,j,why):
    i,j=T(i),T(j)
    if i==j: return
    key=lambda z:(bool(W[z].a),W[z].c,len(P[z]['n'][1].split()),-z)
    if key(j)>key(i): i,j=j,i
    a,b=W[i],W[j]; U[j]=i; a.s|=b.s; a.a|=b.a; a.c|=b.c; a.b=a.b or b.b; a.d=a.d or b.d; a.g+=b.g; a.pl|=b.pl; KID[i]|=KID[j]; OUT.append((IDS[i],IDS[j])); WHY.setdefault(why,[]).append((i,j))
    pa=[(a.p[k],b.p[k]) for k in(0,1)]
    for k in(0,1):
        if a.p[k]<0: a.p[k]=b.p[k]
    # (and what follows: his father told twice, his wife, their children)
    for p,q in pa:
        if p>=0 and q>=0 and T(p)!=T(q) and not dif(p,q): join(p,q,'his parent')
    s=sorted(sps(i))
    for x in range(len(s)):
        for y in s[x+1:]:
            u,v=T(s[x]),T(y)
            if u!=v and not dif(u,v) and not(W[u].a and W[v].a) and all(W[u].p[k]<0 or W[v].p[k]<0 or not dif(W[u].p[k],W[v].p[k]) for k in(0,1)): join(u,v,'his wife')
    ks=sorted(kd(i))
    for x in range(len(ks)):
        for y in ks[x+1:]:
            u,v=T(ks[x]),T(y)
            if u!=v and W[u].g and W[v].g and not dif(u,v) and good(u,v,1): join(u,v,'their child')
# ---- read by hand: not the same (the Hebrew names, his and hers or his alone); and the same though the count alone wouldn't say so
NOT=[('מנחם כהן','אסתר'),('ישראל הכט','רחל'),('ישראל פרידמן','שרה'),('מענדל דייטש','שטערנא'),('מרדכי מייזליש','לאה'),('אפרים בן ציון שטיין','חנה'),('חיים איטקין','חני'),('יצחק שמערלינג','שרה'),('מרדכי שטרנברג','גיטל')]
# (his name, a wife's or child's: all the men who fit are one)
YES=[('Yosef Lerman|Yossi Lerman','Esther'),('Shmuel Horowitz','Bracha'),('Menachem Mendel Feldman','Freida'),('Shmuel Vaisfiche','Sara'),('Berel Raskin|Sholom Dovber Raskin','Esther'),('Yosef Yitzchok Levin|Yossef Lewin','Bracha'),
 ('Yosef Yitzchok Lipsker|Yossi Lipsker','(Leah Tziv|Layah)'),('Sholom Dovber Levitin|Yitzchok Dovber Levitin|Berel Levitin','(Feiga|Fayge)'),('Menachem Mendel Gurary|Mendel Gurary','Esther')]
APART={('משה קזרנובסקי',)}
# (his wife twice, by hand: the names spelled too far apart)
HERS=[('חיים קפלן','רבקה','שרה'),('זוסיא קאזאצקוב','ראדיא','ראדזיא'),('מרדכי מאיר בריסקי','אטל','עטיל'),('מרדכי מענדל קדנר','פריידא','שרה'),('יוסף מינקוביץ','פעסי','פיסי')]
# (one father's child under two names, read by hand)
SIBS={tuple(sorted(z.split('|'))) for z in """חיה עמינא שושנה ניומן|אמינה ניומן
ניסן מור יוסף|ישראל ניסן מור יוסף
מרדכי בעגון|מוטי בגון
שלמה זלמן ברקוביץ'|שלמה ברקוביץ
מלכה דובוב|מלכה מאנגעל
גיטל קורניצר|גיטל שפיצר
דבורה ריינא הומינר|דבורה ריינא הבלין
אברהם מאיר פישר|מאיר פישר
שמואל ליטווין|שמולי ליטווין
אברהם צויבל|אבי צוויבל
שלום דובער ויספיש|שלום דובער וייספיש
יהודה ליב סלונים|יהודה סלונים
הירשי מינקוביץ|הירש מינקוביץ
אבי רפופורט|אברהם רפופורט
נחמה דינה גולדשטיין|דיני אנטון
ברוך נפתלי וילהלם|נפתלי וילהלם
שלום מרגי|שלום דובער מרגי
רחל שימענוביץ|רחל סימונוביץ
משוקא מינקוביץ|מושקא מינקוביץ
דובער אייזנמן|דובי אייזנמן
אסתר דבוסקין|אסתר טייטלבוים
שלום לאופר|שלום דובער לאופר
חיים לייב פושניץ|לייבל פושניץ""".split('\n')}
a_=lambda i:W[i].b
no=lambda i,w:any(P[i]['n'][1]==a and (P[w]['n'][1] or ' ').startswith(b) for a,b in NOT)
nm=lambda i:(P[i]['n'][0] or '?') if i>=0 else '.'
def lam(i,j,pl):
    s=min((G[i][1],G[j][1]),key=len); return SZ[G[i][0]]*pg(s)*(min(PC[v] for v in pl)/PT if pl else 1)
if __name__=='__main__':
    # couples
    C=collections.defaultdict(list)
    for i in men:
        for w in P[i].get('s',[]):
            if G[w][1]: C[G[i][0]].append((i,w))
    cand=[]
    for s,L in C.items():
        for a in range(len(L)):
            for b in range(a+1,len(L)):
                (i,w),(j,v)=L[a],L[b]
                if i==j or not ok(G[i][1],G[j][1]) or not ok(G[w][1],G[v][1]) or no(i,w) or no(j,v): continue
                m1,m2=P[w].get('m'),P[v].get('m'); same=bool(m1 and m2 and nz(m1[1])==nz(m2[1]))
                if m1 and m2 and not same: continue
                x,y=age(i),age(j)
                if x and y and abs(x-y)>25: continue
                l=SZ[s]*pg(min((G[i][1],G[j][1]),key=len))*pg(min((G[w][1],G[v][1]),key=len),1)*(.02 if same else 1); pl=PL[i]&PL[j]
                if pl: l*=min(PC[z] for z in pl)/PT
                cand.append((l,i,j,'a couple',f'{nm(w)} / {nm(v)}'))
    # a man, in the same town
    by=collections.defaultdict(list)
    for i in men: by[G[i][0]].append(i)
    for s,L in by.items():
        for a in range(len(L)):
            for b in range(a+1,len(L)):
                i,j=L[a],L[b]
                if not ok(G[i][1],G[j][1]): continue
                pl=PL[i]&PL[j]
                if not pl: continue
                x,y=age(i),age(j)
                if x and y and abs(x-y)>22: continue
                if P[i].get('p') and P[j].get('p') and P[i]['p'][0]>=0 and P[i]['p'][0]==P[j]['p'][0]: continue
                cand.append((lam(i,j,pl),i,j,'a man','/'.join(sorted(pl)[:2])))
    cand.sort(); LIM=.05; left=[]; amb=collections.defaultdict(set)
    for l,i,j,k,t in cand:
        if l<=LIM and good(i,j): amb[i].add(j); amb[j].add(i)
    done=[]
    for a,b in YES:
        L=[i for i in range(len(P)) if re.fullmatch(a,P[i]['n'][0]) and any(re.match(b,P[w]['n'][0]) for w in P[i].get('s',[]))]
        for j in L[1:]:
            q=against(L[0],j)
            if q and q not in('names',): print('BY HAND, LEFT',a,b,q)
            else: done.append((0,'by hand',nm(L[0]),nm(j),b,L[0],j)); join(L[0],j,'by hand')
    for l,i,j,k,t in cand:
        if T(i)==T(j): continue
        if not good(i,j): 
            if l<=LIM: left.append((round(l,3),'against: '+against(i,j),k,nm(i),nm(j),t,i,j))
            continue
        if l>LIM: left.append((round(l,3),'common',k,nm(i),nm(j),t)); continue
        # (who might be either of two who aren't one: neither)
        if any(z!=j and T(z)!=T(j) and not good(z,j,1) for z in amb[i]) or any(z!=i and T(z)!=T(i) and not good(z,i,1) for z in amb[j]): left.append((round(l,3),'either of two',k,nm(i),nm(j),t)); continue
        done.append((round(l,4),k,nm(i),nm(j),t,i,j)); join(i,j,k)
    # one father's two children by one name (one of them the map's or the posts'), or by names that agree and married into one family; and by hand
    from told import nick
    g3=lambda i:frozenset(z for z in(nick(w) for w in P[i]['n'][0].split()[:-(P[i].get('k',[1,1])[0] or 1)] or P[i]['n'][0].split()) if z)
    def fams(i):
        o=set()
        for w in {T(v) for v in P[i].get('s',[])}:
            q=W[w].p[0]
            if not P[i].get('x'): o|={P[w]['m'][1]} if P[w].get('m') else {P[q]['n'][1].split()[-1]} if q>=0 and P[q]['n'][1] else set()
            elif P[w]['n'][1]: o.add(P[w]['n'][1].split()[-1])
        return o
    def near(a,b): return any(NMS.skel(x)&NMS.skel(y) for x in a for y in b)
    for f in range(len(P)):
        if T(f)!=f or P[f].get('x') or IDS[f] in SPEC: continue
        ks=sorted(kd(f))
        for a in range(len(ks)):
            for b in range(a+1,len(ks)):
                u,v=T(ks[a]),T(ks[b]); q=tuple(sorted((P[u]['n'][1],P[v]['n'][1])))
                if u==v or bool(P[u].get('x'))!=bool(P[v].get('x')) or not W[u].g or not W[v].g or (P[f]['n'][1],) in APART: continue
                if W[u].a and W[v].a or a_(u) and a_(v) and abs(a_(u)-a_(v))>1 or W[u].p[1]>=0 and W[v].p[1]>=0 and T(W[u].p[1])!=T(W[v].p[1]) and dif(W[u].p[1],W[v].p[1]): continue
                x,y=fams(u),fams(v); one=P[u]['n'][1]==P[v]['n'][1]; hand=q in SIBS
                if hand or one and not(x and y and not near(x,y)) or x and y and near(x,y) and (ok(g3(u),g3(v)) or ok(G[u][1],G[v][1])): join(u,v,'one child twice')
                elif ok(g3(u),g3(v)) and (one or not(x and y)): left.append((0,'one father',nm(f),nm(u),nm(v),u,v))
    # one man's wife (one woman's husband) told of twice: "his wife Chana Etka" in his article, "and Chana" in his son's
    key2=lambda w:re.sub('[אהיוע]','',re.sub('[ז]','ס',w))
    for i in range(len(P)):
        s=sorted({T(w) for w in P[i].get('s',[])})
        for a in range(len(s)):
            for b in range(a+1,len(s)):
                u,v=T(s[a]),T(s[b])
                if u==v or IDS[u] in SPEC or IDS[v] in SPEC or W[u].a and W[v].a or X[IDS[i]].get('line') or not W[u].g or not W[v].g: continue
                x,y=P[u]['n'][1].split()[:-1] or P[u]['n'][1].split(),P[v]['n'][1].split()[:-1] or P[v]['n'][1].split(); m=lambda z:nz(P[z]['m'][1]) if P[z].get('m') else ''
                if m(u) and m(v) and m(u)!=m(v) and not any(P[i]['n'][1]==h for h,_,_ in HERS) or (P[i]['n'][1],) in APART: continue
                if any(P[i]['n'][1]==h and (x[0].startswith(p) and y[0].startswith(q) or x[0].startswith(q) and y[0].startswith(p)) for h,p,q in HERS) or ok(frozenset(x),frozenset(y)) or not dif(u,v) or m(u) and m(u)==m(v) and (set(map(key2,x))&set(map(key2,y)) or {z[:2] for z in x}&{z[:2] for z in y}): join(u,v,'one wife twice')
    json.dump(OUT,open(S+'same.json','w'))
    print('chance of one wrong among them, summed:',round(sum(z[0] for z in done),2)); print(len(OUT),{k:len(v) for k,v in WHY.items()},collections.Counter(z[1] for z in left))
    for z in done: print('JOINED',*z)
    for k in('his parent','their child','one child twice','one wife twice'): [print(k.upper(),nm(i),P[i]['n'][1],'|',nm(j),P[j]['n'][1]) for i,j in WHY.get(k,[])]
    for z in left: print('LEFT',*z)
