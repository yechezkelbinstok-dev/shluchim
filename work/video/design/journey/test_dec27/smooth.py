# each move of the camera: one smooth zoom? python3 smooth.py CLIP FROM TO
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; c,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=film.Film(c); l=np.log(s.sc); ck=s.ck
z=np.r_[0,np.diff(l)]*60; p=np.r_[0,np.hypot(*np.diff(ck,axis=0).T)]*s.sc*60; mv=(abs(z)*500+p)>1.5; f=A
while f<B:
    if not mv[f]: f+=1; continue
    g=f
    while g<B and mv[g]: g+=1
    if g-f>20:
        q=z[f:g]; w=p[f:g]; big=np.abs(q)>.01; turns=int((np.diff(np.sign(q[big]))!=0).sum()) if big.any() else 0; sp=np.abs(q)*900+w; pk=int(((sp[1:-1]>sp[:-2])&(sp[1:-1]>=sp[2:])&(sp[1:-1]>.15*sp.max())).sum()); acc=np.abs(np.diff(sp)).max()
        print(f'  {f}-{g} {(g-f)/60:.1f}s zoom {np.exp(l[f]):.2f}->{np.exp(l[g-1]):.2f} (least {np.exp(l[f:g].min()):.2f} most {np.exp(l[f:g].max()):.2f}) turns {turns} peaks {pk} fastest zoom {np.abs(q).max():.2f}/s pan {w.max():.0f}px/s jolt {acc:.0f}')
    f=g
