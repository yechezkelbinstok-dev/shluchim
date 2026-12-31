# a person on a card and another, not on a card, of a like name whose own line (an article's, a l'chaim's) puts him in the card's town or country; and people with two husbands or wives of one name
import sys; sys.path.insert(0,'/home/user/shluchim/scripts/family')
from lchaim import *
PL=D_['pl'] if 'D_' in globals() else json.load(open('/home/user/shluchim/web/data/family.json')).get('pl')
tn=lambda i:[H.get(str(c[0]),['?','?'])[:2] for c in P[i].get('c') or []]
def pla(i):
    l=P[i].get('l'); return (PL[l][0] if isinstance(PL[l],list) else PL[l]) if l is not None else ''
def d(i): 
    ph=lambda k:(' < '+nm(par(k,0))) if par(k,0)>=0 else ''
    return f"#{i} {nm(i)}{ph(i)}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')+' = '+'/'.join(nm(s) for s in P[i].get('s') or [])
by=collections.defaultdict(list)
for i,x in enumerate(P):
    if FA[i] and GV[i]: by[(sk(FA[i][0].split('-')[-1]),bool(x.get('x')))].append(i)
def fight(i,j):
    p,q=[z for z in P[i].get('p') or [-1,-1]],[z for z in P[j].get('p') or [-1,-1]]
    for u,v in zip(p,q):
        if min(u,v)>=0 and u!=v and not any(ok(a,b) for a in GV[u] or [] for b in GV[v] or []): return 1
    S1,S2=P[i].get('s') or [],P[j].get('s') or []
    if S1 and S2 and not any(a==b or not GV[a] or not GV[b] or any(ok(u,z) for u in GV[a] for z in GV[b]) for a in S1 for b in S2): return 1
    a1,a2=age(i),age(j)
    if a1 and a2 and abs(a1-a2)>15: return 1
    if P[i].get('a') and P[j].get('a'): return 1
    if (P[j].get('d') or 0) and P[i].get('c'): return 1
    return 0
out=[]
for k,v in by.items():
    C=[i for i in v if P[i].get('c')]; N=[i for i in v if not P[i].get('c')]
    for i in C:
        t=set(z.lower() for a in tn(i) for z in a if z)
        for j in N:
            if not any(ok(u,z) for u in GV[i] for z in GV[j]): continue
            if j in (P[i].get('p') or []) or i in (P[j].get('p') or []): continue
            pi,pj=P[i].get('p') or [],P[j].get('p') or []
            sib=any(a>=0 and a in pj for a in pi)
            l=pla(j).lower(); same=bool(l) and any(l in z or z in l for z in t)
            sp=set(P[i].get('s') or [])&set(P[j].get('s') or [])
            if (same or sib or sp) or fight(i,j): continue
            if len(v)>40: continue
            lone=not P[i].get('p') or max(P[i]['p'])<0; lj=not P[j].get('s') or not any(GV[a] for a in P[j]['s'])
            out.append(('NEE' if P[i].get('m') and P[j].get('m') else 'LONE' if lone and lj else 'ELSE',len(v),i,j,l))
for t,n,i,j,l in sorted(out,key=lambda z:(z[0],z[1])): print(t,n,d(i),tn(i),' || ',d(j),'|',pla(j),'|',P[j].get('a') or '')
print(len(out))
for i,x in enumerate(P):
    s=x.get('s') or []
    for a in range(len(s)):
        for b in range(a+1,len(s)):
            if FA[s[a]] and FA[s[b]] and GV[s[a]] and GV[s[b]] and (not x.get('x') or sur(FA[s[a]][0],FA[s[b]][0])) and any(ok(u,z) for u in GV[s[a]] for z in GV[s[b]]): print('TWO',d(i),'|',d(s[a]),'|',d(s[b]))
