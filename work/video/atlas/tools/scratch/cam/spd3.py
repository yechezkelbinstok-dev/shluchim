import sys,numpy as np; sys.path.insert(0,sys.argv[1]); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in sys.argv[3:]:
    F=film.Film(c); x=np.array([[0,0],[-800,-430],[800,-430],[-800,430],[800,430]],float); s=F.sc[:-1,None]; n=F.sc[1:,None]; o=[]
    for px,py in x:
        gx=F.ck[:-1,0]+px/F.sc[:-1]; gy=F.ck[:-1,1]+py/F.sc[:-1]; o.append(np.hypot((gx-F.ck[1:,0])*F.sc[1:]-px,(gy-F.ck[1:,1])*F.sc[1:]-py)*60)
    v=np.r_[0,np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]*60]; np.save(f'/dev/shm/{sys.argv[2]}_{c}.npy',np.stack([v,F.sc,np.r_[0,np.max(o,0)],F.ck[:,0],F.ck[:,1]]))
