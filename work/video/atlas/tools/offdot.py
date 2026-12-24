import sys; sys.path.insert(0,sys.argv[1]); import os; os.chdir(sys.argv[1]); import film,names,numpy as np
film.Film.plan=lambda s:[setattr(s,k,{}) for k in ('P','PC','last')]; film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; names.plan=lambda F,c=None:[setattr(F,k,{}) for k in ('P','PC','last')]
for c in sys.argv[2:]:
    F=film.Film(c); f=np.arange(0,len(F.dist),6); H=np.stack([np.interp(F.dist[f],F.pd,F.path[:,k]) for k in (0,1)],1) if len(F.pd)>1 else np.repeat(np.float64(F.path[:1]),len(f),0); still=np.r_[np.abs(np.diff(F.dist[f]))<1e-6,True]
    T=np.array([t[1:3] for t in F.T],float); D=np.hypot(H[:,None,0]-T[None,:,0],H[:,None,1]-T[None,:,1])*F.sc[f][:,None]; j=D.argmin(1); d=D[np.arange(len(f)),j]; o={}
    for k in np.nonzero(still&(d<25))[0]: q=o.setdefault(F.T[j[k]][0],[0,0,int(f[k])]); q[0]=max(q[0],float(d[k])); q[1]+=6
    print(c,{n:(round(v[0],2),'px for',v[1],'frames from',v[2]) for n,v in o.items() if v[0]>.6})
