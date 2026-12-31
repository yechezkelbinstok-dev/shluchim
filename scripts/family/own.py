# after charts.py, before keep2.py: what the owner told of his own friends; and one child under two names (as his father's
# article has him, and as the map has him) made one.
import pickle,collections,json,re,os
from en import *
import en
X,up,fam,mi,SPEC=pickle.load(open(S+'tree2.pkl','rb')); MP=json.load(open(S+'match.json'))['mp']
def tp(i):
    while up[i]!=i: i=up[i]
    return i
W={m:i for i,x in enumerate(X) if up[i]==i for m in x['mp']}
A={x['art']:i for i,x in enumerate(X) if up[i]==i and x.get('art')}
KID=collections.defaultdict(set)
def kids():
    KID.clear()
    for i,x in enumerate(X):
        if up[i]==i and not x.get('gone'):
            for k in('pf','pm'):
                if x[k] is not None: KID[tp(x[k])].add(i)
kids()
def new(he,f,en='',b=None):
    X.append({'pf':None,'pm':None,'sp':set(),'f':f,'mp':[],'he':he,'art':None,'b':b,'d':None,'desc':''}); up.append(len(X)-1)
    if en: X[-1]['own']=en
    return len(X)-1
def join(i,j):
    # j is i: his places on the map, his wife, his children
    i,j=tp(i),tp(j)
    if i==j: return i
    a,b=X[i],X[j]; up[j]=i; a['mp']=a['mp']+[z for z in b['mp'] if z not in a['mp']]
    for k in('he','b','d','art','desc','own'):
        if not a.get(k) and b.get(k): a[k]=b[k]
    a['sp']|=b['sp']
    for k in('pf','pm'):
        if a[k] is None: a[k]=b[k]
    # (and the wife each came with: one, unless both are known by different names)
    s=sorted({tp(y) for y in a['sp']})
    if len(s)==2:
        u,v=sorted(s,key=lambda y:(not X[y].get('art'),not X[y]['mp'],not X[y].get('he')))
        if not (X[u].get('art') and X[v].get('art')) and not (X[u]['mp'] and X[v]['mp']) and (alike(u,v) or not toks(u) or not toks(v)) and (X[u]['pf'] is None or X[v]['pf'] is None or tp(X[u]['pf'])==tp(X[v]['pf'])): join(u,v)
    return i
# ---- one name, told two ways: Yudi for Yehuda, Mayer for מאיר
GR={}
for g in re.search(r'const CALLED = `(.*?)`',open(W0+'web/family.html').read() if (W0:='/home/user/shluchim/') else '',re.S)[1].split(';'):
    w=g.split(); [GR.setdefault(z,w[0]) for z in w]
GR.update({z:'freida' for z in 'freida freidy fraida fraidy fraidi freidi frida frieda freyda fradi'.split()})
for z in 'nechemia nochum yechiel yoel yechezkel chana chaya chava hinda shmaryahu shimon'.split(): GR[z]=z
GR.update(nachum='nochum',mayer='meir',meyer='meir',meir='meir',schneor='shneur',shneor='shneur',schneur='shneur',shneur='shneur',shaul='shaul',shauli='shaul')
bones=lambda w:re.sub(r'(?!^)[aeiouyhw]','',re.sub(r'(.)\1+',r'\1',re.sub('tz|ts','z',w).replace('sch','s').replace('sh','s').replace('ch','h').replace('kh','h').replace('ph','f').replace('ck','k')))
def key(w): w=re.sub(r"[^a-z]",'',w.lower()); return GR.get(w) or (bones(w) if len(w)>1 else '')
import functools
@functools.lru_cache(None)
def he1(w): e=eword(w); return e or translit(w)
def toks(i):
    x=X[i]
    if x['mp']: w=MP[x['mp'][0]]['k'].split(); return [key(z) for z in w[:-1] if key(z)]
    w=cl(re.sub(r"'''",' ',x.get('he') or '')).split(); w=[z for z in w if z not in('הלוי','הכהן','הרב','ר','רבי','מרת')]
    return [k for z in (w[:-1] if len(w)>1 and not (x['f'] and eword(w[-1])) else w) for k in [key(t) for t in he1(z).split()] if k]
