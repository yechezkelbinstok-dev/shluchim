#!/usr/bin/env python3
"""The year each couple got engaged (p.w, a Jewish year, on both), for the figure shown where there's no photo: a boy, a bochur, a young
man, a man, an older one (owner, Jan 1: "maybe you have one for different tiers of age, like younger, older also"). From the l'chaims
and the mazal tov lists (data/lchaims.json, data/mazal.json); a couple known only from a baby's notice gets the year of the first one.
It isn't shown anywhere. Run last, over web/data/family.json (run.sh)."""
import json,os,collections,sys
from same import gk,sk,sur,ok
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../'); F=sys.argv[1] if len(sys.argv)>1 else R+'web/data/family.json'
raw=open(F,encoding='utf8').read(); D=json.loads(raw); P=D['p']
E=[(e,0) for e in json.load(open(R+'data/lchaims.json'))]; M=json.load(open(R+'data/mazal.json')); E+=[(e,0) for e in M['e']]+[(e,1) for e in M['b']]
last=lambda s:s.split('-')[-1].strip()
def name(p):
    w=p['n'][0].split(); k=p.get('k',[1,1])[0]; k=min(k,len(w)-1) if len(w)>1 else 0
    return ' '.join(w[:len(w)-k]),' '.join(w[len(w)-k:]) if k else ''
BY=collections.defaultdict(list)
for i,p in enumerate(P):
    if p.get('x') or not p['n'][0]: continue
    g,f=name(p)
    if not f or not gk(g): continue
    for j in p.get('s') or []:
        q=P[j]
        if not q['n'][0]: continue
        h=name(q)[0]; n=(q.get('m') or [''])[0]
        if not n and q.get('p') and q['p'][0]>=0: n=name(P[q['p'][0]])[1]
        if n and gk(h): BY[sk(last(f.split()[-1])),sk(last(n.split()[-1]))].append((i,j,gk(g),f.split()[-1],gk(h),n.split()[-1]))
W={}; B={}; c=collections.Counter()
for e,baby in E:
    (g,f),(h,n)=e['g'][:2],e['k'][:2]; y,m,d=map(int,e['d'].split('-')); y+=3760+((m,d)>=(9,20))
    for a,b in((e['g'],e['k']),(e['k'],e['g'])):   # (some are written the other way around)
        if not a[1].split() or not b[1].split(): continue
        A,Z=a[1].split()[-1],b[1].split()[-1]; l=[z for z in BY.get((sk(last(A)),sk(last(Z))),[]) if sur(z[3],A) and sur(z[5],Z) and ok(z[2],gk(a[0])) and ok(z[4],gk(b[0]))]
        if len(l)>1: l=[z for z in l if z[2]==gk(a[0]) and z[4]==gk(b[0])]
        if len(l)==1:
            k=l[0][:2]; T=B if baby else W; T[k]=min(T.get(k,9999),y); c['baby' if baby else 'engaged']+=1; break
        if len(l)>1: c['more than one']+=1; break
# The teshura booklets (data/teshuros-weddings.json): each is named for the chosson's family, the
# kallah's family by birth and the year, which is the same key the couples above are held by. There
# are no given names in a booklet's name, so one counts only where those two families meet in a
# single couple on the whole tree.
TSH=json.load(open(R+'data/teshuros-weddings.json'))['w']
for his,hers,y,f in TSH:
    l=BY.get((sk(last(his)),sk(last(hers))),[])
    if len(l)!=1: c['teshura: not one couple' if l else 'teshura: nobody']+=1; continue
    k=l[0][:2]
    if k in W and W[k]!=y: c['teshura: another year already']+=1; continue
    if k in W: c['teshura: the year we had']+=1; continue
    W[k]=y; c['teshura']+=1
for p in P: p.pop('w',None)
for k in {**B,**W}:
    y=W.get(k) or B[k]-1
    if k in W and k in B and B[k]<W[k]: c['a baby before']+=1; y=B[k]-1
    for z in k: P[z]['w']=max(y,P[z].get('w',0))
open(F,'w',encoding='utf8').write(json.dumps(D,ensure_ascii=False,separators=(',',':'))+('\n' if raw.endswith('\n') else ''))
print('couples with a year',len({**B,**W}),'people',sum(1 for p in P if p.get('w')),dict(c))
