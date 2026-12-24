import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
F=film.Film(sys.argv[1]); print([k for k in F.__dict__ if k in('ck','sc','rot','raw','map','t','fr','dist','date')])
import numpy as np
for f in range(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])): print(f,np.round(F.ck[f],1),round(float(F.sc[f]),3),round(float(F.dist[f]),1),str(F.DS[f][1]))
