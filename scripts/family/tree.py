import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from en import *
O=json.load(open(S+'graph2.json')); M=json.load(open(S+'match.json')); MP=M['mp']; g={int(k):v for k,v in M['res'].items()}
AP=json.load(open(S+'apply.json')); HAND_=1
def split(n):
    w=cl(n).split()
    if len(w)<2: return cl(n),''
    if len(w)>=3 and w[-2] in('שם','בן','אבו','בר','די','דה','משי','הלוי','הכהן'): return ' '.join(w[:-2]),' '.join(w[-2:]).replace('הלוי ','').replace('הכהן ','')
    return ' '.join(w[:-1]),w[-1]
at={c['id']:c for f in G for c in f['properties']['centers']}
key=lambda p:f"{(p.get('firstName') or '').strip()} {(p.get('lastName') or '').strip()}".strip()
def person(m,c): return next(p for p in at[c]['personnel'] if key(p)==m['k'])
def rec(m,f): return next((person(m,c)[f] for c in m['ls'] if person(m,c).get(f)),None)
# --- all the people: the graph's, then the map's
X=[]; up=[]
def new(**k): X.append({'pf':None,'pm':None,'sp':set(),'f':0,'mp':[],**k}); up.append(len(up)); return len(up)-1
def tp(i):
    while up[i]!=i: up[i]=up[up[i]]; i=up[i]
    return i
clashes=[]
def above(i,j):
    seen=set(); q=[tp(i)]
    while q and len(seen)<80:
        x=q.pop()
        for k in('pf','pm'):
            if X[x][k] is not None:
                y=tp(X[x][k])
                if y==tp(j): return True
                if y not in seen: seen.add(y); q.append(y)
    return False
def merge(i,j,why=''):
    i,j=tp(i),tp(j)
    if i==j: return i
    a,b=X[i],X[j]
    if above(i,j) or above(j,i) or a['mp'] and b['mp'] and not set(a['mp'])&set(b['mp']): clashes.append((why,a.get('he'),b.get('he'),[MP[x]['k'] for x in a['mp']+b['mp']])); return None
    if a.get('art') and b.get('art') or bool(a['f'])!=bool(b['f']) and (a.get('he') and b.get('he')): clashes.append((why,a.get('he'),b.get('he'),[MP[x]['k'] for x in a['mp']+b['mp']])); return None
    if b.get('art') or len(b.get('he') or '')>len(a.get('he') or '') and not a.get('art'): i,j,a,b=j,i,b,a
    up[j]=i; a['mp']=a['mp']+[x for x in b['mp'] if x not in a['mp']]
    for k in('he','en','b','d','art','desc'): 
        if not a.get(k) and b.get(k): a[k]=b[k]
    a['sp']|=b['sp']
    for k in('pf','pm'):
        if b[k] is not None:
            if a[k] is None: a[k]=b[k]
            else: merge(a[k],b[k],'parents of '+(a.get('he') or a.get('en') or '?'))
    return i
gi={}
for i,o in enumerate(O):
    if 'to' in o: continue
    gi[i]=new(gx=i,he=o.get('he',''),art=o.get('art'),f=1 if o.get('f') else 0,b=o.get('b'),d=o.get('d'),desc=(o.get('desc') or [''])[0][:200])
def G_(i):
    while 'to' in O[i]: i=O[i]['to']
    return gi[i]
for i,o in enumerate(O):
    if 'to' in o: continue
    x=X[gi[i]]
    for k in('pf','pm'):
        if o.get(k) is not None: x[k]=G_(o[k])
    x['sp']={G_(y) for y in o['sp']}
# the map's people
mi={}
def fnm(m): return toks(' '.join(HF.get(w,'') for w in m['k'].split()[:-1]))
row={r[0]:r[1] for r in AP['rows']}
for i,m in enumerate(MP):
    if i in g: mi[i]=G_(g[i][2]); X[tp(mi[i])]['mp'].append(i)
