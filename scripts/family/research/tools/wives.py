# wives whose card on the map stands alone, while the husband's wife stands next to him without a card
import json,re,collections
d=json.load(open('/home/user/shluchim/web/data/family.json')); P=d['p'];H=d['h']
kids=collections.defaultdict(list)
for i,p in enumerate(P):
    for q in p.get('p') or []:
        if q>=0: kids[q].append(i)
at=collections.defaultdict(list)
for i,p in enumerate(P):
    for c in p.get('c') or []: at[c[0]].append(i)
sk=lambda w: re.sub(r'[aeiouy]','',w.lower().replace('sh','s').replace('ch','h').replace('ck','k').replace('ph','f').replace('tz','z').replace('kh','h'))
sur=lambda p:p['n'][0].split()[-1] if p['n'][0].split() else ''
out=[]
for i,p in enumerate(P):
    if not p.get('c') or not p.get('x') and p.get('g')!='f': pass
    if not p.get('c') or p.get('s') or p.get('p') or kids[i]: continue
    for c in p['c']:
        for j in at[c[0]]:
            if j==i or not P[j].get('s') : continue
            if sk(sur(P[j]))!=sk(sur(p)): continue
            for w in P[j]['s']:
                if P[w].get('c') and any(x[0]==c[0] for x in P[w]['c']): continue
                a={sk(t) for t in p['n'][0].split()[:-1]}; b={sk(t) for t in P[w]['n'][0].split()[:-1]}
                ha=set(p['n'][1].split()[:-1]); hb=set(P[w]['n'][1].split()[:-1])
                k=(a&b) or (ha&hb) or {x for x in a for y in b if x and y and len(min(x,y,key=len))>1 and (x.startswith(y) or y.startswith(x))}
                out.append((bool(k),i,p['n'][0],j,P[j]['n'][0],w,P[w]['n'][0],H[c[0]][0],bool(P[w].get('c'))))
seen=set()
for o in sorted(out,key=lambda o:-o[0]):
    if (o[1],o[5]) in seen: continue
    seen.add((o[1],o[5])); print(*o,sep=' | ')
print(len(seen))
