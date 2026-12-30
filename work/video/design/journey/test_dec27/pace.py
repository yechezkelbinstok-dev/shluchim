# how fast his dot goes on each ride, on the picture: python3 pace.py CLIP FROM TO
import sys,os; sys.path.insert(0,os.getcwd()); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
s=film.Film(sys.argv[1]); a,b=map(int,sys.argv[2:4]); X=np.array([np.atleast_2d(s.at_d(s.dist[f])[0])[0] for f in range(a,b)]); km=np.hypot(*np.diff(X,axis=0).T); px=km*s.sc[a+1:b]; on=px>.06; e=np.flatnonzero(np.diff(np.r_[0,on.astype(int),0]))
for i,j in zip(e[::2],e[1::2]):
    if px[i:j].sum()>20: print(a+i,a+j,'frames',j-i,'km',int(km[i:j].sum()),'px',int(px[i:j].sum()),'average px/s',int(px[i:j].mean()*60),'top',int(px[i:j].max()*60),'km/s',int(km[i:j].mean()*60))
