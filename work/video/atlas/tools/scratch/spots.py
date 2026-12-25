import cv2,numpy as np,os,sys
S='/tmp/claude-0/s/744041121381/scratchpad'; P=lambda c: next(p for p in (f'{S}/rev19/{c}.mp4',f'{S}/rev18/{c}.mp4') if os.path.exists(p)); o=[]
for q in sys.argv[2:]:
    c,f=q.split(':'); v=cv2.VideoCapture(P(c)); v.set(1,int(f)); g=cv2.resize(v.read()[1],(860,484),interpolation=3); cv2.putText(g,q,(8,474),0,.6,(0,0,255),2); o.append(g)
while len(o)%3: o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)]),[1,90])
