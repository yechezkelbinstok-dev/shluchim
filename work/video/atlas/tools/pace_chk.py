import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.Film.plan=lambda s:None; film.at.Atlas=lambda a:None
for c in sys.argv[1:]:
    F=film.Film(c); n=len(F.date); p=np.array([F.at_d(d)[0] for d in F.dist]); v=np.hypot(*np.diff(p,axis=0).T)*F.sc[1:]*60; cam=np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]*60
    print(c,'old',round(len(F.C['frames']['date'])/60),'s new',round(n/60),'s; new lines',len(F.new),'of',len(F.C['legs']),'; dot max',round(v.max()) if len(v) else 0,'cam max',round(cam.max()),'zoom max',round(float(np.abs(np.diff(np.log(F.sc))).max()*60),2),flush=True)
