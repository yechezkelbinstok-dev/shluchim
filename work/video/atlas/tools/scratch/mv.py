# how the picture moves: frame to frame shift of the ground (phase correlation, px) - stutters show as jumps of it
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]); p=None; R=[]; w=cv2.createHanningWindow((960,540),cv2.CV_32F)
while True:
    ok,f=c.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(f,(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)
    if p is not None: (x,y),r=cv2.phaseCorrelate(p,g,w); R.append((x*2,y*2,r,float(np.abs(g-p).mean())))
    p=g
R=np.array(R); np.save(sys.argv[2],R); v=np.hypot(R[:,0],R[:,1]); print(len(R),'max shift',v.max().round(2)); d=np.hypot(*np.diff(R[:,:2],axis=0).T); i=np.argsort(-d)[:12]; print('biggest changes of shift (frame, px)',[(int(k),round(float(d[k]),2)) for k in sorted(i)])
