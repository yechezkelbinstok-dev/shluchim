import sys,json,numpy as np; sys.path.insert(0,'.'); import film, prep_common as pc
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
L={}
s=film.Film('mitteler_rebbe'); L['m1']=np.array([s.at_d(d)[0] for d in np.arange(0,1504,5)]); L['m2']=np.array([s.at_d(d)[0] for d in np.arange(1739,s.dist[-1],5)])
s=film.Film('alter_rebbe'); L['a']=np.array([s.at_d(d)[0] for d in np.arange(s.dist[21600],s.dist[-1],5)])
T=json.load(open('/tmp/claude-0/s/744041121381/scratchpad/w/w3.json'))['at']; G={v[0]:v[1:3] for v in s.T}
Q={n:np.array(pc.ll2(*T[n],'east') if n in T else G[n],float).ravel() for n in ('Kremenchug','Haditch','Niezhin','Poltava','Tchernigov','Kiev','Homel') if n in G or n in T}
h=lambda P,p,sc=2.: (lambda d:(np.maximum(abs(d[:,0])-75,0)**2+np.maximum(abs(d[:,1])-9,0)**2).min()**.5)((P-p)*sc)
for a in sys.argv[1:]:
    lo,la=map(float,a.split(',')); p=np.array(pc.ll2(lo,la,'east'),float).ravel(); print(a,{k:int(h(P,p)) for k,P in L.items()},{k:[int(v) for v in (q-p)*2] for k,q in Q.items()})
R=[]
for lo in np.arange(31,35,.2):
    for la in np.arange(49.3,52.2,.15):
        p=np.array(pc.ll2(lo,la,'east'),float).ravel(); m=[h(P,p) for P in L.values()]; R.append((min(min(m),30),round(float(lo),1),round(float(la),2),*map(int,m)))
print(sorted(R,key=lambda r:-r[0])[:30])
