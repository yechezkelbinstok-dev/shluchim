import sys; sys.path.insert(0,'/home/user/shluchim/scripts/family')
from lchaim import *
prs=[tuple(map(int,a.split('='))) for a in open('yes.txt').read().split() if '=' in a and not a.startswith('/')]
seen=set(prs)|{(b,a) for a,b in prs}; out=[]
d=lambda i:f"#{i} {nm(i) or '?'}"+(f" née {P[i]['m'][0]}" if P[i].get('m') else '')
def add(i,j,why):
    if i==j or (i,j) in seen: return
    seen.add((i,j)); seen.add((j,i)); ex.append((i,j)); print('  +',why,d(i),'=',d(j))
ex=[]; L=list(prs); k=0
while k<len(L):
    i,j=L[k]; k+=1; ex=[]
    if P[i].get('a') and P[j].get('a'): print('!! two articles',d(i),d(j))
    if bool(P[i].get('x'))!=bool(P[j].get('x')): print('!! sex',d(i),d(j))
    S1,S2=P[i].get('s') or [],P[j].get('s') or []
    if len(S1)==1 and len(S2)==1:
        a,b=S1[0],S2[0]
        if not GV[a] or not GV[b] or any(ok(u,v) for u in GV[a] for v in GV[b]): add(a,b,'spouse of '+d(i))
        elif a!=b: print('!! spouses differ',d(i),d(j),':',d(a),'|',d(b))
        if P[a].get('m') and P[b].get('m') and a!=b and not sur(P[a]['m'][0],P[b]['m'][0]): print('!! née',d(a),d(b))
    elif S1 and S2 and not set(S1)&set(S2): print('?? spouses',d(i),[d(z) for z in S1],d(j),[d(z) for z in S2])
    if P[i].get('m') and P[j].get('m') and not sur(P[i]['m'][0],P[j]['m'][0]): print('!! née',d(i),d(j))
    for a,b,w in zip(P[i].get('p') or [-1,-1],P[j].get('p') or [-1,-1],('father of ','mother of ')):
        if a>=0 and b>=0 and a!=b:
            if not GV[a] or not GV[b] or any(ok(u,v) for u in GV[a] for v in GV[b]): add(a,b,w+d(i))
            else: print('!! parents differ',d(i),d(j),':',d(a),'|',d(b))
    L+=ex
with open('t.txt','w') as f:
    f.write("== map-names | On the map under one spelling and in the family's article or l'chaim under another: the same first names, and the town, the parents or the wife the same | https://chabadpedia.co.il/\n")
    for i,j in L: f.write(f"#{i} is #{j}\n")
print(len(prs),len(L))
