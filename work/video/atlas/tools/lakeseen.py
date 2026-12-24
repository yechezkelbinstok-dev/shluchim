import sys,pickle; sys.path.insert(0,'/tmp/claude-0/s/744041121381/scratchpad/frozen2'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
c=sys.argv[1]; F=film.Film(c); N=len(F.date); L=pickle.load(open('/tmp/claude-0/s/744041121381/scratchpad/atlas/west/lakes_new.pkl','rb')); A=np.zeros(N); big={}
for f in range(0,N,10):
    V=F.view(f); s=F.sc[f]; t=0
    for ar,lo,la,mn,mx in L:
        if ar*s*s<40: continue
        x,y=V(np.array([(mn[0]+mx[0])/2,(mn[1]+mx[1])/2]))
        if -20<x<1940 and -20<y<1100: t+=ar*s*s; big[(lo,la)]=max(big.get((lo,la),0),round(ar*s*s))
    A[f:f+10]=t
print(N,'seen on',int((A>0).sum()),{k:v for k,v in sorted(big.items(),key=lambda q:-q[1])[:25]})
for th in (60,150,400):
    m=np.diff(np.r_[0,(A>th).astype(int),0]); print(th,int((A>th).sum()),list(zip(np.nonzero(m==1)[0].tolist(),np.nonzero(m==-1)[0].tolist())))
