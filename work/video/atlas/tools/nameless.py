# where he is in a town and the town has no name on the picture:  nameless.py CODEDIR CLIP...
import sys; sys.path.insert(0,sys.argv[1]); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
for clip in sys.argv[2:]:
    F=film.Film(clip); F.plan(); N=len(F.date); T=[(i,t) for i,t in enumerate(F.T) if t[3]=='place']; Q=np.array([t[1:3] for _,t in T],float); cur=None; out=[]
    for f in range(0,N,20):
        p=np.ravel(F.at_d(F.dist[f])[0]); d=np.hypot(*(Q-p).T); k=int(d.argmin()); i,t=T[k]; still=F.dist[max(0,f-20)]==F.dist[min(N-1,f+20)]; v=F.view(f)(np.array([p]))[0]
        if d[k]<5 and still and 0<v[0]<1920 and 0<v[1]<1080 and not any(a<=f<b for a,b,*_ in F.P.get(i,())):
            if cur and cur[0]==t[0] and f-cur[2]<=40: cur[2]=f
            else: cur=[t[0],f,f]; out.append(cur)
    print(clip,[(n,a,b,round((b-a)/60,1),str(F.date[a])[:10]) for n,a,b in out if b-a>=180],flush=True)