def alike(u,v):
    a,b=set(toks(u)),set(toks(v)); return bool(a and b and (a<=b or b<=a))
def same(u,v):
    a,b=X[u],X[v]
    if a['f']!=b['f'] or a.get('art') and b.get('art') or a['mp'] and b['mp'] or not alike(u,v): return False
    if a.get('b') and b.get('b') and abs(a['b']-b['b'])>1 or a.get('d') and b.get('d') and abs(a['d']-b['d'])>1: return False
    s,t=[{tp(y) for y in x['sp'] if toks(tp(y))} for x in(a,b)]
    return not s or not t or any(p==q or alike(p,q) for p in s for q in t)
# (two of them in his own article, line by line: two children)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'parse.py')).read().split('def name(')[0])
ART={}
def lines(p):
    if p not in ART:
        t=X[p].get('art'); r=res(t) if t else None
        ART[p]=[re.sub(r"\[\[(?:[^\]|]*\|)?|\]\]|'''",'',nq(l)) for l in open(idx[r]) if l.lstrip().startswith('*')] if r else []
    return ART[p]
def two(p,u,v):
    a,b=[re.sub(r"'''",'',nq(X[z].get('he') or '')) for z in(u,v)]; L=lines(p)
    x={n for n,l in enumerate(L) if a and a in l}; y={n for n,l in enumerate(L) if b and b in l}; return bool(x and y and (x-y) and (y-x))
NOT={('לוי יצחק אבלסקי','אייזיק גרשון'),('הניא וולוביק','ליבי חן'),('השופט יוסף אלון','יוסף אפשטיין'),('שמריהו שמואל מייזליש','שמואל חיטריק'),('יצחק חי לדיוב','חייא לדיוב'),('דוד ברוך לידר','דובי לידר'),('רחל','רחל פוזנר'),('יצחק אייזיק זלמנוב','לוי יצחק זלמנוב'),('פנחס בער שניאורסון','דובער שניאורסון')}
log=[]; no=[]
# (an uncle and a grandfather in a list of sons)
for i,x in enumerate(X):
    if up[i]==i and re.match(r"(?:דודו|סבו|חמיו) (?:הרב|ר'|רבי) ",x.get('he') or '') and not x['mp'] and not x.get('art'): x['gone']=1
for rnd in range(2):
    n=0
    for p in list(KID):
        if up[p]!=p: continue
        ks=sorted(k for k in KID[p] if up[k]==k); pairs=[(u,v) for a,u in enumerate(ks) for v in ks[a+1:] if same(u,v)]
        c=collections.Counter(z for q in pairs for z in q)
        for u,v in pairs:
            # (only where neither is like another brother or sister as well, unless the names are the same)
            if (c[u]>1 or c[v]>1) and set(toks(u))!=set(toks(v)): continue
            if tp(u)==tp(v): continue
            q={re.sub(r'\s*[\[*].*','',X[z].get('he') or '') for z in(u,v)}
            if any(set(z)==q for z in NOT) or any('בכורו' in (z or '') for z in q): continue
            if set(toks(u))!=set(toks(v)) and not X[u]['mp'] and not X[v]['mp'] and (two(p,u,v) or not lines(p)): no.append((X[p].get('he'),X[u].get('he'),X[v].get('he'))); continue
            if X[v].get('art') or X[v]['mp'] and not X[u].get('art') or not X[u].get('art') and not X[u]['mp'] and len(X[v].get('he') or '')>len(X[u].get('he') or ''): u,v=v,u
            nm=lambda i:(X[i].get('he') or '')+(' ['+MP[X[i]['mp'][0]]['k']+']' if X[i]['mp'] else '')+(' *' if X[i].get('art') else '')
            log.append(f"{X[p].get('he')} | {nm(u)} = {nm(v)} | {[nm(tp(s)) for s in X[u]['sp']]} {[nm(tp(s)) for s in X[v]['sp']]}"); join(u,v); n+=1
    kids()
    if not n: break
