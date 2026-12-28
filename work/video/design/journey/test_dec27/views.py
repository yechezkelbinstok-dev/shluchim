# the standing views and the captions of a stretch: python3 views.py CLIP FROM TO
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
c,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=film.Film(c); cam=s.cam; sc=s.sc
mv=np.r_[0,np.abs(np.diff(np.log(sc)))*3000+np.hypot(*np.diff(s.ck,axis=0).T)*sc[1:]]>.05
f=A; out=[]
while f<B:
    g=f
    while g<B and mv[g]==mv[f]: g+=1
    if g-f>12 or not mv[f]: out.append((f,g,'moves' if mv[f] else 'STANDS',round(float(sc[f]),2),round(float(sc[min(g,len(sc)-1)-1]),2),s.date[f] if isinstance(s.date[f],str) else str(s.date[f])))
    f=g
[print(*o) for o in out]
for q in s.C['captions']:
    if A<=q['f0']<B: print('  cap',int(q['f0']),int(q['f1']),q['text'][:110])
