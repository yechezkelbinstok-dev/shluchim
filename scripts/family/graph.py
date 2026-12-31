import json,re,collections,sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from names import *
D=json.load(open(__import__('os').environ.get('FAM','/home/user/shluchim/work/family')+'/facts.json')); PP=D['people']
# --- people as nodes, joined with union-find
par=[]; N_=[]
def new(**k): N_.append({'he':'','art':None,'f':0,'desc':[],'src':set(),**k}); par.append(len(par)); return len(par)-1
def top(i):
    while par[i]!=i: par[i]=par[par[i]]; i=par[i]
    return i
art={}
SUR=collections.Counter()
def split(n):
    """name -> (first words, last word(s))"""
    n=cl(n); w=n.split()
    if len(w)<2: return n,''
    if len(w)>=3 and w[-2] in('שם','בן','אבו','בר','די','דה','משי','הלוי','הכהן'): return ' '.join(w[:-2]),' '.join(w[-2:]).replace('הלוי ','').replace('הכהן ','')
    return ' '.join(w[:-1]),w[-1]
def anode(t):
    if t not in art:
        p=PP.get(t) or {}; nm=re.sub(r'\s*\(.*?\)','',t)
        art[t]=new(he=nm,art=t,f=p.get('f',0),b=p.get('b'),d=p.get('d'),desc=[p.get('intro','')],fam=p.get('fam',[]),en=p.get('en'))
    return top(art[t])
for t in PP: anode(t)
log=collections.Counter(); conflicts=[]
pf={}; pm={}; sp=collections.defaultdict(set)   # father, mother, spouses
kids=collections.defaultdict(set)
def above(i,j):
    seen=set(); q=[top(i)]
    while q and len(seen)<80:
        x=q.pop()
        for d in(pf,pm):
            if x in d:
                y=top(d[x])
                if y==top(j): return True
                if y not in seen: seen.add(y); q.append(y)
    return False
def merge(a,b,why=''):
    a,b=top(a),top(b)
    if a==b: return a
    A,B=N_[a],N_[b]
    # (a grandson named for his grandfather isn't him)
    if above(a,b) or above(b,a): conflicts.append((why+' (forefather)',A['he'],B['he'])); return None
    if A.get('b') and B.get('b') and abs(A['b']-B['b'])>2: conflicts.append((why+' (years)',A['he'],B['he'])); return None
    if A['art'] and B['art']: conflicts.append((why,A['art'],B['art'])); return None
    if B['art'] or (not A['art'] and len(B['he'])>len(A['he'])): a,b,A,B=b,a,B,A
    par[b]=a
    A['fw']=A.get('fw',[])+[x for x in B.get('fw',[]) if x not in A.get('fw',[])]
    A['desc']+=B['desc']; A['src']|=B['src']; A['f']=A['f'] or B['f']
    A.setdefault('alt',set()).update({B['he']}|B.get('alt',set()))
    for d in (pf,pm):
        if b in d:
            x=d.pop(b); 
            if a in d: merge(d[a],x,'parents of '+A['he'])
            else: d[a]=x
    for s in sp.pop(b,()): sp[a].add(s)
    log['merged']+=1
    return a
def first(i): return split(N_[top(i)]['he'])[0] if ' ' in cl(N_[top(i)]['he']) else N_[top(i)]['he']
def same(a,b,sur=True):
    """may a and b be one person, as far as the names go (their family being the same)"""
    A,B=N_[top(a)],N_[top(b)]
    if A['art'] and B['art']: return top(a)==top(b)
    if bool(A['f'])!=bool(B['f']): return False
    if not A['he'] or not B['he']: return False
    return compat(toks(first(a)),toks(first(b)))
def tnode(n,a,f,desc,src,sur=''):
    if a: i=anode(a); N_[i]['desc'].append(desc or ''); N_[i]['src'].add(src); return i
    if n and sur and len(cl(n).split())>=1 and not (skel(split(n)[1])&skel(sur)) and (len(cl(n).split())==1 or f): 
        pass
    return new(he=n,f=f,desc=[desc or ''],src={src},sur=sur)
sibs=[]; swrong=[]
own={}
for fc in D['facts']:
    if fc[1]=='fat': own.setdefault(fc[0],(fc[2],fc[3]))
def lastok(a,b):
    a,b=split(a)[1],split(b)[1]; return not a or not b or bool(skel(a)&skel(b)) or base(cl(a).split()[-1]) in N or base(cl(b).split()[-1]) in N
