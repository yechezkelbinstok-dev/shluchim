import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,countries as co,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
clip,name=sys.argv[1:3]; K=[k for k,n in enumerate(co.NAMES) if n[2]==name]; o=[co.NAMES[k] for k in K]
for q in sys.argv[3:]:
    lo,la=map(float,q.split(','))
    for k,n in zip(K,o): co.NAMES[k]=(*n[:3],lo,la,*n[5:])
    F=film.Film(clip); out=[]
    for k in K:
        n=F.N[k]; w=F.w(n[2],'m',n[5],n[6]); h=n[5]*1.15
        for r in F.PC.get(k,[]):
            hit=0
            for f in range(max(r[0],0),min(r[1],len(F.date)),20):
                L=[P for P,*_ in F.lines(f)]+[P for z in F.rest(f) for P,_ in z[1]]; L=[P for P in L if len(P)>1]
                if not L: continue
                v=F.view(f); p=v(np.array([n[3:5]],float))[0]; d=v(np.vstack([F.dense(Q,5/F.sc[f]) for Q in L])); hit+=((abs(d[:,0]-p[0])<w/2+5)&(abs(d[:,1]-p[1])<h/2+3)).any()
            out.append((r[0],r[1],f'line {hit/3:.0f}s'))
    print(clip,name,q,out,'lost',F.lost,flush=True)
