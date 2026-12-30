# two versions of a clip side by side: which frames and where they differ: python3 cmpv.py OLD NEW STEP FROM TO
import sys,cv2,numpy as np
a,b=cv2.VideoCapture(sys.argv[1]),cv2.VideoCapture(sys.argv[2]); k,A,B=map(int,sys.argv[3:6]); a.set(1,A); b.set(1,A); o=None
for f in range(A,B):
    ga=a.grab(); gb=b.grab()
    if (f-A)%k: continue
    x,y=a.retrieve()[1],b.retrieve()[1]; d=cv2.absdiff(cv2.GaussianBlur(x,(5,5),0),cv2.GaussianBlur(y,(5,5),0)).max(2)>14; d=cv2.dilate(d.astype(np.uint8),np.ones((25,45))); n,_,s,_=cv2.connectedComponentsWithStats(d); q=sorted([tuple(int(v) for v in r[:4]) for r in s[1:] if r[4]>1400],key=lambda r:-r[2]*r[3])[:6]; print(f,q)
