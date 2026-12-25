# full.py CODEDIR MAPDIR OUT.jpg CLIP:FRAME [X0 Y0 X1 Y1 [SCALE]]: one finished picture at full size, or a part of it
import sys; C,MAP,out,q,*r=sys.argv[1:]; sys.path.insert(0,C); import film,numpy as np,cv2; c,f=q.split(':'); f=int(f); F=film.Film(c); v=cv2.VideoCapture(f'{MAP}/{c}.{f//500*500:05d}.mp4'); v.set(1,f%500); g=np.ascontiguousarray(F.draw(f,under=v.read()[1]))[...,:3]
if r: x0,y0,x1,y1=map(int,r[:4]); k=float((r[4:] or [1])[0]); g=cv2.resize(g[y0:y1,x0:x1],None,fx=k,fy=k,interpolation=2)
cv2.imwrite(out,g,[1,92])
