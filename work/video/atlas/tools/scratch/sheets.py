# sheets.py VIDEO OUTPREFIX STEP [FROM TO]: contact sheets of a video, a picture every STEP frames, 30 on a sheet, the frame's number on each; reads it once from start to end
import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1]); o=sys.argv[2]; st=int(sys.argv[3]); a,b=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,int(c.get(7))); c.set(1,a) if a else 0; I=[]; k=0
def put():
    global I,k
    if not I: return
    I+= [np.zeros_like(I[0])]*(30-len(I)); cv2.imwrite(f'{o}{k:02d}.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,30,5)]),[1,88]); I=[]; k+=1
for f in range(a,b):
    if (f-a)%st: 
        if not c.grab(): break
        continue
    ok,g=c.read()
    if not ok: break
    g=cv2.resize(g,(640,360),interpolation=cv2.INTER_AREA); cv2.putText(g,str(f),(560,352),0,.5,(0,0,160),1,16); I.append(g)
    if len(I)==30: put()
put(); print(k,'sheets')
