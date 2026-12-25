# mstrip.py MAPDIR CLIP FROM TO STEP OUT [x y w h] [cols]: the map alone, pictures in a row
import sys,cv2,numpy as np; M,c,a,b,st,out=sys.argv[1:7]; a,b,st=int(a),int(b),int(st); R=list(map(int,sys.argv[7:11])) or [0,0,1920,1080]; n=int(sys.argv[11]) if len(sys.argv)>11 else 5; I=[]; v=None; W=1900//n
for f in range(a,b,st):
    k=f//500*500; v=cv2.VideoCapture(f'{M}/{c}.{k:05d}.mp4'); v.set(1,f-k); g=v.read()[1][R[1]:R[1]+R[3],R[0]:R[0]+R[2]]; g=cv2.resize(g,(W,round(W*R[3]/R[2])),interpolation=3); cv2.putText(g,str(f),(8,24),0,.7,(0,0,200),2); I.append(g)
I+=[np.zeros_like(I[0])]*(-len(I)%n); cv2.imwrite(out,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,88])
