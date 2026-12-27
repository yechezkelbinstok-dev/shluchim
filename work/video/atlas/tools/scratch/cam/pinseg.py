# pinseg.py PART IN.npz OUT.npz "NAME|YEAR@clip:frame=x,y@FROM-TO" ...: as pin.py, but only for the frames FROM to TO of that clip (its place before and after stays): for a name that goes out of the picture and comes back, and may then stand elsewhere on its land. With a + after TO the name also comes where it was not up before. Without FROM-TO: prints where it is up.
import sys,os,numpy as np; os.environ['NOWAYS']='1'; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))
import names_plan as NP
p=int(sys.argv[1]); S=NP.Part(p); Z=dict(np.load(sys.argv[2])); fr=Z['fr']; n0=[int(q) for q in S.n0]; A=np.cos(S.rot[fr])*S.sc[fr]; B=np.sin(S.rot[fr])*S.sc[fr]; ck=S.ck[fr]
def px(w,m): d=w-ck[m]; return 960+A[m]*d[...,0]-B[m]*d[...,1],540+B[m]*d[...,0]+A[m]*d[...,1]
for t in sys.argv[4:]:
    q=t.split('@'); n=q[0]; a=q[1].split('=')[0]; c,F=a.split(':'); f=n0[S.clips.index(c)]+int(F); m=int(np.searchsorted(fr,f)); k=[v for v in Z if v[0]=='w' and v[1:].startswith(n)]; k=[v for v in k if Z['u'+v[1:]][m]] or k; k=k[0]; w=Z[k].copy(); u=Z['u'+k[1:]].copy(); cc=Z['c'+k[1:]].copy(); X,Y=px(w[m],m)
    if len(q)<3:
        d=np.diff(np.r_[0,u.astype(int),0]); print(k[1:],f'({X:.0f},{Y:.0f})',[(int(fr[i])-n0[S.clips.index(c)],int(fr[j-1])-n0[S.clips.index(c)]) for i,j in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]) if abs(i-m)<900]); continue
    x,y=map(float,q[1].split('=')[1].split(',')); new=q[2].endswith('+'); a,b=[min(len(fr)-1,int(np.searchsorted(fr,n0[S.clips.index(c)]+int(v)))) for v in q[2].strip('+').split('-')]; r=A[m]**2+B[m]**2; g=ck[m]+np.array((A[m]*(x-960)+B[m]*(y-540),-B[m]*(x-960)+A[m]*(y-540)))/r; old=u[a:b+1].copy()
    w[a:b+1]=g; X_,Y_=px(w[a:b+1],np.arange(a,b+1)); see=(X_>-260)&(X_<2180)&(Y_>-190)&(Y_<1270)      # (wide enough for it to be at full strength when it reaches the edge)
    d=np.diff(np.r_[0,see.astype(int),0])
    for i,j in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]):
        if not old[i:j].any() and not new: see[i:j]=False
    u[a:b+1]=see; cc[a:b+1]=False
    for i in (a,b+1):
        if 0<i<len(fr) and u[i-1] and u[i]: u[a if i==a else b]=False      # (one look without it between the two places)
    Z[k],Z['u'+k[1:]],Z['c'+k[1:]]=w,u,cc; d=np.diff(np.r_[0,see.astype(int),0]); print(k[1:],f'({X:.0f},{Y:.0f}) -> ({x:.0f},{y:.0f}) up',[(int(fr[a+i])-n0[S.clips.index(c)],int(fr[a+j-1])-n0[S.clips.index(c)]) for i,j in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0])],'!! seen at the end of its stretch' if (see[0] or see[-1]) else '')
np.savez_compressed(sys.argv[3],**Z)
