import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,cv2
film.Film.plan=lambda s:(setattr(s,'P',{}),setattr(s,'PC',{}))
F=film.Film(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); p=None
for f in range(a,b):
    g=cv2.cvtColor(F.draw(f)[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)
    if p is not None: print(f-a,'cam px',round(float(np.hypot(*(F.ck[f]-F.ck[f-1]))*F.sc[f]),3),'zoom px',round(float((F.sc[f]/F.sc[f-1]-1)*960),3),'diff',round(float(np.abs(g-p).mean()),3),'max',int(np.abs(g-p).max()),flush=True)
    p=g
