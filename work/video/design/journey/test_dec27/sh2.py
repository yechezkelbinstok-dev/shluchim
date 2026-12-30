# contact sheet: python3 sh2.py DIR COLS OUT.jpg F,F,... [WIDTH]
import cv2,sys,numpy as np
d,n,o,f=sys.argv[1],int(sys.argv[2]),sys.argv[3],[int(x) for x in sys.argv[4].split(',')]; w=int(sys.argv[5]) if len(sys.argv)>5 else 960
q=[cv2.resize(cv2.imread(f'{d}/alter_{k:05d}.jpg'),(w,w*9//16),interpolation=cv2.INTER_AREA) for k in f]
for i,k in zip(q,f): cv2.putText(i,str(k),(w-90,20),0,.55,(0,0,200),1,16)
while len(q)%n: q.append(q[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(q[i:i+n]) for i in range(0,len(q),n)]),[1,90])
