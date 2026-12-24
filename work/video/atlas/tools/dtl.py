import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}; film.co.PUSH=[]
c,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); F=film.Film(c); l=None
for f in range(int(a*60),min(int(b*60),len(F.date)),6):
    q=(F.DS[f][1],round(F.dist[f]-F.dist[max(0,f-6)],1)>0, round(float(F.sc[f]),2))
    if q[:2]!=(l or q)[:2] or l is None: print(round(f/60,1),str(np.datetime64(int(F.date[f]),'ms'))[:10],q)
    l=q
