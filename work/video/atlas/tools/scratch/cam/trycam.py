# trycam.py: several values for room.json entries of one clip, and the top speeds
import sys,json,copy,numpy as np,time; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
R0=json.load(open('/home/user/shetachim/work/video/atlas/room.json')); load=json.load; cur=[None]
def ld(f,*a,**k):
    r=load(f,*a,**k); return cur[0] if getattr(f,'name','').endswith('room.json') else r
film.json.load=ld
clip,lo,hi=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
for t in sys.argv[4:]:
    R=copy.deepcopy(R0)
    for e in t.split('/'):
        a,x,y,k=e.split(','); q=[v for v in R[clip] if v[0]==int(a)][0]
        if x: q[2]=float(x)
        if y: q[3]=float(y)
        if k: q[4]=float(k)
    cur[0]=R; F=film.Film(clip); v=np.r_[0,np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]*60][lo:hi]; print(t,'max',round(v.max()),'at',lo+int(v.argmax()),flush=True)