for i,m in enumerate(MP):
    if i in mi: continue
    if i in row: mi[i]=G_(row[i]); X[tp(mi[i])]['mp'].append(i); X[tp(mi[i])]['f']=1; continue
    h=mi.get(m['sp']) if m['sp'] is not None and m['fem'] and m['sp'] in g else None
    c=[]
    if h is not None:
        w=[tp(y) for y in X[tp(h)]['sp']]; my=fnm(m); c=[y for y in w if X[y].get('he') and not X[y]['mp'] and (compat(my,toks(X[y]['he'])) or compat(my,toks(split(X[y]['he'])[0])))]
    if len(set(c))==1: mi[i]=c[0]; X[c[0]]['mp'].append(i); X[c[0]]['f']=1
    else: mi[i]=new(f=1 if m['fem'] else 0,mp=[i])
for i,m in enumerate(MP):
    if m['sp'] is not None and m['sp'] in mi: a,b=tp(mi[i]),tp(mi[m['sp']]); X[a]['sp'].add(b); X[b]['sp'].add(a)
# fathers the map knows
D=json.load(open(W+'data/fathers.json'))['people']
who={(c,m['k']):i for i,m in enumerate(MP) for c in m['ls']}
byname={}; st=collections.Counter(); JN=[]
# the article each father was taken from: "his son" / "his daughter" = the father's own; else the father's or the man's own
AT={}
for i,o in enumerate(O):
    if 'to' not in o and o.get('art'): AT[o['art']]=gi[i]
SRC={}
for x in D:
    m=re.match(r'Chabadpedia, "(.*)" \(copy of [^)]*\)(?:[:;] (.*))?$',x['source'])
    if m:
        for c in x['centers']: SRC[(c,x['person'])]=(m.group(1),m.group(2) or '',x.get('fatherHe') or '')
def fnode(m,me):
    for c in m['ls']:
        t=SRC.get((c,m['k']))
        if not t or t[0] not in AT: continue
        n=tp(AT[t[0]]); ttl=re.sub(r"\s*\(.*$",'',t[0]); fh=re.sub(r"^((הרב|ר׳|ר'|רבי|ד״ר|המוהל)\s+)+",'',t[2])
        same=lambda a,b:bool(a and b) and split(a)[1]==split(b)[1] and compat(toks(split(a)[0]),toks(split(b)[0]))
        if t[1].startswith(('his son','his daughter')) and not t[1].startswith('his son-in-law'):
            if not X[n]['f']: return n
            h=[tp(y) for y in X[n]['sp']]; return h[0] if len(set(h))==1 else None
        if n!=tp(me) and not X[n]['f'] and split(ttl)[1]==split(fh)[1] and toks(split(ttl)[0])==toks(split(fh)[0]): return n
        kin=[n]+[tp(y) for y in X[n]['sp']]
        if t[1].startswith(('his son-in-law','his brother','his sister')): 
            if not t[1].startswith('his son-in-law'):
                q=X[n]['pf']; return tp(q) if q is not None else None
            return n if same(ttl,fh) else None
        for y in kin:
            q=X[y]['pf']
            if q is not None and same(X[tp(q)].get('he') or '',fh): return tp(q)
        if n!=tp(me) and same(ttl,fh): return n
    return None
