import json,collections
O=json.load(open('/tmp/claude-0/s/934799549803/scratchpad/mz/final.json'))['p']; N=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
def sigs(P):
    k=collections.defaultdict(list)
    for i,x in enumerate(P):
        for q in x.get('p') or []:
            if q is not None and q>=0: k[q].append(i)
    a=lambda q:tuple(P[q]['n']) if q is not None and q>=0 else ()
    def s1(i): x=P[i]; return (tuple(x['n']),x.get('b'),tuple(a(q) for q in (x.get('p') or [-1,-1])),tuple(sorted(a(s) for s in x.get('s',[]))),tuple(sorted(a(c) for c in k[i])),tuple(str(c[0]) for c in x.get('c',[])))
    def s2(i): x=P[i]; return (tuple(x['n']),x.get('b'),a((x.get('p') or [-1])[0]),str(x.get('m')),tuple(str(c[0]) for c in x.get('c',[])))
    def s3(i): x=P[i]; return (tuple(x['n']),x.get('b'),tuple(sorted(a(c) for c in k[i])))
    def s4(i): x=P[i]; return (tuple(x['n']),tuple(sorted(a(s) for s in x.get('s',[]))))
    return [s1,s2,s3,s4]
A,B=sigs(O),sigs(N); M={}
for f,g in zip(A,B):
    b=collections.defaultdict(list); o=collections.defaultdict(list)
    for i in range(len(N)): b[g(i)].append(i)
    for i in range(len(O)): o[f(i)].append(i)
    for s,l in o.items():
        if len(l)==1 and len(b.get(s,[]))==1 and l[0] not in M: M[l[0]]=b[s][0]
json.dump(M,open('/tmp/claude-0/s/934799549803/scratchpad/yz/o2n.json','w')); print(len(M),'of',len(O))
