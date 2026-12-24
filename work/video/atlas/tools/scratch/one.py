# full frames without names, cut to a window: one.py OUT.jpg CLIP X Y W H FRAME...
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,cv2
film.Film.plan=lambda s:None
out,c,x,y,w,h=sys.argv[1:7]; x,y,w,h=map(int,(x,y,w,h)); F=film.Film(c); F.P={}; F.PC={}; I=[]
for f in map(int,sys.argv[7:]): I.append(np.ascontiguousarray(F.draw(f)[y:y+h,x:x+w]))
cv2.imwrite(out,np.hstack(I),[1,95])