FN={}   # who each line of a list is (the lines under it are his)
def root(t):
    while t[0]=='#': t=D['facts'][int(t[1:])][0]
    return t
for ix,fc in enumerate(D['facts']):
    t,k,n,a,s,desc=fc[:6]; sa=fc[6] if len(fc)>6 else None; M=None
    if t[0]=='#':
        if int(t[1:]) not in FN: continue
        T=top(FN[int(t[1:])]); t=root(t); h=sorted({top(x) for x in sp.get(T,())})
        if N_[T]['f'] and len(h)==1: M,T=T,h[0]
        elif not N_[T]['f'] and len(h)==1: M=h[0]
        ta=N_[T]['art']
    else: T=anode(t); ta=t
    fem=N_[T]['f']; tsur=split(N_[T]['he'])[1]
    if a and a in(t,ta): continue
    if not cl(n): n=''
    if not n and not s and not sa: continue
    # (a man's own article says who his father is: another family's list that calls him a son is told of a grandson)
    if k=='son' and a and a in own and own[a][1]!=ta and not fem and not lastok(n,N_[T]['he']): swrong.append((t,n,own[a][0])); continue
    if k in('son','dau'):
        # (a son named without his last name, "בנו, משה - לוד": his father's)
        c=tnode(n,a,1 if k=='dau' else 0,desc,t)
        if k=='son' and n and not a and not (len(cl(n).split())>1 and skel(cl(n).split()[-1])&skel(tsur)) and tsur and not fem:
            w=cl(n).split()
            # last word a given name? then it's given names only
            if len(w)==1 or base(w[-1]) in N or len(w)>=2 and len(w)<=3 and base(w[-1]) in N: N_[c]['he']=n+' '+tsur; N_[c]['addsur']=1
        c=top(c); d=pm if fem else pf
        if c in d and top(d[c])!=T: merge(d[c],T,'father of '+N_[c]['he'])
        else: d[c]=T
        if M is not None and c not in pm and top(M)!=c: pm[c]=M
        FN[ix]=c
        if s or sa:
            if k=='dau': h=tnode(s,sa,0,desc,t); sp[c].add(h); sp[h].add(c)
            else: N_[c].setdefault('fil',[]).append((s,sa))
        kids[T].add(c); N_[top(c)].setdefault('fw',[]).append((t,k))
    elif k=='sil':
        h=tnode(n,a,0,desc,t); c=new(he='',f=1,src={t}); (pm if fem else pf)[c]=T; sp[c].add(h); sp[h].add(c); N_[c]['fw']=[(t,'sil')]; FN[ix]=h
    elif k=='fat':
        N_[T].setdefault('fw',[]).append((t,'fat'))
        F=tnode(n,a,0,'',t)
        if not a and len(cl(n).split())>=1 and not skel(cl(n).split()[-1])&skel(tsur) and (len(cl(n).split())==1 or base(cl(n).split()[-1]) in N) and not fem: N_[top(F)]['he']=n+' '+tsur; N_[top(F)]['addsur']=1
        if T in pf: merge(pf[T],F,'father of '+t)
        else: pf[T]=F
    elif k=='mot': N_[T].setdefault('mother',n)
    elif k=='fil':
        F=tnode(n,a,0,'',t); w=new(he=s or '',f=1-fem,src={t},fw=[(t,'fil')]); pf[w]=F; sp[w].add(T); sp[T].add(w)
    elif k in('bro','sis'):
        b=tnode(n,a,1 if k=='sis' else 0,desc,t); FN[ix]=b
        if k=='bro' and n and not a and tsur and not fem:
            w=cl(n).split()
            if len(w)==1 or base(w[-1]) in N: N_[b]['he']=n+' '+tsur; N_[b]['addsur']=1
        if s or sa:
            if k=='sis': h=tnode(s,sa,0,desc,t); sp[b].add(h); sp[h].add(b)
        sibs.append((T,b)); N_[b].setdefault('fw',[]).append((t,k))
    elif k=='wif': N_[T].setdefault('wife',[]).append(n)
# --- brothers: one father
for _ in range(3):
    for a,b in sibs:
        a,b=top(a),top(b)
        if a in pf and b in pf: merge(pf[a],pf[b],'father of brothers %s, %s'%(N_[a]['he'],N_[b]['he']))
        elif a in pf: pf[b]=pf[a]
        elif b in pf: pf[a]=pf[b]; N_[a].setdefault('fw',[]).append((N_[b]['art'] or sorted(N_[b]['src'])[0],'bro'))
        elif _==2: F=new(he='',f=0); pf[a]=pf[b]=F
