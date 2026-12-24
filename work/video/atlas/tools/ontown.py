import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
for clip in sys.argv[1].split(','):
    F=film.Film(clip); N=len(F.date); bad={}
    for f in range(0,N,30):
        o=[P for P,*_ in F.lines(f)]+[P for q in F.rest(f) for P,_ in q[1]]; o=[P for P in o if len(P)>1]
        if not o: continue
        v=F.view(f); k=v(np.vstack([F.dense(Q,3/F.sc[f]) for Q in o]))
        for i,r in F.P.items():
            for a,b,side,look,*_ in r:
                if a<=f<=b:
                    p=v(np.array([F.T[i][1:3]],float))[0]
                    if not(0<p[0]<1920 and 0<p[1]<1080): continue
                    B=[float(np.ravel(z)[0]) for z in F.boxes(F.T[i][0],look,np.array([p[0]]),np.array([p[1]]))[side]]
                    h=B[3]-B[1]; m=(k[:,0]>B[0]+2)&(k[:,0]<B[2]-2)&(k[:,1]>B[1]+h*.22)&(k[:,1]<B[3]-h*.22)
                    if m.any(): bad.setdefault((F.T[i][0],look,side),[]).append((f,int(np.ptp(k[m][:,0]))))
    for i,b in sorted(bad.items(),key=lambda z:-len(z[1])):
        if len(b)>=3: print(clip,i,f'{len(b)*.5:.0f}s',b[0],b[len(b)//2],b[-1],flush=True)
    print(clip,'done',flush=True)
