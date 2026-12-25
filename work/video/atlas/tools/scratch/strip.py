import sys,cv2,numpy as np
d,out,c,a,b,st,n=sys.argv[1:8]; a,b,st,n=map(int,(a,b,st,n)); v=cv2.VideoCapture(f'{d}/{c}.mp4'); o=[]
for f in range(a,b,st):
    v.set(1,f); ok,g=v.read()
    if not ok: break
    g=cv2.resize(g,(640,360),interpolation=3); cv2.putText(g,f'{f}',(6,350),0,.5,(0,0,255),1); o.append(g)
while len(o)%n: o.append(o[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,88])
