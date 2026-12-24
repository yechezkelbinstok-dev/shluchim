import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
for clip in sys.argv[1].split(','):
    F=film.Film(clip); N=len(F.date); bad={}; G=6
    V=[F.view(f)(np.array([[F.T[0][1],F.T[0][2]],[F.T[0][1]+1000,F.T[0][2]]],float)) for f in range(0,N,G)]
    still=np.array([k>0 and np.abs(V[k]-V[k-1]).max()<.5 for k in range(len(V))])
    for k,f in enumerate(range(0,N,G)):
        if not still[k]: continue
        v=F.view(f)
        for i,r in F.P.items():
            for a,b,side,look,*_ in r:
                if a<=f<=b:
                    p=v(np.array([F.T[i][1:3]],float))[0]
                    B=[float(np.ravel(z)[0]) for z in F.boxes(F.T[i][0],look,np.array([p[0]]),np.array([p[1]]))[side]]
                    if B[0]<1920 and B[2]>0 and B[1]<1080 and B[3]>0 and (B[0]<0 or B[2]>1920 or B[1]<0 or B[3]>1080): bad.setdefault((F.T[i][0],look),[]).append(f)
    for i,b in sorted(bad.items(),key=lambda z:-len(z[1])):
        if len(b)*G>=45: print(clip,i,f'{len(b)*G/60:.1f}s',b[0],b[-1],flush=True)
    print(clip,'done',flush=True)
