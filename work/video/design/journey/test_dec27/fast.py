import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); v=np.hypot(*np.diff(s.ck,axis=0).T)*s.sc[1:]*60; z=np.abs(np.diff(np.log(s.sc)))*60; L=float(sys.argv[2]) if len(sys.argv)>2 else 300
i=np.flatnonzero(v>L); 
if len(i): 
    for g in np.split(i,np.flatnonzero(np.diff(i)>5)+1): print('camera',g[0],g[-1],round(v[g].max()))
print('zoom max',round(z.max(),2),int(z.argmax()))
