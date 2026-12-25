import numpy as np,sys
z=np.load('/dev/shm/dumpway.npz'); C=z['C']; K=z['K']; k0=int(z['k0']); n0,a,b=map(int,sys.argv[1:4])
for k in range(len(C)):
    f=K[k+k0]*6-n0
    if a<f<b and k%3==0:
        c=C[k].astype(float); j=c.argmin(); p=z['p'][k]; print(f,'best',j%120*16+8,j//120*16+8,round(c.min(),1),'| at',p%120*16+8,p//120*16+8,round(c.ravel()[p],1) if p>=0 else '-','ch',round(float(z['ch'][k]),2),'st',round(float(z['st'][k]),2))
