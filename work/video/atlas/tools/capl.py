import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}; film.co.PUSH=[]
for c in sys.argv[1].split(','):
    F=film.Film(c); Pl=[(q[0],np.array(q[1:3])) for q in F.T]; print('==',c,len(F.date)/60)
    pr=0
    for q in F.C['captions']:
        a,b=q['f0'],q['f1']; w=len(q['text'].split()); g=[]
        for f in (a+20,b-20):
            f=int(min(max(f,0),len(F.date)-1)); h=F.at_d(F.dist[f])[0]; n=min(Pl,key=lambda t:np.hypot(*(t[1]-h))); d=np.hypot(*(n[1]-h)); g.append((n[0] if d<6 else f'{n[0]}~{d:.0f}')+(' OFF' if (np.abs(F.view(f)(h)-[960,540])>[960,540]).any() else ''))
        print(f"{a/60:6.1f}-{b/60:6.1f} {(b-a)/60:4.1f}s {w/((b-a)/60):.1f}w/s gap{(a-pr)/60:5.1f} {F.DS[int(min(a+30,len(F.DS)-1))][1]}..{F.DS[int(min(b,len(F.DS)-1))][1]} [{g[0]} > {g[1]}] {q['text']}"); pr=b
