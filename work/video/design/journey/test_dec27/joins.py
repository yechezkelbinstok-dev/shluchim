# every join of two pieces, from the pieces themselves: the change over the join against the changes beside it: python3 joins.py CLIP FIRST LAST   (a flicker of the map shows here)
import cv2,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1); import os; P=os.environ.get('PIECES','/tmp/claude-0/s/744041121381/scratchpad/ex_out4/pieces/'); c,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
g=lambda f:cv2.cvtColor(f[170:],cv2.COLOR_BGR2GRAY).astype(np.float32)
def two(n,k):
    v=cv2.VideoCapture(f'{P}{c}.{n:05d}.mp4'); v.set(1,k); return [g(v.read()[1]) for _ in range(3)]
def one(n):
    L=int(cv2.VideoCapture(f'{P}{c}.{n-500:05d}.mp4').get(7)); F=two(n-500,L-3)+two(n,0); d=[round(float(np.abs(a-b).mean()),2) for a,b in zip(F,F[1:])]; return n,d,'  <-- FLICKER' if d[2]>max(d[1],d[3])*1.6+1.5 else ''
with ThreadPoolExecutor(3) as e:
    for n,d,s in e.map(one,range(A+500,B+1,500)): print(n,d,s)
