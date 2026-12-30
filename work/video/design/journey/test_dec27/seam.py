import cv2,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
def one(n):
    c=cv2.VideoCapture(sys.argv[1]); c.set(cv2.CAP_PROP_POS_FRAMES,n-3); F=[]
    for _ in range(6):
        ok,f=c.read(); F.append(cv2.cvtColor(f[140:],cv2.COLOR_BGR2GRAY).astype(np.float32))
    d=[round(float(np.abs(a-b).mean()),2) for a,b in zip(F,F[1:])]
    s=[tuple(round(v,2) for v in cv2.phaseCorrelate(a,b)[0]) for a,b in zip(F,F[1:])]
    return n,d,s
with ThreadPoolExecutor(3) as e:
    for n,d,s in e.map(one,range(int(sys.argv[2]) if len(sys.argv)>2 else 500,int(cv2.VideoCapture(sys.argv[1]).get(7))-5,500)): print(n,'change',d,'shift',s)