for i,m in enumerate(MP):
    f=rec(m,'father')
    if not f: continue
    he=rec(m,'fatherHe') or ''; pa=rec(m,'parentsAt'); nm=re.sub(r"\s+of\s+.*$",'',FT.sub('',f)); hb=re.sub(r"^((הרב|ר׳|ר'|רבי|ד״ר|המוהל)\s+)+",'',he)
    hb=re.sub(r"\s+מ[א-ת].*$",'',hb) if ' of ' in f else hb
    me=X[tp(mi[i])]; j=None
    if pa in at:
        j=who.get((pa,nm))
        if j is None:
            c=[who[(pa,key(p))] for p in at[pa]['personnel'] if (pa,key(p)) in who and key(p).split()[-1]==nm.split()[-1] and not MP[who[(pa,key(p))]]['fem'] and compat(toks(' '.join(cl(hb).split()[:-1])),fnm(MP[who[(pa,key(p))]]))]
            j=c[0] if len(set(c))==1 else None
    if j==i: j=None
    F=me['pf']; F=tp(F) if F is not None else None
    J=fnode(m,mi[i])
    if J is not None and J!=tp(mi[i]) and not above(J,mi[i]):
        if F is None: me['pf']=F=J; st['by its article']+=1
        elif F!=J:
            r=merge(F,J,'article: father of '+m['k']); st['joined to its article' if r is not None else 'article clash']+=1
            me=X[tp(mi[i])]; F=tp(me['pf']) if me['pf'] is not None else None
    if j is not None:
        if F is None: me['pf']=mi[j]; st['father on the map']+=1
        elif F!=tp(mi[j]):
            JN.append((m['k'],at[m['ls'][0]]['city'],X[F].get('he'),X[F].get('art'),X[F].get('b'),(X[F].get('desc') or '')[:110],MP[j]['k'],[at[c]['city'] for c in MP[j]['ls']]))
            r=merge(F,mi[j],'father of '+m['k']); st['joined to the map' if r is not None else 'clash']+=1
    elif F is None:
        k=(nm.lower(),cl(hb),rec(m,'fatherPlace') or '')
        if len(nm.split())>=3 and k in byname: me['pf']=byname[k]; st['same name']+=1
        else:
            me['pf']=new(en=nm,he=hb.replace('׳',"'").replace('״','"'),desc=he); byname[k]=me['pf']; st['by name only']+=1
    else: st['known already']+=1
json.dump(JN,open(S+'jn.json','w'),ensure_ascii=False)
print(st); print(len(clashes),'clashes'); [print('  ',c) for c in clashes[:30]]
# one father, two nodes: children agreeing in name on the father, where one has the article
live=lambda:[i for i in range(len(X)) if tp(i)==i]
def norm():
    for i in live():
        x=X[i]
        for k in('pf','pm'):
            if x[k] is not None: x[k]=tp(x[k]); 
            if x[k]==i: x[k]=None
        x['sp']={tp(y) for y in x['sp']}-{i}
norm()
NOW=re.compile(r"^(רעייתו|זוגתו|אשתו|)$")
def wn(x): 
    h=cl(X[x].get('he') or ''); 
    if NOW.match(h): h=''
    t=[toks(h)] if h else []
    if len(h.split())>1: t.append(toks(split(h)[0]))
    for m in X[x]['mp']: t.append(fnm(MP[m]))
    return [y for y in t if y]
two0=0
for i in list(live()):
    if X[i]['f'] or len(X[i]['sp'])<2: continue
    w=sorted({tp(y) for y in X[i]['sp']},key=lambda y:-len(X[y]['mp']))
    for a in range(len(w)):
        for b in range(a+1,len(w)):
            A,B=tp(w[a]),tp(w[b])
            if A==B: continue
            na,nb=wn(A),wn(B); fa_=X[A]['pf']; fb_=X[B]['pf']
            fok=fa_ is None or fb_ is None or tp(fa_)==tp(fb_) or any(compat(toks(split(X[tp(fa_)].get('he') or '')[0]),toks(split(X[tp(fb_)].get('he') or '')[0])) for _ in [0])
            nok=(any(compat(x,y) for x in na for y in nb) if na and nb else len(w)==2 or fa_ is not None and fb_ is not None)
            if fok and nok:
                if merge(A,B,'wife of '+(X[i].get('he') or '')) is not None: two0+=1
print('wives told of twice, joined',two0); norm()
# the wife's children are her husband's, and the other way, where there's one of each
for i in live():
    x=X[i]
    if x['pf'] is None and x['pm'] is not None and len(X[x['pm']]['sp'])==1: x['pf']=next(iter(X[x['pm']]['sp']))
    if x['pm'] is None and x['pf'] is not None and len(X[x['pf']]['sp'])==1: x['pm']=next(iter(X[x['pf']]['sp']))
