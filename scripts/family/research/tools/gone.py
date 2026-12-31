import json,collections,re,sys
A=json.load(open(sys.argv[1]))['p']; B=json.load(open(sys.argv[2]))['p']; J=json.load(open(sys.argv[3])); m={int(k):v for k,v in J['m'].items()}; gone=J['gone']
def K(P):
    k=collections.defaultdict(list)
    for i,x in enumerate(P):
        for q in x.get('p') or []:
            if q>=0: k[q].append(i)
    return k
KA,KB=K(A),K(B); n=lambda P,i:P[i]['n'][0] or '('+P[i]['n'][1]+')'
sk=lambda w: re.sub(r'(.)\1',r'\1',re.sub(r'[aeiouyh\W]','',w.lower().replace('sh','s').replace('ck','k').replace('ph','f').replace('tz','z')))
nn=collections.Counter(x['n'][1] for x in B); G=set(gone); ok=0
for i in gone:
    x=A[i]; how=None
    ps=[m.get(q) for q in x.get('p') or [] if q>=0]; ps=[q for q in ps if q is not None]
    for q in ps:
        for k in KB[q]:
            if any(sk((n(A,s).split() or [''])[-1])==sk((n(B,t).split() or ['?'])[-1]) for s in x.get('s') or [] for t in B[k].get('s') or []) or x['n'][1] and x['n'][1].split()[0]==(B[k]['n'][1].split() or ['?'])[0]: how=(k,n(B,k),[n(B,t) for t in B[k].get('s') or []])
    if not how:
        for s in x.get('s') or []:
            t=m.get(s)
            if t is not None and B[t].get('s'): how=('sp',t,n(B,t),[n(B,u) for u in B[t]['s']])
            elif s in G and A[s].get('p'): how='with spouse'
    if how: ok+=1; continue
    print(i,n(A,i),x['n'][1],x.get('c'),'<',[n(A,q) for q in x.get('p') or [] if q>=0],'=',[n(A,q) for q in x.get('s') or []],'kids',[n(A,q) for q in KA[i]][:4],'| same name now',nn[x['n'][1]])
print('accounted',ok,'of',len(gone))
