import pickle,collections,json
from en import *
import en
from spell import *
X,up,fam,mi,SPEC=pickle.load(open(S+'tree2.pkl','rb')); MP=json.load(open(S+'match.json'))['mp']
def tp(i):
    while up[i]!=i: i=up[i]
    return i
FST={cl(h) for h in HF.values()}|{cl(w) for w in FIX}
ONES=[a for a,b in json.load(open(S+'ones.json'))]
FEMX=(set(ONES)-{w for w in ONES if w in xL})|set(FIRSTX)
def split(n,f=0):
    w=cl(n).split()
    if len(w)<2: return cl(n),''
    if len(w)>=3 and w[-2] in('שם','הר','בן','אבו','בר','די','דה','משי','הלוי','הכהן'): return ' '.join(w[:-2]),' '.join(w[-2:]).replace('הלוי ','').replace('הכהן ','')
    # (a second given name isn't a last name: Chaya Mushka, Yosef Yitzchok)
    if w[-1] in FST and w[-1] not in xL or f and w[-1] in FST|FEMX or w[-1] in FST and len(w)==2 and not cL.get(next(iter(xL.get(w[-1],{'':0})),''),0)>2: return ' '.join(w),''
    return ' '.join(w[:-1]),w[-1]
def ename(w,f=None):
    # one given name
    if w in SKIP: return '',True
    if f and w in FEMN: return FEMN[w],True
    if f is not None and not f and w in MALN: return MALN[w],True
    if w in FIRSTX: return FIRSTX[w],True
    e=efirst(w)
    if not e[1] and elname(w)[1]: return elname(w)
    return e
def elname(l):
    if not l: return '',True
    if l.startswith('הר '): return 'Har '+elast(l[3:])[0],True
    if l in LASTX: return LASTX[l],True
    if l in TOWN: return 'of '+TOWN[l],True
    if l in FIRSTX: return FIRSTX[l],True
    return elast(l)
NF={cl(k):v for k,v in NAMEFIX.items()}
for i,x in enumerate(X):
    if up[i]!=i or x['mp'] or not x.get('he') or i in SPEC: continue
    h=re.sub(r'\s+',' ',x['he'].replace("'''",' ')).strip(); x['he']=NF.get(cl(h),h); w=x['he'].split()
    while w and cl(w[-1]) in OFF: w.pop()
    h=' '.join(w); h=NF.get(cl(h),h); x['he']=re.sub(r"^חי'? ",'חיה ',h) if x['f'] else h
live=[i for i in range(len(X)) if up[i]==i and not X[i].get('gone')]
kids=collections.defaultdict(set)
for i in live:
    for k in('pf','pm'):
        if X[i][k] is not None: kids[tp(X[i][k])].add(i)
SP={i:{tp(y) for y in X[i]['sp']} for i in live}
blood=lambda i:bool(kids[i]) or X[i]['pf'] is not None or X[i]['pm'] is not None
adj={i:set(kids[i])|{tp(X[i][k]) for k in('pf','pm') if X[i][k] is not None}|SP[i] for i in live}
# (the owner, Dec 31: "all major chabad": a Gezhe tree, so also the Chassidim whom nothing joins to anybody on the map:
# everyone with an article under one of Chabadpedia's lists of Chassidim, shluchim, rabbonim, mashpi'im or talmidim)
import re as _r
LIST=_r.compile(r'^(חסידים (?:ב|מ)תקופת|חסידים ש|חסידי חב"ד|שלוחים|בוגרי (?:תומכי|ישיבת|תורת)|משפיעים|רבני (?:חב"ד|קהילות חב"ד)|מנהלי מוסדות חב"ד|עסקנים חב"דיים|סופרים חב"דיים|גבירים חב"דיים|ראשי ישיבות חב"ד|אישים בכפר חב"ד|אישים בקראון הייטס|אישים בנחלת הר חב"ד|אישים הטמונים בחלקת חב"ד)')
CB='/home/user/chabadpedia/'; CHAB=set()
for r in open(CB+'index.tsv',encoding='utf8'):
    r=r.rstrip('\n').split('\t')
    if r[1]=='0' and any(LIST.match(c.strip()) for c in _r.findall(r'\[\[(?:קטגוריה|Category):([^\]|]+)',open(CB+r[3],encoding='utf8').read())): CHAB.add(r[2])
seen={i for i in live if X[i]['mp'] and blood(i) or X[i].get('art') in CHAB and (blood(i) or SP[i])}; q=list(seen)
while q:
    for y in adj[q.pop()]:
        if y not in seen: seen.add(y); q.append(y)
named=lambda i:bool(X[i].get('he') or X[i].get('en') or X[i]['mp'])
def thin(i,K):
    # nothing hangs on him: no article, not on the map, no children, and his wife (her husband) no more than a name
    if X[i]['mp'] or X[i].get('art') or kids[i]&K: return False
    return all(not X[s]['mp'] and not X[s].get('art') and not kids[s]&K and X[s]['pf'] is None for s in SP[i]&K)
K=set(seen)
while True:
    d={i for i in K if thin(i,K)}
    if not d: break
    K-=d
# (a nameless one stays only as the link: a child's mother isn't needed, a husband's wife who has a father here is)
while True:
    d=set()
    for i in K:
        if named(i): continue
        if X[i]['f'] and X[i]['pf'] is not None and SP[i]&K: continue
        if not X[i]['f'] and kids[i]&K and SP[i]&K and all(X[s]['pf'] is not None for s in SP[i]&K): continue
        d.add(i)
    if not d: break
    K-=d
if __name__=='__main__':
    print(len(seen),len(K),'map',sum(1 for i in K if X[i]['mp']),'nameless',sum(1 for i in K if not named(i)))
    ex={}; c=collections.Counter(); cf=collections.Counter()
    for i in K:
        if X[i]['mp'] or not X[i].get('he') or i in SPEC: continue
        f,l=split(X[i]['he'],X[i]['f'])
        if l and not elname(l)[1]: c[l]+=1
        for w in f.split():
            if not ename(w,X[i]['f'])[1]: cf[w]+=1; ex[w]=X[i]['he']
    print(len(c),sum(c.values()),len(cf),sum(cf.values()))
    print('LAST',' '.join(a+(f':{b}' if b>1 else '') for a,b in c.most_common())); print('FIRST',' ;; '.join(a+(f':{b}' if b>1 else '')+' <'+ex[a]+'>' for a,b in cf.most_common()))
