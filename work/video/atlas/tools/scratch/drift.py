# drift.py CODEDIR CLIP...: where a country's name moves over the land it stands on while one sees it (note 283): start, seconds, how far in pixels, how fast at most, and how fast the camera goes then
import sys; sys.path.insert(0,sys.argv[1]); import film,numpy as np
for C in sys.argv[2:]:
    F=film.Film(C); n=len(F.sc); tot=0; ev=[]
    for i,R in F.PC.items():
        if i not in F.mv: continue
        M=np.asarray(F.mv[i],float)[:n]; X=(M-F.ck[:n])*F.sc[:n,None]; on=np.zeros(n,bool)
        for a,b,*_ in R: on[max(0,a+20):max(0,min(n,b-20))]=1
        on&=(abs(X[:,0])<900)&(abs(X[:,1])<520); g=np.r_[0,np.hypot(*np.diff(M,axis=0).T)*F.sc[1:]*60]; m=(g>12)&on; c=np.r_[0,np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]*60]; f=0
        while f<n:
            if not m[f]: f+=1; continue
            a=f
            while f<n and (m[f:f+30].any()): f+=1
            d=g[a:f].sum()/60
            if d>25: ev.append((a,round((f-a)/60,1),round(d),round(g[a:f].max()),round(c[a:f].max()),F.N[i][2].replace('\n',' ')))
    ev.sort(); print(C,len(ev),'times,',round(sum(e[1] for e in ev)),'s of',round(n/60)); [print('  ',*e) for e in sorted(ev,key=lambda e:-e[3])[:6]]
