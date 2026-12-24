# countries whose spot is well inside the picture for six seconds or more and whose name is not up:  missing.py CLIPS
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,countries as co,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
for clip in sys.argv[1].split(','):
    F=film.Film(clip); N=len(F.date); G=30; fr=np.arange(0,N,G); V=[F.view(int(f)) for f in fr]; D=[F.DS[int(f)] for f in fr]; iso=np.datetime64('1970-01-01','ms')+F.date[fr].astype('timedelta64[ms]')
    for k,n in enumerate(F.N):
        a,b=np.datetime64(n[0] or '1700-01-01','ms'),np.datetime64(n[1] or '2100-01-01','ms'); w=max(F.w(t,'m',n[5],n[6]) for t in n[2].split('\n')); on=np.zeros(len(fr),bool)
        for r in F.PC.get(k,[]): on|=(fr>=r[0])&(fr<=r[1])
        P=np.array([v(np.array([n[3:5]],float))[0] for v in V]); inn=(iso>=a)&(iso<b)&(P[:,0]>w/2+14)&(P[:,0]<1906-w/2)&(P[:,1]>40)&(P[:,1]<1040); bad=inn&~on; s=None
        for i in range(len(bad)+1):
            if i<len(bad) and bad[i]: s=i if s is None else s
            elif s is not None:
                if (i-s)*G>=360: j=(s+i)//2; print(clip,n[2].replace('\n',' '),f'{fr[s]}-{fr[i-1]} {(i-s)*G/60:.0f}s',str(iso[s])[:10],'at',P[j].round().astype(int),'scale',round(float(F.sc[fr[j]]),2),flush=True)
                s=None
    print(clip,'done',flush=True)
