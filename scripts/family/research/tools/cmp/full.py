# every person of OLD: who he is in NEW (by article, listing, then by spreading over the family), and what he lost
import json,sys,collections,re
D='/tmp/claude-0/s/934799549803/scratchpad/cmp/'
def load(f):
    d=json.load(open(f)); p=d['p']; k=collections.defaultdict(list)
    for i,x in enumerate(p):
        for q in x.get('p') or []:
            if q>=0: k[q].append(i)
    return p,k
A,KA=load(sys.argv[1]); B,KB=load(sys.argv[2])
n=lambda P,i:P[i]['n'][0] or P[i]['n'][1]
nz=lambda t:re.sub(r'[^a-zא-ת]','',t.lower())
def nms(P,i): return {nz(z) for z in P[i]['n'] if z}
first=lambda P,i:{nz(z.split()[0]) for z in P[i]['n'] if z.strip()}
m={}
ia=collections.defaultdict(list); 
for j,x in enumerate(B):
    if x.get('a'): ia[x['a']].append(j)
for i,x in enumerate(A):
    if x.get('a') and len(ia.get(x['a'],[]))==1: m[i]=ia[x['a']][0]
ib=collections.defaultdict(list)
for j,x in enumerate(B):
    for c in x.get('c') or []:
        for z in nms(B,j): ib[c[0] if isinstance(c,list) else c,z].append(j)
for i,x in enumerate(A):
    if i in m: continue
    s={j for c in x.get('c') or [] for z in nms(A,i) for j in ib.get((c[0] if isinstance(c,list) else c,z),[])}
    if len(s)==1: m[i]=s.pop()
# spread: spouse, child, parent by name
def near(P,K,i): 
    x=P[i]; 
    for r,L in(('s',x.get('s') or []),('p',[q for q in x.get('p') or [] if q>=0]),('k',K.get(i,[]))):
        for j in L: yield r,j
q=list(m); 
while q:
    i=q.pop(); j=m[i]
    for r,a in near(A,KA,i):
        if a in m: continue
        c=[b for s,b in near(B,KB,j) if s==r and bool(A[a].get('x'))==bool(B[b].get('x'))]
        h=[b for b in c if nms(A,a)&nms(B,b)] or [b for b in c if first(A,a)&first(B,b)]
        if not h and r in 'sp' and len(c)==1 and sum(1 for s,z in near(A,KA,i) if s==r and bool(A[z].get('x'))==bool(A[a].get('x')))==1: h=c
        if len(h)!=1 and r!='p':   # (nameless, or two of a name: by the spouse, the children)
            sa=[nms(A,z)|first(A,z) for z in A[a].get('s') or []]; ka={w for z in KA.get(a,[]) for w in first(A,z)}
            g=[b for b in (h or c) if any(x_&(nms(B,z)|first(B,z)) for x_ in sa for z in B[b].get('s') or []) or ka&{w for z in KB.get(b,[]) for w in first(B,z)}]
            if len(set(g))==1: h=g
        h=list(dict.fromkeys(h))
        if len(h)==1: m[a]=h[0]; q.append(a)
# the rest: one by that name in both
ca=collections.Counter(z for i in range(len(A)) for z in [nz(A[i]['n'][0])]); cb=collections.defaultdict(list)
for j in range(len(B)): cb[nz(B[j]['n'][0])].append(j)
for i in range(len(A)):
    z=nz(A[i]['n'][0])
    if i not in m and z and ca[z]==1 and len(cb[z])==1: m[i]=cb[z][0]
def show(P,K,i):
    x=P[i]; pp=[q for q in x.get('p') or [] if q>=0]
    return f"#{i} {n(P,i)}"+(f" [{x['a']}]" if x.get('a') else '')+(' '+','.join(str(c[0] if isinstance(c,list) else c) for c in (x.get('c') or [])[:3]))+(f" < {' & '.join(n(P,q) for q in pp)}" if pp else '')+(f" = {', '.join(n(P,q) for q in x.get('s') or [])}" if x.get('s') else '')
gone=[i for i in range(len(A)) if i not in m]; print('people',len(A),len(B),'not found',len(gone))
out=collections.defaultdict(list)
for i,j in m.items():
    pa=[q for q in A[i].get('p') or [] if q>=0]; pb=[q for q in B[j].get('p') or [] if q>=0]
    if pa and not pb: out['LOST PARENTS'].append(i)
    else:
        for q in pa:
            if q in m and m[q] not in pb and bool(A[q].get('x')) in [bool(B[z].get('x')) for z in pb]: out['OTHER PARENT'].append(i); break
            if q in m and m[q] not in pb and not any(bool(A[q].get('x'))==bool(B[z].get('x')) for z in pb): out['LOST ONE PARENT'].append(i); break
    for q in A[i].get('s') or []:
        if q in m and m[q] not in (B[j].get('s') or []): out['OTHER SPOUSE'].append(i); break
v=collections.defaultdict(list)
for i,j in m.items(): v[j].append(i)
json.dump({'m':{str(k):z for k,z in m.items()},'gone':gone,'out':out,'join':{str(j):l for j,l in v.items() if len(l)>1}},open(sys.argv[3],'w'))
for k,l in out.items(): print(k,len(l))
print('two made one',sum(1 for l in v.values() if len(l)>1))
for k in('LOST PARENTS','OTHER PARENT','LOST ONE PARENT','OTHER SPOUSE'):
    print('\n==',k)
    for i in out[k]: print(' ',show(A,KA,i),'\n      ->',show(B,KB,m[i]))
print('\n== GONE')
for i in gone: print(' ',show(A,KA,i))
