import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; film.Film.plan=lambda s:None
F=film.Film(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); p=None
for f in range(a,b,int(sys.argv[4])): print(f, np.round(F.ck[f],1), round(float(F.sc[f]),4), str(np.datetime64(int(F.date[f]),'ms'))[:10])
