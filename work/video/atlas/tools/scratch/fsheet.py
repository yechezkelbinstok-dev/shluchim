# fsheet.py FILE.mp4 OUT FROM TO STEP [cols] [rows]: pictures of the finished video, sheets OUT0.jpg OUT1.jpg ...
import sys,cv2,numpy as np; f,out,a,b,st=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); n=int(sys.argv[6]) if len(sys.argv)>6 else 5; m=int(sys.argv[7]) if len(sys.argv)>7 else 5; v=cv2.VideoCapture(f); W=2560//n; H=round(W*9/16); I=[]; k=0; v.set(1,a); i=a
def put():
    global I,k
    if I: I+=[np.zeros_like(I[0])]*(-len(I)%n); cv2.imwrite(f'{out}{k}.jpg',np.vstack([np.hstack(I[j:j+n]) for j in range(0,len(I),n)]),[1,88]); I=[]; k+=1
while i<b:
    ok,g=v.read()
    if not ok: break
    g=cv2.resize(g,(W,H),interpolation=3); cv2.putText(g,str(i),(W-70,H-8),0,.5,(0,0,210),1,16); I.append(g); i+=1
    if len(I)==n*m: put()
    for _ in range(st-1): v.grab(); i+=1
put(); print(k)
