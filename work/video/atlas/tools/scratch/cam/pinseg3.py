# pinseg3.py "EGY|EGYPT@FRAME=x,y@FROM-TO" ...: Part 3: a name stands at that one place on the land from FROM to TO, and is up wherever that place is on the picture (or close to its edge); writes names_plan/part3.npz
import sys,os,numpy as np; H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'); sys.path.insert(0,H); import part3 as p3
P=p3.Part3(); f0=f'{H}/names_plan/part3.npz'; Z=dict(np.load(f0)); fr=Z['fr']; cam=np.array([P.cam[int(f)][:3] for f in fr],float)
for t in sys.argv[1:]:
    n,r,g=t.split('@')
    if 'w'+n not in Z:                                                     # a country that had no way yet: its room on every day the map changes, from the map's own table
        o_,t_=n.replace('~','\n').split('|'); L=[q for q in P.lab[o_] if q[0]==t_]; rm=np.zeros(len(P.st),np.float32)
        for q in L: rm[list(q[6])]=q[3]
        Z['w'+n],Z['u'+n],Z['r'+n],Z['h'+n]=np.zeros((len(fr),2),np.float32),np.zeros(len(fr),bool),rm,np.array(L[0][4:6],np.float32)
    F,xy=r.split('='); x,y=map(float,xy.split(',')); a,b=[int(np.searchsorted(fr,int(v))) for v in g.split('-')]; c=cam[int(np.argmin(abs(fr-int(F))))]; p=np.array((c[0]+(x-960)/c[2],c[1]+(y-540)/c[2])); w=Z['w'+n].copy(); u=Z['u'+n].copy(); w[a:b+1]=p; X=960+(p[0]-cam[a:b+1,0])*cam[a:b+1,2]; Y=540+(p[1]-cam[a:b+1,1])*cam[a:b+1,2]; u[a:b+1]=(X>-260)&(X<2180)&(Y>-190)&(Y<1270)
    for i in (a,b+1):
        if 0<i<len(fr) and u[i-1] and u[i]: u[a if i==a else b]=False
    Z['w'+n],Z['u'+n]=w,u; d=np.diff(np.r_[0,u[a:b+1].astype(int),0]); print(n,p.round(0),[(int(fr[a+i]),int(fr[a+j-1])) for i,j in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0])])
np.savez_compressed(f0,**Z)
