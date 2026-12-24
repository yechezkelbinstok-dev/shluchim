import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]); p=None; D=[]
while True:
    ok,f=c.read()
    if not ok: break
    g=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(480,270),interpolation=cv2.INTER_AREA).astype(np.float32)
    if p is not None: D.append(np.abs(g-p).mean())
    p=g
D=np.array(D); m=np.array([np.median(D[max(0,i-6):i+7]) for i in range(len(D))]); r=D/(m+.05); print(len(D),'jumps',[(int(i),round(float(D[i]),2),round(float(m[i]),2)) for i in np.where((r>1.8)&(D>.4))[0]][:20])
