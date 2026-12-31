# brothers or sisters (one parent shared) whose wives/husbands look like one person
import re,json,collections
exec(open('kids2.py').read().split("def giv")[0])
def g(n): return [CAL.get(nz(x),nz(x)) for x in re.split(r'[\s\-]+',re.sub(r'\([^)]*\)','',n))[:-1] if nz(x)]
C=collections.defaultdict(set)
for i,p in enumerate(P):
    for q in p.get('p') or []:
        if q>=0: C[q].add(i)
seen=set()
for q,k in C.items():
    k=sorted(k)
    for a in range(len(k)):
        for b in range(a+1,len(k)):
            i,j=k[a],k[b]
            if (i,j) in seen or bool(P[i].get('x'))!=bool(P[j].get('x')): continue
            for s in P[i].get('s') or []:
                for t in P[j].get('s') or []:
                    if s==t: continue
                    x,y=g(P[s]['n'][0]),g(P[t]['n'][0])
                    if not x or not y: continue
                    m1,m2=(P[s].get('m') or [''])[0],(P[t].get('m') or [''])[0]
                    if set(x)&set(y) and (not m1 or not m2 or nz(m1)[:3]==nz(m2)[:3]):
                        # the brothers' names mustn't be plainly two names when nothing else says so
                        l1=nz(P[s]['n'][0].split()[-1]); l2=nz(P[t]['n'][0].split()[-1])
                        if P[i].get('x') and l1[:3]!=l2[:3]: continue
                        seen.add((i,j)); f=lambda i:f"#{i} {P[i]['n'][0]}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')+(' MAP' if P[i].get('c') else '')
                        print(P[q]['n'][0],'|',f(i),'+',f(s),'||',f(j),'+',f(t))
