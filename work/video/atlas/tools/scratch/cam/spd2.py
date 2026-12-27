# spd2.py: speeds before (HEAD's film.py and room.json) and now, side by side, every 50 frames where they differ
import sys,json,subprocess,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in sys.argv[1:]:
    F=film.Film(c); v=np.r_[0,np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]*60]; np.save(f'/dev/shm/spd_{c}_{film.HERE.split("/")[-1] if hasattr(film,"HERE") else "x"}.npy',np.stack([v,F.sc]))
    print(c,len(v),round(v.max()))
