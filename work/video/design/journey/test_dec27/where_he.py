# where he is: python3 where_he.py CLIP FROM TO -> when he moves, from which town to which
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; c,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=film.Film(c); mv=np.r_[0,np.abs(np.diff(s.dist))]>.004; T=[(t[0],np.array(t[1:3],float)) for t in s.T]
near=lambda f:min(((np.hypot(*(p-s.at_d(s.dist[f])[0])),n) for n,p in T))
f=A
while f<B:
    g=f
    while g<B and mv[g]==mv[f]: g+=1
    if mv[f] and g-f>10: print(' ',f,g,near(f)[1],'->',near(g-1)[1],'%.0f km'%abs(s.dist[g-1]-s.dist[f]))
    f=g
