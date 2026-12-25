import sys,cv2,numpy as np
d,out,x0,y0,x1,y1,k,*r=sys.argv[1:]; x0,y0,x1,y1=map(int,(x0,y0,x1,y1)); k=float(k); o=[]
for q in r:
    c,f=q.split(':'); v=cv2.VideoCapture(f'{d}/{c}.mp4'); v.set(1,int(f)); g=v.read()[1][y0:y1,x0:x1]; g=cv2.resize(g,None,fx=k,fy=k,interpolation=2 if k>1 else 3); cv2.putText(g,q,(8,g.shape[0]-10),0,.6,(0,0,255),2); o.append(g)
n=4
while len(o)%n: o.append(o[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,90])
