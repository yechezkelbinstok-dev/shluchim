# wider: brothers/sisters under one parent, spouses with one maiden name (or one husband's family name) and a like first letter
import re,json,collections
exec(open('kids2.py').read().split("def giv")[0])
L=lambda i:nz(P[i]['n'][0].split()[-1]) if P[i]['n'][0].split() else ''
fst=lambda i:nz(P[i]['n'][0].split()[0]) if P[i]['n'][0].split() else ''
old={tuple(re.findall(r'#(\d+)',l)[k] for k in (0,2)) for l in open('sp2.txt') if len(re.findall(r'#(\d+)',l))>3}
C=collections.defaultdict(set)
for i,p in enumerate(P):
    for q in p.get('p') or []:
        if q>=0: C[q].add(i)
seen=set(); co=lambda s:re.sub(r'(.)\1','\\1',s.replace('ck','k').replace('tz','z').replace('ts','z').replace('w','v').replace('y','i'))
f=lambda i:f"#{i} {P[i]['n'][0] or '?'}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')+(' MAP' if P[i].get('c') else '')+(' ART' if P[i].get('a') else '')
for q,k in C.items():
    k=sorted(k)
    for a in range(len(k)):
        for b in range(a+1,len(k)):
            i,j=k[a],k[b]
            if (i,j) in seen or (str(i),str(j)) in old or bool(P[i].get('x'))!=bool(P[j].get('x')): continue
            for s in P[i].get('s') or []:
                for t in P[j].get('s') or []:
                    if s==t: continue
                    if P[i].get('x'):
                        # two sisters, husbands of one family name; one sister unnamed or a like name, and husbands not plainly two names
                        if co(L(s))[:4]==co(L(t))[:4] and L(s) and (not fst(i) or not fst(j) or fst(i)[:2]==fst(j)[:2] or fst(s)[:1]==fst(t)[:1]):
                            seen.add((i,j)); print('SIS',P[q]['n'][0],'|',f(i),'+',f(s),'||',f(j),'+',f(t))
                    else:
                        m1,m2=(P[s].get('m') or [''])[0],(P[t].get('m') or [''])[0]
                        if m1 and m2 and co(nz(m1))[:4]==co(nz(m2))[:4]:
                            seen.add((i,j)); print('BRO',P[q]['n'][0],'|',f(i),'+',f(s),'||',f(j),'+',f(t))
                        elif fst(i)[:2]==fst(j)[:2] and fst(s)[:2]==fst(t)[:2] and not(m1 and m2):
                            seen.add((i,j)); print('LIKE',P[q]['n'][0],'|',f(i),'+',f(s),'||',f(j),'+',f(t))
