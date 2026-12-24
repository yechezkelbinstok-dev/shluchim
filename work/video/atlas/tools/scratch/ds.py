import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
c,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=film.Film(c); p=None; D=F.date.astype('datetime64[ms]').astype('datetime64[h]')
for f in range(a,min(b,len(F.date))):
    if F.DS[f]!=p: print(f,F.DS[f],D[f]); p=F.DS[f]
