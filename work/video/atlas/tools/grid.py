import sys,cv2,numpy as np
o,*f=sys.argv[1:]; I=[cv2.imread(x) for x in f]; I+= [np.zeros_like(I[0])]*(len(I)%2)
g=np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]); cv2.imwrite(o,cv2.resize(g,None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA))
