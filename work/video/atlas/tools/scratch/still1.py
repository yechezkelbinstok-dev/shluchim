# still1.py CODEDIR MAPDIR OUT.jpg CLIP:FRAME[:x:y] ... : finished pictures at full size (crops 960x540 around x,y, two in a row; none: the whole)
import sys; C,MAP,out=sys.argv[1:4]; sys.path.insert(0,C); import film,numpy as np,cv2; cv2.setNumThreads(1); FF={}; I=[]
for q in sys.argv[4:]:
    c,f,*p=q.split(':'); f=int(f); F=FF.get(c) or FF.setdefault(c,film.Film(c)); v=cv2.VideoCapture(f'{MAP}/{c}.{f//500*500:05d}.mp4'); v.set(1,f%500); u=v.read()[1]; g=np.ascontiguousarray(F.draw(f,under=u))[...,:3].copy()
    if p: x,y=map(int,p); x0=min(max(0,x-480),960); y0=min(max(0,y-270),540); g=g[y0:y0+540,x0:x0+960].copy()
    cv2.putText(g,q,(10,g.shape[0]-10),0,.6,(0,0,200),1,16); I.append(g)
if len(I)>1: I+=[np.zeros_like(I[0])]*(len(I)%2); cv2.imwrite(out,np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]),[1,93])
else: cv2.imwrite(out,I[0],[1,95])
