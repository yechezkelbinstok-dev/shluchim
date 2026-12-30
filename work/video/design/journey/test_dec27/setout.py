# when his dot sets out and arrives, beside the captions and the camera: python3 setout.py CLIP FROM TO
import sys,os; sys.path.insert(0,os.getcwd()); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
F=film.Film(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); d=F.dist; E=[]
for g in F.C['legs']:
    m=np.nonzero((d>g['d0']+.02)&(d<g['d1']-.02))[0]
    if not len(m) or m[0]>b or m[-1]<a: continue
    x=np.array([F.at_d(q)[0] for q in d[m[0]:m[-1]+1]]); px=np.hypot(*(x-x[0]).T)*F.sc[m[0]:m[-1]+1]; v=m[0]+int(np.argmax(px>4)); r=np.hypot(*(x-x[-1]).T)*F.sc[m[0]:m[-1]+1]; w=m[0]+int(np.argmax(r<4))
    E+=[(m[0],f"   leg {g['d0']:.0f}-{g['d1']:.0f} sets out (4 px away at {v})"),(m[-1],f'   there (within 4 px at {w})')]
for q in F.C['captions']:
    if a<=q['f0']<b: E+=[(int(q['f0']),'>> '+q['text'][:70]),(int(q['f1']),'<< '+q['text'][:30])]
z=np.abs(np.diff(np.log(F.sc)))>2e-4; e=np.flatnonzero(np.diff(np.r_[0,z[a:b].astype(int),0]))+a
for i,j in zip(e[::2],e[1::2]):
    if j-i>8: E+=[(i,'      camera zooms %.2f -> %.2f'%(F.sc[i],F.sc[min(j,len(F.sc)-1)])),(j,'      zoom ends')]
for f,t in sorted(E): print(f,round(f/60,1),t)