# --- one child told of twice (the father's article and the brother's; a son-in-law and "daughter, wife of")
def children():
    k=collections.defaultdict(set)
    for d in(pf,pm):
        for c,F in d.items():
            if top(c)==c: k[top(F)].add(c)
    return k
for rnd in range(4):
    n0=log['merged']; K=children()
    for F,cs in K.items():
        cs=sorted({top(c) for c in cs}); 
        for i in range(len(cs)):
            for j in range(i+1,len(cs)):
                a,b=top(cs[i]),top(cs[j])
                if a==b: continue
                A,B=N_[a],N_[b]
                if bool(A['f'])!=bool(B['f']): continue
                if A['f']:
                    # daughters: by the husband; else by the same full name where at most one has a husband named
                    hs=[(x,y) for x in {top(x) for x in sp[a]} for y in {top(y) for y in sp[b]}]
                    ok=any(x==y or (same(x,y) and (skel(split(N_[x]['he'])[1])&skel(split(N_[y]['he'])[1]) or not split(N_[x]['he'])[1] or not split(N_[y]['he'])[1])) for x,y in hs)
                    if ok and A['he'] and B['he'] and not compat(toks(A['he'].split(' ')[0] if 0 else A['he']),toks(B['he'])): ok=ok and any(x==y for x,y in hs) and False
                    if not ok and not hs and A['src']!=B['src'] and A['he'] and [sorted(map(sorted,toks(A['he'])))]==[sorted(map(sorted,toks(B['he'])))]: ok=True
                    if ok:
                        for x,y in hs:
                            if top(x)!=top(y) and same(x,y): merge(x,y,'husband')
                        merge(a,b,'daughter')
                else:
                    if A['src']&B['src'] and not (A['art'] or B['art']): continue
                    if same(a,b) and not (A['art'] and B['art']): 
                        ta,tb=toks(first(a)),toks(first(b))
                        # (a short name only where one brother has it)
                        if len(ta)!=len(tb):
                            short=ta if len(ta)<len(tb) else tb
                            fits={top(c) for c in cs if not N_[top(c)]['f'] and compat(short,toks(first(c))) and len(toks(first(c)))>=len(short)}
                            if len(fits)>2: continue
                        merge(a,b,'son')
    if log['merged']==n0: break
# a father born after his child, or long before: not his father
for d in(pf,pm):
    for c in list(d):
        if top(c)!=c: continue
        x,y=N_[c].get('b'),N_[top(d[c])].get('b')
        if x and y and x!=5600 and y!=5600 and not 13<=x-y<=85: conflicts.append(('born',N_[c]['he'],N_[top(d[c])]['he'],x,y)); del d[c]
roots=[i for i in range(len(par)) if top(i)==i]
print('not sons:',swrong)
print(len(roots),'people;',log['merged'],'merged;',len(conflicts),'conflicts')
for c in conflicts[:60]: print('  ',c)
out=[]
rid={r:i for i,r in enumerate(roots)}
for r in roots:
    A=N_[r]; o={k:(sorted(v) if isinstance(v,set) else v) for k,v in A.items() if v and k not in('sur',)}
    if r in pf: o['pf']=rid[top(pf[r])]
    if r in pm: o['pm']=rid[top(pm[r])]
    o['sp']=sorted({rid[top(x)] for x in sp.get(r,())})
    out.append(o)
json.dump(out,open(__import__('os').environ.get('FAM','/home/user/shluchim/work/family')+'/graph.json','w'),ensure_ascii=False)
json.dump({ix:rid[top(c)] for ix,c in FN.items()},open(__import__('os').environ.get('FAM','/home/user/shluchim/work/family')+'/fn.json','w'))   # (who each line is, for cross.py)
# families, by blood and by marriage
def comps(marr):
    p=list(range(len(out)))
    def t(i):
        while p[i]!=i: p[i]=p[p[i]]; i=p[i]
        return i
    for i,o in enumerate(out):
        for x in [o.get('pf'),o.get('pm')]+(o['sp'] if marr else []):
            if x is not None: p[t(i)]=t(x)
    return collections.Counter(t(i) for i in range(len(out)))
for m in(0,1): c=comps(m); print('by marriage too' if m else 'by blood',c.most_common(12)and [v for _,v in c.most_common(12)],'families of 3+:',sum(v>=3 for v in c.values()))
