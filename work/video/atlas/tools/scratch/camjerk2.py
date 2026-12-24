# camjerk2.py CLIP...: camjerk.py's measure on the film's own camera (after flow.py and camera.py)
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); sys.path.insert(0,'/home/user/shetachim/work/video/atlas/tools'); import film,camjerk,numpy as np
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in sys.argv[1:]:
    F=film.Film(c); q=np.c_[F.ck,F.sc,np.zeros(len(F.sc))]; v=camjerk.flow({'frames':{'cam':q}}); k=6; a=np.hypot(*(v[:,k:]-v[:,:-k]).transpose(2,0,1)).max(0); out=[]
    for f in np.nonzero(a>70)[0]:
        if out and f-out[-1][1]<30: out[-1][1]=f; out[-1][2]=max(out[-1][2],a[f])
        else: out.append([f,f,a[f]])
    print(c,len(q),'fastest',round(float(np.hypot(*v[0].T).max())),'|',', '.join(f'{x}-{y+k}: {z:.0f}' for x,y,z in out),flush=True)
