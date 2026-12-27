# cands.py PART CLIP F0 F1 FREF X0 X1 Y0 Y1 [N]: every place on the land (as seen at FREF, within the box) and what it costs over F0..F1; the cheapest N, with the worst moment (from dumpway.npz)
import warnings,sys,numpy as np,pickle; warnings.filterwarnings("ignore")
z=np.load('/dev/shm/dumpway.npz'); fr,n0,cl,v=pickle.load(open(f'/dev/shm/frs{sys.argv[1]}.pkl','rb')); K,k0,A,C=z['K'],int(z['k0']),z['A'],z['C'].astype(np.float32); b=n0[cl.index(sys.argv[2])]
f0,f1,F,x0,x1,y0,y1=map(int,sys.argv[3:10]); n=int(sys.argv[10]) if len(sys.argv)>10 else 12; k=int(np.searchsorted(fr[K],b+F))-k0; a_,b_,cx,cy=A[k]; q=a_*a_+b_*b_; R=[]
ks=np.arange(max(0,int(np.searchsorted(fr[K],b+f0))-k0),min(len(A),int(np.searchsorted(fr[K],b+f1))-k0)); a=A[ks]
for x in range(x0,x1,16):
    for y in range(y0,y1,16):
        gx,gy=cx+(a_*(x-960)+b_*(y-540))/q,cy+(-b_*(x-960)+a_*(y-540))/q; dx,dy=gx-a[:,2],gy-a[:,3]; X=960+a[:,0]*dx-a[:,1]*dy; Y=540+a[:,1]*dx+a[:,0]*dy; I=(X>=0)&(X<1920)&(Y>=0)&(Y<1088); c=np.where(I,C[ks,np.clip(Y//16,0,67).astype(int),np.clip(X//16,0,119).astype(int)],0); j=int(c.argmax()); R.append((round(float(c.sum())),x,y,round(float(c[int(np.argmin(abs(fr[K[ks+k0]]-b-F)))]),1),'worst',round(float(c.max())),'at',int(fr[K[ks[j]+k0]]-b),int(X[j]),int(Y[j])))
for r in sorted(R)[:n]: print(*r)
