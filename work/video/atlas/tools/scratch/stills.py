# stills.py OUT.jpg CLIP FRAME... : whole pictures with names, small, on one sheet
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import cv2,film,numpy as np
c=sys.argv[2]; F=film.Film(c); I=[]
for f in map(int,sys.argv[3:]):
    m=F.draw(f) if hasattr(F,'draw') else F.frame(f); I.append(cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA))
k=2; I+=[np.full_like(I[0],255)]*(-len(I)%k); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]),[cv2.IMWRITE_JPEG_QUALITY,88])
