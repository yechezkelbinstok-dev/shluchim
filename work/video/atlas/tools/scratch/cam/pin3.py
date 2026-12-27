# pin3.py "FRA:MAR|MOROCCO@FRAME=x,y" ...: Part 3: a name's place set by hand in names_plan/part3.npz: all the frames round that one in which it stands at one place on the land move together
import sys,os,numpy as np; H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'); sys.path.insert(0,H); import part3 as p3
P=p3.Part3(); f0=f'{H}/names_plan/part3.npz'; Z=dict(np.load(f0)); fr=Z['fr']; cam=np.array([P.cam[int(f)] for f in fr]); print(cam[0])
for t in [v for v in sys.argv[1:] if v[0] != "-"]:
    n,r=t.split('@'); F,xy=r.split('='); x,y=map(float,xy.split(',')); m=int(np.argmin(abs(fr-int(F)))); w=Z['w'+n].copy(); u=Z['u'+n]; cx,cy,s=cam[m][:3]; X,Y=960+(w[m,0]-cx)*s,540+(w[m,1]-cy)*s; g=np.array((cx+(x-960)/s,cy+(y-540)/s)); i=j=m
    while i>0 and np.hypot(*(w[i-1]-w[i]))*s<1.5: i-=1
    while j<len(fr)-1 and np.hypot(*(w[j+1]-w[j]))*s<1.5: j+=1
    print(n,f'({X:.0f},{Y:.0f}) -> ({x:.0f},{y:.0f})','frames',int(fr[i]),'to',int(fr[j]),'up',int(u[i:j+1].sum()),'looks'); w[i:j+1]+=g-w[m]; Z['w'+n]=w
if '--dry' not in sys.argv: np.savez_compressed(f0,**Z)
