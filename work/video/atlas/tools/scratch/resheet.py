# resheet.py PREFIX N OUT: every second picture of the 50-step sheets, 30 on a sheet
import cv2,sys,numpy as np
I=[]; k=0
def put():
    global I,k
    if I: I+=[np.zeros_like(I[0])]*(30-len(I)); cv2.imwrite(f'{sys.argv[3]}{k:02d}.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,30,5)]),[1,88]); I=[]; k+=1
n=0
for s in range(int(sys.argv[2])):
    g=cv2.imread(f'{sys.argv[1]}{s:02d}.jpg')
    for j in range(30):
        if n%2==0: y,x=divmod(j,5); I.append(g[y*360:y*360+360,x*640:x*640+640].copy())
        n+=1
        if len(I)==30: put()
put(); print(k)
