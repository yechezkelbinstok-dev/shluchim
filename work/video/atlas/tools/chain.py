# plans the clips in order (each with what the one before leaves) and prints what changes at each join
import sys,json; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
for c in sys.argv[1].split(','):
    F=film.Film(c); N=len(F.date)
    if F.prev:
        A={**{n:(q['side'],q['look']) for n,q in F.prev['towns'].items()},**{n:(0,'land') for n in F.prev['lands']}}
        B={**{F.T[i][0]:r[0][2:4] for i,r in F.P.items() if r[0][0]<0},**{F.N[i][2]:(0,'land') for i,r in F.PC.items() if r[0][0]<0}}
        V=F.view(0); W={**{t[0]:t[1:3] for t in F.T},**{q[2]:q[3:5] for q in F.N}}
        def on(n):
            if n not in W: return True
            x,y=V(np.array(W[n],float)); return -5<x<1925 and -5<y<1085
        print(c,'names at the join',len(A),'gone',[k for k in A if k not in B and on(k)],'new',[k for k in B if k not in A and on(k)],'other side or look',[(k,A[k],B[k]) for k in A if k in B and tuple(A[k])!=tuple(B[k])],flush=True)
    if F.prev: print('   goes soon',[(F.T[i][0],r[0][1]) for i,r in F.P.items() if r[0][0]<0 and r[0][5] and r[0][1]<600],[(F.N[i][2],r[0][1]) for i,r in F.PC.items() if r[0][0]<0 and r[0][5] and r[0][1]<600])
    print(c,'lost',F.lost,flush=True)
