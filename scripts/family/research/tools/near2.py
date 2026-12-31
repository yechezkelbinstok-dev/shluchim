# single people: a card against somebody without one, same first name, family names near but not the same, and the article's town or country fits; or a shared father/spouse name
import sys; sys.argv=['x']; exec(open('near.py').read().split("A=[(i,s)")[0])
PL=json.load(open('/home/user/shluchim/web/data/family.json')).get('pl')
def pla(i):
    l=P[i].get('l'); return ((PL[l][0] if isinstance(PL[l],list) else PL[l]) or '') if l is not None else ''
def towns_(i): return set(z.lower() for c in P[i].get('c') or [] for z in H.get(str(c[0]),['?'])[:1])
NF=lambda i:not any(q>=0 for q in P[i].get('p') or [])
A=[i for i,x in enumerate(P) if x.get('c') and GV[i] and NF(i)]
B=[j for j,x in enumerate(P) if not x.get('c') and GV[j] and pla(j)]
g=collections.defaultdict(list)
for j in B: g[ew(j)[:1]].append(j); g['h'+hw(j)[:1]].append(j)
out=[]
for i in A:
    t=towns_(i)
    for j in {*g[ew(i)[:1]],*g['h'+hw(i)[:1]]}:
        if bool(P[i].get('x'))!=bool(P[j].get('x')) or not any(ok(a,b) for a in GV[i] for b in GV[j]): continue
        l=pla(j).lower()
        if not any(l==z or l in z or z in l for z in t): continue
        r=sim(i,j)
        if r<.6: continue
        S1,S2=[s for s in P[i].get('s') or [] if GV[s]],[s for s in P[j].get('s') or [] if GV[s]]
        if S1 and S2 and not any(ok(a,b) for x in S1 for y in S2 for a in GV[x] for b in GV[y]): continue
        out.append((r,i,j))
for r,i,j in sorted(out,reverse=True):
    if sk(ew(i).title())==sk(ew(j).title()): continue
    print(f"{r:.2f} {d(i)} ={','.join(nm(s) for s in P[i].get('s') or [])} [{tn(i)}] || {d(j)} ={','.join(nm(s) for s in P[j].get('s') or [])} | {pla(j)}")
