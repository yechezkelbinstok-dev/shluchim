# best.py PART CLIP FREF X0 X1 Y0 Y1 STEP F,F,F,... [N]: places on the land as seen at FREF, what each costs in the stretches between the given frames, and where it stands at each of them (from dumpway.npz)
import sys,numpy as np,pickle
z=np.load('/dev/shm/dumpway.npz'); fr,n0,cl,v=pickle.load(open(f'/dev/shm/frs{sys.argv[1]}.pkl','rb')); k0=int(z['k0']); A,C=z['A'],z['C'].astype(float); K=z['K'][k0:k0+len(C)]; b=n0[cl.index(sys.argv[2])]; f=fr[K]-b
F,x0,x1,y0,y1,st=map(int,sys.argv[3:9]); W=list(map(int,sys.argv[9].split(','))); N=int(sys.argv[10]) if len(sys.argv)>10 else 14; k=int(np.searchsorted(f,F)); R=[]; print('frames',f[0],f[-1])
for x in range(x0,x1+1,st):
    for y in range(y0,y1+1,st):
        a_,b_,cx,cy=A[k]; q=a_*a_+b_*b_; gx,gy=cx+(a_*(x-960)+b_*(y-540))/q,cy+(-b_*(x-960)+a_*(y-540))/q; dx,dy=gx-A[:,2],gy-A[:,3]; X=960+A[:,0]*dx-A[:,1]*dy; Y=540+A[:,1]*dx+A[:,0]*dy; I=(X>=0)&(X<1920)&(Y>=0)&(Y<1088)
        c=np.where(I,C[np.arange(len(C)),np.clip(Y//16,0,67).astype(int),np.clip(X//16,0,119).astype(int)],0); i=(f>=W[0])&(f<W[-1])
        R.append((int(c[i].sum()),x,y,[int(c[(f>=a)&(f<e)].sum()) for a,e in zip(W,W[1:])],[(int(X[m]),int(Y[m])) for m in [min(len(f)-1,int(np.searchsorted(f,(a+e)//2))) for a,e in zip(W,W[1:])]]))
for r in sorted(R)[:N]: print(*r)
