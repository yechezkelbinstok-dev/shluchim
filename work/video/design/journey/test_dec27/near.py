# where a few towns are on the picture while the camera stands: python3 near.py CLIP F,F NAME ...
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); G={v[0]:v[1:3] for v in s.T}
for f in map(int,sys.argv[2].split(',')):
    V=s.view(f); print(f,{n:[int(v) for v in V(np.atleast_2d(np.array(G[n],float)))[0]] for n in sys.argv[3:]})
