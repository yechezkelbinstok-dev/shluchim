# where the unhooking changes a road: hk.py CLIP...
import sys,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,prep_common as pc
AR="east"
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}; inv=None; U=film.unhook
from scipy.spatial import cKDTree
def f(P,d,*a,**kw):
    A,e=U(P,d,*a,**kw)
    if len(A)!=len(P) or not np.allclose(A,P):
        t=cKDTree(film.Film.dense(None,A) if False else A); D,_=t.query(P); i=np.nonzero(D>1)[0]; g=np.split(i,np.nonzero(np.diff(i)>5)[0]+1) if len(i) else []
        for q in g:
            m=P[q[len(q)//2]]; print('   cut',round(float(D[q].max()),1),'km off at',tuple(round(float(v),2) for v in pc.tr(AR)[1].transform(m[0]*1000,-m[1]*1000)))
    return A,e
film.unhook=f
for c in sys.argv[1:]: AR='east' if c not in ('rr1930','poland','france','chicago','paris') else 'west'; print(c); F=film.Film(c)
