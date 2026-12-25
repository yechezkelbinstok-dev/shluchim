# drawn.py CODEDIR OUT.jpg X0 Y0 X1 Y1 SCALE CLIP:FRAME...: frames drawn afresh, map and all (before the map's pieces are drawn again), a part of each, 4 a row
import sys; C,out,*r=sys.argv[1:]; sys.path.insert(0,C); import film,numpy as np,cv2; x0,y0,x1,y1=map(int,r[:4]); k=float(r[4]); F={}; o=[]
for q in r[5:]:
    c,f=q.split(':'); f=int(f); F[c]=F.get(c) or film.Film(c); g=np.ascontiguousarray(np.asarray(F[c].draw(f)))[...,:3][y0:y1,x0:x1]; g=cv2.resize(np.ascontiguousarray(g),None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else 2); cv2.putText(g,q,(8,g.shape[0]-10),0,.7,(0,0,255),2); o.append(g)
while len(o)%4 and len(o)>4: o.append(o[0]*0)
n=min(4,len(o)); cv2.imwrite(out,np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,90])
