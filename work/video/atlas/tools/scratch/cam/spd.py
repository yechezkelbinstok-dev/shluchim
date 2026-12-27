# spd.py CLIP...: how fast the camera goes: the fastest places
import sys,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in sys.argv[1:]:
    F=film.Film(c); v=np.r_[0,np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]*60]; z=np.r_[0,np.abs(np.diff(np.log(F.sc)))*60*420]; w=v+0*z; o=[]
    for f in range(0,len(w),200): k=f+int(w[f:f+200].argmax()); o.append((round(w[k]),k,round(z[k])))
    print(c,len(w),sorted(o,reverse=True)[:7])
