import cv2,numpy as np,sys
F=sys.argv[2:]; I=[cv2.resize(cv2.imread(f),(960,540),interpolation=cv2.INTER_AREA) for f in F]
if len(I)%2: I.append(np.zeros_like(I[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]),[1,88])
