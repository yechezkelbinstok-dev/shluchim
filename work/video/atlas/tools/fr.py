# frames at dates: fr.py CLIP DATE...
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}; F=film.Film(sys.argv[1])
for d in sys.argv[2:]: f=int(np.searchsorted(F.date,np.datetime64(d,'ms').astype(np.int64))); print(d,f,'scale',round(float(F.sc[min(f,len(F.sc)-1)]),2))
