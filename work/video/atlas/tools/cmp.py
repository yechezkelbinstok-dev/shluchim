# the new drawing against the old one: cmp.py CLIP F...   (each F and the two frames after it)
import sys,time,numpy as np,importlib,subprocess
if sys.argv[1] in ('old','new'):
    d={'old':'/tmp/claude-0/s/744041121381/scratchpad/frozen1','new':'/home/user/shetachim/work/video/atlas'}[sys.argv[1]]; sys.path.insert(0,d); import film
    F=film.Film(sys.argv[2]); o=[]
    for f in map(int,sys.argv[4:]):
        for g in (f,f+1,f+2): t=time.time(); im=F.draw(g)[...,:3].copy(); o.append(im); print(sys.argv[1],g,round(time.time()-t,3),flush=True)
    np.save(sys.argv[3],np.array(o))
else:
    c=sys.argv[1]; P=[subprocess.Popen([sys.executable,__file__,k,c,f'/dev/shm/{k}.npy',*sys.argv[2:]],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True) for k in ('old','new')]; O=[p.communicate()[0] for p in P]
    a,b=[[l for l in o.split('\n') if l[:3] in ('old','new')] for o in O]; A,B=np.load('/dev/shm/old.npy',mmap_mode='r'),np.load('/dev/shm/new.npy',mmap_mode='r')
    for x,y,i,j in zip(a,b,A,B): d=np.abs(i.astype(int)-j); print(x.split()[1],x.split()[2],y.split()[2],'max',d.max(),'mean',round(float(d.mean()),4),'over 2:',int((d>2).sum()))