# (one man, though the lines spell it apart)
for f,a,b in(('נחמן הולצברג','גבריאל','וכלתו הרב גבריאל'),('יצחק אבינו','יעקב','יעקב'),('מיכאל יהודה אריה לייב כהן','אהרן','אהרון')):
    for p in [p for p in list(KID) if up[p]==p and X[p].get('he')==f]:
        ks=sorted((k for k in KID[p] if up[k]==k and re.sub(r'^וכלתו הרב ','',X[k].get('he') or '').startswith(re.sub(r'^וכלתו הרב ','',b)) or up[k]==k and (X[k].get('he') or '').startswith(a)),key=lambda k:not X[k].get('art'))
        for k in ks[1:]:
            if not X[k].get('art'): X[k]['f']=X[ks[0]]['f']; join(ks[0],k)
kids()
print('one child under two names',len(log)); [print('  ',l) for l in log]; print('left as two',len(no),no)
# ---- the owner's own (Dec 31): Hershel Okonov's son Bentzion, his wife Nechama Dina, Gershon Zirkind's daughter, and their son
def kid(art,given): return next(k for k in KID[tp(A[art])] if (X[k].get('he') or '').startswith(given))
H='צבי הירש אוקינוב'
bz=kid(H,'בן ציון'); X[bz]['own']=('Bentzion Okunov','בן ציון אוקינוב')
nd=new('נחמה דינה אוקינוב',1,('Nechama Dina Okunov','נחמה דינה אוקינוב')); X[nd]['pf']=kid('אליעזר צבי זאב צירקינד','גרשון'); X[bz]['sp'].add(nd); X[nd]['sp'].add(bz)
fr=new('הדבר הכי ישר מאז הלחם הפרוס',0,('The straightest thing since sliced bread','הדבר הכי ישר מאז הלחם הפרוס'),5766); X[fr].update(pf=bz,pm=nd,whole=1)
# (Dec 31) Boruch Sholom Schwei, son of Aharon Yaakov: his wife
bs=kid('אהרן יעקב שוויי','ברוך שלום'); if_=new('איטא פייגא שוויי',1,('Ita Feiga Schwei','איטא פייגא שוויי')); X[if_]['née']='רויטבלט'; X[bs]['sp'].add(if_); X[if_]['sp'].add(bs)
# (Dec 31) Binyomin Levin's daughter, Shlomo Lifshitz's wife
for i,x in enumerate(X):
    if up[i]==i and x['f'] and not x.get('he') and any((X[tp(y)].get('he') or '')=='שלמה ליפשיץ' for y in x['sp']) and x['pf'] is not None and (X[tp(x['pf'])].get('he') or '').startswith('בנימין לוין'): x['own']=('Chaya Leah Lifshitz','חיה לאה ליפשיץ'); x['he']='חיה לאה ליפשיץ'; print('Chaya Leah Lifshitz')
# (his brothers and brother-in-law as his article names them are those of F.R.E.E. of Brighton Beach on the map)
w=lambda k,l:next(i for m,i in W.items() if MP[m]['k']==k and l in MP[m]['ls'])
join(kid(H,'אברהם'),w('Avremel Okonov','609491')); join(kid(H,'דוד'),w('Dovid Okonov','273334'))
g=next(s for k in KID[tp(A[H])] for s in X[k]['sp'] if (X[s].get('he') or '').startswith('אלחנן')); join(g,w('Choni Goldman','273334'))
pickle.dump((X,up,fam,mi,SPEC),open(S+'tree2.pkl','wb'))
