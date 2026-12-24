# twins.py CLIP…: where two of his lines run side by side but not on each other (2 to 12 px apart for over 50 px, at the scale the picture has when the later one is ridden)
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
from scipy.spatial import cKDTree
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in sys.argv[1:]:
    F=film.Film(c); d=np.asarray(F.dist); G=F.C['legs']; import flow
    P=[(k,F.path[(F.pd>=g['d0']-1e-6)&(F.pd<=g['d1']+1e-6)]) for k,g in enumerate(G) if g['mode'] not in('stay','sea','air') and g['d1']-g['d0']>1]
    for i,(k,A) in enumerate(P):
        if len(A)<3: continue
        f=min(len(d)-1,int(np.searchsorted(d,G[k]['d0']+.5))); f1=min(len(d)-1,int(np.searchsorted(d,G[k]['d1']-.5)))
        X,_=flow.even(A,1.); sc=np.interp(np.linspace(f,f1,len(X)),np.arange(len(d)),F.sc)
        for j,B in P[:i]:
            if len(B)<3: continue
            Y,_=flow.even(B,.05); r=cKDTree(Y).query(X)[0]*sc; m=(r>1.6)&(r<12); m[:max(1,int(14/sc[0]))]=False; m[-max(1,int(14/sc[-1])):]=False
            e=np.diff(np.r_[0,m.astype(int),0])
            for a,b in zip(np.nonzero(e==1)[0],np.nonzero(e==-1)[0]):
                if (b-a)*sc[a:b].mean()>70: print(c,'leg',k,'by',j,'for %d px'%((b-a)*sc[a:b].mean()),'%.1f px apart'%np.median(r[a:b]),'at',np.round(X[(a+b)//2]),'frame',int(f+(f1-f)*(a+b)/2/len(X)))
