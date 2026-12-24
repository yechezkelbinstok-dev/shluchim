# how the front moves on the picture: for each frame the ground changing hands (px) and the furthest it goes in one frame (px), jumps ahead of the line
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,fronts as fr,cv2
from scipy.ndimage import distance_transform_edt as edt
c,w,a,b,st=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
film.at.Atlas=lambda a:None; film.co.PUSH=[]; W=film.FRONTS; film.FRONTS={}; film.Film.plan=lambda s:None; F=film.Film(c); FR=fr.Front(w,F.date.astype(float)); L={}; last=None; R=[]
for f in range(a,b,st):
    m=[(p>0)&L.setdefault(o,fr.land(FR.G,FR.on,o)) for p,_,o in FR.w['held'](FR.Z,min(FR.t[f],FR.b))]; k=F.cam[f][2] if F.cam.shape[1]>2 else 0
    if last is not None:
        g=0;q=0
        for u,v in zip(m,last):
            n=(u&~v); l=(v&~u); 
            if n.any() and v.any(): q=max(q,edt(~v)[n].max()*2)
            if l.any() and u.any(): q=max(q,edt(~u)[l].max()*2)
            g+=(n.sum()+l.sum())*4
        R.append((f,str(np.datetime64(int(FR.t[f]*864e5),'ms'))[:10],int(g/st),round(q/st,1)))
    last=m
print('scale',F.cam[a][2]); 
for r in R: print(*r)
