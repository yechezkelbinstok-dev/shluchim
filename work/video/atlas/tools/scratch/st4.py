import cv2,sys,numpy as np
S='/tmp/claude-0/s/744041121381/scratchpad'; c=sys.argv[2]; I=[]
for q in sys.argv[3:]:
    f=int(q); v=cv2.VideoCapture(f'{S}/map/{c}.{f//500*500:05d}.mp4'); v.set(1,f%500); g=cv2.resize(v.read()[1],(640,360),interpolation=cv2.INTER_AREA); cv2.putText(g,q,(8,352),0,.6,(0,0,0),1,16); I.append(g)
I+=[np.zeros_like(I[0])]*(-len(I)%3); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]))
