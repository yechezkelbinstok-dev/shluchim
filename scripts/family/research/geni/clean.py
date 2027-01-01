import re,yichus as Y
from yichus import *
OLD={i:[q for q in p.get('p') or [] if q>=0] for i,p in enumerate(P)}
one={}
def find(h,lo,hi):
    return [g for g,q in W.items() if 'hg' in q and all(x in (q['hg']+' '+q['hf']+' '+q['g']+' '+q['f']) for x in h) and lo<=(q['d'] or 0)<=hi]
for g in find(['Judah','Loew'],1609,1609): one['g'+g]=1750
for g in find(['בצלאל','חיים'],1540,1560): one['g'+g]=33350
print('joined by hand',{k:(name(k),P[v]['n'][0]) for k,v in one.items()})
JUNK=re.compile(r'(?i)mtdna|y-?dna|haplo|^\W*$|^(unknown|\?|wife|mrs\.?|n\.?n\.?|private|father|mother)\b')
def junk(a):
    if not isinstance(a,str): return False
    q=W[a[1:]]; g=(q['g'] or '').strip(); return bool(JUNK.search(g)) and not q['hg'] or not(g or q['hg'])
def jy(n):
    b,d=years(n)
    if isinstance(n,str): b=b+3760 if b else None; d=d+3760 if d else None
    return b if b and b>1 else None,d if d and d>1 else None
def wrong(a,q):
    b,d=jy(a); pb,pd=jy(q); f=W[q[1:]]['x'] if isinstance(q,str) else P[q].get('x')
    return bool(b and pb and not(13<=b-pb<=(56 if f else 82)) or b and pd and b>pd+(0 if f else 1) or d and pb and d<pb)
FL=1450+3760
up2={i:list(l) for i,l in OLD.items()}; cut=collections.Counter()
for a,l in up.items():
    b=one.get(a,a)
    if up2.get(b): continue
    o=[]
    for q in l:
        q=one.get(q,q)
        if isinstance(a,int) and isinstance(q,int) and q in OLD.get(a,[]): o.append(q); continue
        y=jy(q); 
        if wrong(a,q): cut['impossible']+=1; continue
        if (y[1] or (y[0] or 9999)+60)<FL: cut['too old to trust']+=1; continue
        if junk(q): cut['no real name']+=1   # (kept as a nameless one only if the line goes on above)
        o.append(q)
    up2[b]=o
HOLE=re.compile(r'(?i)missing|generation|ancestor of|descendant|^(unknown|\?+|son of|possibly|maybe)\b|^\W*$')
def hole(a):   # a gap on the line, said so on Geni, or a man with no name at all
    if not isinstance(a,str): return False
    q=W[a[1:]]; g=(q['g'] or '').strip(); return bool(re.search(r'(?i)missing|generations?\b',g+' '+(q['f'] or ''))) or (not q['x'] and not q['hg'] and bool(HOLE.search(g)))
_D=collections.defaultdict(list)
for a,l in up2.items():
    for q in l: _D[q].append(a)
import functools; sys.setrecursionlimit(200000); _E={}
def est(a):   # (about when he was born, and over how many undated generations that was worked out)
    if a in _E: return _E[a]
    _E[a]=None; b,d=jy(a)
    if b: r=(b,0)
    elif d: r=(d-65,1)
    else:
        l=sorted(x for x in(est(k) for k in _D.get(a,[])) if x); 
        if l: best=min(l,key=lambda z:z[1]); r=(best[0]-(28 if (W[a[1:]]['x'] if isinstance(a,str) else P[a].get('x')) else 32),best[1]+1)
        else: r=None
    _E[a]=r; return r
for a in list(up2): est(a)
for a,l in list(up2.items()):
    o=[]
    for q in l:
        if isinstance(a,int) and isinstance(q,int) and q in OLD.get(a,[]): o.append(q); continue
        if hole(q) or hole(a): cut['a hole in the line']+=1; continue
        b,d=jy(q); e=_E.get(a)
        if (b or d) and e:
            g=e[0]-(b or d-65); t=e[1]+(0 if b else 1)
            if t and not(13-14*t<=g<=62+14*t) : cut['the years do not add up']+=1; continue
        o.append(q)
    up2[a]=o
def desc(u):
    D=collections.defaultdict(list)
    for a,l in u.items():
        for q in l: D[q].append(a)
    return D
def under2(D,a):
    s={a};q=[a]
    while q:
        for y in D.get(q.pop(),[]):
            if y not in s:s.add(y);q.append(y)
    return s
def comp(u):
    r={}
    def f(x):
        while r.setdefault(x,x)!=x: r[x]=r[r[x]]; x=r[x]
        return x
    for a,l in u.items():
        f(a)
        for q in l: r[f(a)]=f(q)
    c=collections.Counter(f(i) for i in range(len(P))); return c
def above(u,i):
    s={i};q=[i]
    while q:
        for y in u.get(q.pop(),[]):
            if y not in s:s.add(y);q.append(y)
    return s
if __name__=='__main__':
    print(dict(cut)); D0,D1=desc(OLD),desc(up2); ours=lambda s:sum(1 for x in s if isinstance(x,int))
    print('from the Maharal',ours(under2(D0,1750)),'->',ours(under2(D1,1750)))
    r=next(i for i,p in enumerate(P) if 'זי״ע' in p['n'][1])
    def kin(u,D):
        s=set()
        for a in above(u,r): 
            if jy(a)[0] is None or jy(a)[0]>5100: s|=under2(D,a)
        return ours(s)
    print('biggest group joined by blood lines',comp(OLD).most_common(4),comp(up2).most_common(4))
    new=set()
    for a in up2:
        if isinstance(a,str): new.add(a)
    used=set(); q=[i for i in range(len(P))]
    while q:
        for y in up2.get(q.pop(),[]):
            if y not in used: used.add(y); q.append(y)
    print('Geni ancestors used',sum(1 for a in used if isinstance(a,str)))
    want=[(a,ours(under2(D1,a))) for a in used if isinstance(a,str) and len([k for k in D1[a]])>1 and W[a[1:]]['x']==0]
    want.sort(key=lambda z:-z[1]); 
    for a,n in want[:60]: print(n,name(a)[:90],W[a[1:]]['b'],W[a[1:]]['d'])
