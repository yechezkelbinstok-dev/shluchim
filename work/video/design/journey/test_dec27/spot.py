# where places (lon,lat) stand on the picture: python3 spot.py CLIP F,F NAME:LON,LAT ...
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film, prep_common as pc
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1])
for f in [int(v) for v in sys.argv[2].split(',')]:
    o={}
    for q in sys.argv[3:]: n,p=q.split(':'); o[n]=[int(v) for v in s.view(f)(np.atleast_2d(np.array(pc.ll2(*[float(v) for v in p.split(',')],s.area),float).ravel()))[0]]
    print(f,round(float(s.sc[f]),2),o)
