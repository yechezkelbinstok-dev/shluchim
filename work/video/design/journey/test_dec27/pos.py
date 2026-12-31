import sys; sys.path.insert(0,'.'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); G={v[0]:v[1:3] for v in s.T}
for f in map(int,sys.argv[2].split(',')):
    V=s.view(f); print(f,round(float(s.sc[f]),2),{n:[int(z) for z in V(np.atleast_2d(np.array(G[n],float)))[0]] for n in sys.argv[3].split(',') if n in G})
