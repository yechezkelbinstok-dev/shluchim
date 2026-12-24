# swing.py CLIP...: where the camera goes nearer and out again (or out and in again) within 14 s: frames of the turn before, the turn, the turn after, scales
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in sys.argv[1:]:
    F=film.Film(c); l=np.log(F.sc); T=[0]; up=0
    for f in range(1,len(l)):                                        # turns bigger than 12 per cent
        if up>=0 and l[f]>l[T[-1]] and up==1 or (up==-1 and l[f]<l[T[-1]]): T[-1]=f
        elif abs(l[f]-l[T[-1]])>.12: up=1 if l[f]>l[T[-1]] else -1; T.append(f)
    for a,b,d in zip(T,T[1:],T[2:]):
        g=np.nonzero(np.abs(l[a:b]-l[a])<.01)[0]; a2=a+g[-1] if len(g) else a; h=np.nonzero(np.abs(l[b:d]-l[d])<.01)[0]; d2=b+h[0] if len(h) else d
        if d2-a2<840: print(c,'from',a2,'%.2f'%F.sc[a],'turn',b,'%.2f'%F.sc[b],'to',d2,'%.2f'%F.sc[d],str(F.DS[b][1]))