# what's kept: the map's people, those with an article, and whoever joins them (nobody's child who's only a name)
keep={i for i in live() if X[i]['mp'] or X[i].get('art')}
deg=collections.defaultdict(set)
for i in live():
    for y in [X[i]['pf'],X[i]['pm']]+list(X[i]['sp']):
        if y is not None: deg[i].add(y); deg[y].add(i)
alive=set(live()); q=[i for i in alive if i not in keep and len(deg[i])<=1]
par=lambda i:{x for x in (X[c][k] for c in deg[i] for k in('pf','pm')) if x==i}
while q:
    i=q.pop()
    if i not in alive: continue
    # a parent, by name, of someone kept stays: the top of a line
    if par(i) and (X[i].get('he') or X[i].get('en')): continue
    alive.discard(i)
    for y in deg.pop(i,()):
        deg[y].discard(i)
        if y in alive and y not in keep and len(deg[y])<=1: q.append(y)
# families of 3 or more only
u={i:i for i in alive}
def t(i):
    while u[i]!=i: u[i]=u[u[i]]; i=u[i]
    return i
for i in alive:
    for y in deg[i]:
        if y in alive: u[t(i)]=t(y)
cc=collections.defaultdict(list)
for i in alive: cc[t(i)].append(i)
fam=[c for c in cc.values() if len(c)>=3 and any(X[i]['mp'] for i in c)]
fam.sort(key=len,reverse=True)
mapin=lambda c:sum(1 for i in c if X[i]['mp'])
print(len(alive),'alive; families of 3+ with someone on the map:',len(fam),[(len(c),mapin(c)) for c in fam[:8]],'people',sum(map(len,fam)),'on the map in them',sum(map(mapin,fam)))
main=set(fam[0])
# checks: nobody his own forefather; a father older than his child
def anc(i):
    seen=set(); q=[i]
    while q:
        a=q.pop()
        for k in('pf','pm'):
            y=X[a][k]
            if y is not None:
                if y==i: return True
                if y not in seen: seen.add(y); q.append(y)
    return False
kept=[i for c in fam for i in c]
loop=[i for i in kept if anc(i)]; print('own forefather',len(loop),[(X[i].get('he') or X[i].get('en')) for i in loop][:20])
old=[(X[i].get('he'),X[i]['b'],k,X[X[i][k]].get('he'),X[X[i][k]]['b']) for i in kept for k in('pf','pm') if X[i][k] is not None and X[i].get('b') and X[X[i][k]].get('b') and not 14<=X[i]['b']-X[X[i][k]]['b']<=75]; print('years that don\'t fit',len(old)); [print('  ',x) for x in old[:40]]
post=[(X[i].get('he'),X[i]['b'],X[X[i]['pf']].get('he'),X[X[i]['pf']]['d']) for i in kept if X[i]['pf'] is not None and X[i].get('b') and X[X[i]['pf']].get('d') and X[i]['b']>X[X[i]['pf']]['d']+1]; print('born after the father died',post[:20])
two=[(X[i].get('he') or MP[X[i]['mp'][0]]['k'],[(X[y].get('he') or (MP[X[y]['mp'][0]]['k'] if X[y]['mp'] else '?')) for y in X[i]['sp']]) for i in kept if X[i]['mp'] and len(X[i]['sp'])>1]; print('more than one spouse',len(two),two[:25])
many=[(MP[a]['k'],MP[b]['k'],at[MP[a]['ls'][0]]['city'],at[MP[b]['ls'][0]]['city']) for i in kept if len(X[i]['mp'])>1 for a,b in [X[i]['mp'][:2]]]; print('one person, two on the map',len(many),many[:30])
import pickle; pickle.dump((X,up,fam,mi),open(S+'tree.pkl','wb'))
