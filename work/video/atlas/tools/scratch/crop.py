# crop.py OUT VIDEO:frame:x:y ... : 640x360 crops around x,y at full size, 3 in a row
import cv2,sys,numpy as np
I=[]
for q in sys.argv[2:]:
    v,f,x,y=q.rsplit(':',3); f,x,y=int(f),int(x),int(y); c=cv2.VideoCapture(v); c.set(1,f); g=c.read()[1]; x0=min(max(0,x-320),1280); y0=min(max(0,y-180),720); g=g[y0:y0+360,x0:x0+640].copy(); cv2.putText(g,str(f),(8,350),0,.6,(0,0,200),1,16); I.append(g)
I+=[np.zeros_like(I[0])]*(-len(I)%3); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[1,93])
