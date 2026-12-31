"""What one build of the tree lost against another: python3 -s scripts/family/research/tools/compare.py OLDCOMMIT NEWCOMMIT (from the repo root).
People are matched by article or by name, and only where the name stands once in both: namesakes are NOT compared."""
import json,subprocess,collections,sys
L=lambda h:json.loads(subprocess.run(['git','show',h+':web/data/family.json'],capture_output=True).stdout)['p']
A,B=L(sys.argv[1]),L(sys.argv[2])
def idx(P):
    a,n=collections.defaultdict(list),collections.defaultdict(list)
    for i,x in enumerate(P):
        if x.get('a'): a[x['a']].append(i)
        n[(x['n'][1],x['n'][0])].append(i)
    return a,n
aa,an=idx(A);ba,bn=idx(B)
par=lambda P,i:[q for q in P[i].get('p') or [] if isinstance(q,int) and q>=0]
nm=lambda P,q:P[q]['n'][0] or P[q]['n'][1] or '?'
def kids(P):
    K=collections.Counter()
    for i in range(len(P)):
        for q in par(P,i): K[q]+=1
    return K
KA,KB=kids(A),kids(B)
print('articles gone',[k for k in aa if k not in ba][:20])
lost=[];kl=[];sl=[]
for src,dst in((aa,ba),(an,bn)):
    for k,v in src.items():
        w=dst.get(k,[])
        if len(v)!=1 or len(w)!=1: continue
        i,j=v[0],w[0]
        if par(A,i) and not par(B,j): lost.append((nm(A,i),[nm(A,q) for q in par(A,i)]))
        if KB[j]<KA[i]: kl.append((nm(A,i),KA[i],KB[j]))
        if A[i].get('s') and not B[j].get('s'): sl.append(nm(A,i))
u=lambda l:list(dict.fromkeys(map(str,l)))
for t,l in(('lost parents',lost),('fewer children',kl),('lost spouse',sl)): l=u(l); print('\n',t,len(l)); print('\n'.join(l[:60]))
bad=[i for i,x in enumerate(B) for q in list(x.get('s') or [])+par(B,i) if q>=len(B) or q==i]
print('bad links',len(bad),'| photos',sum(bool(x.get('f')) for x in A),sum(bool(x.get('f')) for x in B))
g=set(an)-set(bn); print("\nnames gone",len(g),"new",len(set(bn)-set(an))); print("\n".join(sorted("%s | %s | was: ben/bas %s"%(k[1],k[0],[nm(A,q) for q in par(A,an[k][0])]) for k in g)))
