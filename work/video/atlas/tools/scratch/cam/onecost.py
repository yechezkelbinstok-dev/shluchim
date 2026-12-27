# onecost.py PART CLIP FRAME x,y F0 F1: what one place on the land costs over a stretch (from dumpway.npz)
import sys,numpy as np,pickle
z=np.load('/dev/shm/dumpway.npz'); fr,n0,cl,v=pickle.load(open(f'/dev/shm/frs{sys.argv[1]}.pkl','rb')); K,k0,A,C=z['K'],int(z['k0']),z['A'],z['C'].astype(float); b=n0[cl.index(sys.argv[2])]; F=int(sys.argv[3]); x,y=map(float,sys.argv[4].split(',')); k=int(np.searchsorted(fr[K],b+F))-k0; a_,b_,cx,cy=A[k]; q=a_*a_+b_*b_; g=(cx+(a_*(x-960)+b_*(y-540))/q,cy+(-b_*(x-960)+a_*(y-540))/q); T=0; o=[]
for k in range(int(np.searchsorted(fr[K],b+int(sys.argv[5])))-k0,int(np.searchsorted(fr[K],b+int(sys.argv[6])))-k0):
    a_,b_,cx,cy=A[k]; dx,dy=g[0]-cx,g[1]-cy; X,Y=960+a_*dx-b_*dy,540+b_*dx+a_*dy; c=C[k,int(np.clip(Y//16,0,67)),int(np.clip(X//16,0,119))] if 0<=X<1920 and 0<=Y<1088 else -1; T+=max(c,0); o.append((int(fr[K[k+k0]]-b),round(X),round(Y),round(c,1)))
print('sum',round(T),o[::8])
