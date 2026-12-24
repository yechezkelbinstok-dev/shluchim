# how rough each ride looks on the screen: python3 tools/rough.py CLIP...   (for each leg: seconds, px long, how often the dot swings by more than 25 degrees within 8 px of way, sharp corners of the line itself)
# (rr1930 and the later clips count the way in their own unit, not km: their px and pace are too small there; seconds, swings and corners are right)
import sys,os; A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,A)
import numpy as np,film
for clip in sys.argv[1:]:
    F=film.Film(clip); d=np.asarray(F.dist,float); P=np.asarray(F.path,float); D=np.asarray(F.pd,float)
    for i,L in enumerate(F.C['legs']):
        a,b=np.searchsorted(d,L['d0']+.01),np.searchsorted(d,L['d1']-.01)
        if b-a<30: continue
        sc=float(np.median(F.sc[a:b])); n=max(4,int((L['d1']-L['d0'])*sc/4)); t=np.linspace(L['d0'],L['d1'],n); X=np.stack([np.interp(t,D,P[:,k]) for k in (0,1)],1)*sc; v=np.diff(X[::2],axis=0); h=np.unwrap(np.arctan2(v[:,1],v[:,0])); sw=np.abs(np.diff(h))>np.radians(25)
        k=(D>=L['d0'])&(D<=L['d1']); q=P[k]*sc; w=np.diff(q,axis=0); w=w[np.hypot(*w.T)>.01]; g=np.abs(np.diff(np.unwrap(np.arctan2(w[:,1],w[:,0])))) if len(w)>2 else np.zeros(1)
        s=np.hypot(*np.diff(d[a:b]*sc)[None].repeat(1,0)) if 0 else np.diff(d[a:b])*sc
        print(f"{clip} leg {i} {L['mode']} {a}-{b} {(b-a)/60:.1f} s  {(L['d1']-L['d0'])*sc:.0f} px  scale {sc:.2f}  swings {sw.sum()} = {sw.sum()/((L['d1']-L['d0'])*sc)*100:.1f} per 100 px  corners over 30 deg {int((g>np.radians(30)).sum())}  pace {np.median(s)*60:.0f} px/s, 10-90% {np.percentile(s,10)*60:.0f}-{np.percentile(s,90)*60:.0f}")
