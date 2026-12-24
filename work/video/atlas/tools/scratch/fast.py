import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
F=film.Film(sys.argv[1]); v=np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]*60; b=np.nonzero(v>300)[0]; o=[]
for f in b:
    if o and f-o[-1][1]<30: o[-1][1]=f
    else: o.append([f,f])
print([(x,y,round(float(v[x:y+1].max())),str(np.datetime64(int(F.date[x]),'ms'))[:10],round(float(F.sc[x]),2)) for x,y in o])
