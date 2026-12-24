# country names his line (or another's) runs through: online.py CLIPS
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,prep_common as pc
film.at.Atlas=lambda a:None; film.FRONTS={}
for clip in sys.argv[1].split(','):
    F=film.Film(clip); N=len(F.date); bad={}; tot={}
    for f in range(0,N,20):
        o=[P for P,*_ in F.lines(f)]+[P for q in F.rest(f) for P,_ in q[1]]; o=[P for P in o if len(P)>1]
        v=F.view(f); k=v(np.vstack([F.dense(Q,5/F.sc[f]) for Q in o])) if o else None
        for i,r in F.PC.items():
            if not any(a<=f<=b for a,b,*_ in r): continue
            n=F.N[i]; L=n[2].split('\n'); w=max(F.w(t,'m',n[5],n[6]) for t in L); h=n[5]*1.35*len(L)-n[5]*.2; p=v(np.array([n[3:5]],float))[0]
            if not(0<p[0]<1920 and 0<p[1]<1080): continue
            tot[i]=tot.get(i,0)+1
            if k is None: continue
            m=(abs(k[:,0]-p[0])<w/2+3)&(abs(k[:,1]-p[1])<h/2-3)
            if m.any(): q=k[m]; bad.setdefault(i,[]).append((f,round(float(np.ptp(q[:,0]))),round(float(np.mean(q[:,0])-p[0])),round(float(np.mean(q[:,1])-p[1]))))
    for i,b in bad.items(): print(clip,F.N[i][2].replace('\n',' '),tuple(F.N[i][:2]),f'{len(b)/3:.0f}s of {tot[i]/3:.0f}s',b[0],b[len(b)//2],b[-1],'zoom',round(float(F.sc[b[len(b)//2][0]]),2),flush=True)
    print(clip,'done',flush=True)
