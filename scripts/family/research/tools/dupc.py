# couples who stand twice: husband's and wife's names alike and nothing against it
import sys; sys.path.insert(0,'/home/user/shluchim/scripts/family')
from lchaim import *
def nee(w): return P[w]['m'][0] if P[w].get('m') else (FA[par(w,0)][0] if par(w,0)>=0 and FA[par(w,0)] else None)
tw=lambda i:'/'.join(dict.fromkeys(H.get(str(c[0]),['?'])[0] for c in P[i].get('c') or []))
def d(i): return f"#{i} {nm(i)}"+(f" née {nee(i)}" if P[i].get('x') and nee(i) else '')+(f" [{tw(i)}]" if P[i].get('c') else '')
C=collections.defaultdict(list)
for h,x in enumerate(P):
    if x.get('x') or not FA[h] or not GV[h]: continue
    for w in x.get('s') or []:
        if GV[w]: C[sk(FA[h][0].split('-')[-1])].append((h,w))
E_=[]
for k,v in C.items():
    for a in range(len(v)):
        for b in range(a+1,len(v)):
            (h,w),(h2,w2)=v[a],v[b]
            if h==h2 and w==w2: continue
            if h!=h2 and not any(ok(u,z) for u in GV[h] for z in GV[h2]): continue
            if w!=w2 and not any(ok(u,z) for u in GV[w] for z in GV[w2]): continue
            if not sur(FA[h][0],FA[h2][0]): continue
            n,n2=nee(w),nee(w2)
            if n and n2 and not sur(n,n2): continue
            bad=0
            for i,j in((h,h2),(w,w2)):
                if i==j: continue
                p,q=[z for z in P[i].get('p') or [-1,-1]],[z for z in P[j].get('p') or [-1,-1]]
                if min(p[0],q[0])>=0 and p[0]!=q[0]: bad=1
                a1,a2=age(i),age(j)
                if a1 and a2 and abs(a1-a2)>12: bad=1
                if P[i].get('a') and P[j].get('a') and P[i]['a']!=P[j]['a']: bad=1
                if P[i].get('d') and P[j].get('d') and P[i]['d']!=P[j]['d'] and min(P[i]['d'],P[j]['d'])>1: bad=1
            if bad: continue
            g=min((u if len(u)<=len(z) else z for u in GV[h] for z in GV[h2] if h==h2 or ok(u,z)),key=lambda t:pg(t,0)); gw=min((u if len(u)<=len(z) else z for u in GV[w] for z in GV[w2] if w==w2 or ok(u,z)),key=lambda t:pg(t,1))
            lam=max(1,SN[k])*pg(g,0)*pg(gw,1)*(.02 if n and n2 else 1)
            t=(towns(h)|towns(w))&(towns(h2)|towns(w2))-{'crown heights'}
            y=(P[h].get('d') or P[h2].get('d') or 0)
            E_.append((lam,h,w,h2,w2,bool(n and n2),t))
E_.sort(key=lambda z:z[0])
for l,h,w,h2,w2,n,t in E_:
    if l>.5: break
    ph=lambda i:(' < '+nm(par(i,0))) if par(i,0)>=0 else ''
    print(f"{l:.4f} {d(h)}{ph(h)} + {d(w)}{ph(w)}  ||  {d(h2)}{ph(h2)} + {d(w2)}{ph(w2)} {'NEE' if n else ''} {'/'.join(sorted(t)[:3])}")
