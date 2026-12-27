# tryseen.py CLIP W H LO HI "NAME@FRAME:x,y;..." OVERRIDE...   OVERRIDE = '.' or a,x,y,k/... (existing entry a) or +a-b,x,y,k (new entry)
import sys,json,copy,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
R0=json.load(open('/home/user/shetachim/work/video/atlas/room.json')); load=json.load; cur=[None]
film.json.load=lambda f,*a,**k: (load(f,*a,**k),cur[0])[1] if getattr(f,'name','').endswith('room.json') else load(f,*a,**k)
clip,w,h,lo,hi=sys.argv[1],*map(float,sys.argv[2:4]),*map(int,sys.argv[4:6])
def mk(t):
    R=copy.deepcopy(R0)
    if t!='.':
        for e in t.split('/'):
            a,x,y,k=e.split(',')
            if a[0]=='+': s,b=map(int,a[1:].split('-')); R[clip]=sorted(R[clip]+[[s,b,float(x or 0),float(y or 0),float(k or 1)]]); continue
            q=[v for v in R[clip] if v[0]==int(a)][0]
            for i,v in ((2,x),(3,y),(4,k)):
                if v: q[i]=float(v)
    cur[0]=R; return film.Film(clip)
F=mk('.'); P=[]
for t in sys.argv[6].split(';'):
    m,q=t.split('@'); f,q=q.split(':'); f=int(f); x,y=map(float,q.split(',')); a,b=np.cos(F.cam[f,3])*F.sc[f],np.sin(F.cam[f,3])*F.sc[f]; r=a*a+b*b; P.append((m,f,F.ck[f]+np.array([(a*(x-960)+b*(y-540))/r,(-b*(x-960)+a*(y-540))/r])))
for t in sys.argv[7:]:
    F=mk(t); a,b=np.cos(F.cam[:,3])*F.sc,np.sin(F.cam[:,3])*F.sc; v=np.r_[0,np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]*60][lo:hi]; print('==',t,'max speed',round(v.max()),'at',lo+int(v.argmax()),'scale min',round(F.sc[lo:hi].min(),2))
    for m,f,p in P:
        d=p-F.ck; X,Y=960+a*d[:,0]-b*d[:,1],540+b*d[:,0]+a*d[:,1]; on=(X>-w/2)&(X<1920+w/2)&(Y>-h/2)&(Y<1080+h/2); e=np.diff(np.r_[0,on.astype(int),0]); print(f'  {m:4s} at {f} ({X[f]:.0f},{Y[f]:.0f})',' '.join(f'{i}-{j}' for i,j in zip(np.nonzero(e==1)[0],np.nonzero(e==-1)[0]) if j>lo and i<hi))
