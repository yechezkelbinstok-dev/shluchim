# where a region's name fits between the towns at every moment: python3 fit.py CLIP FROM TO towns.json plan.json "NAME" lon0,lon1,n lat0,lat1,n w,w,.. sz gap,gap.. FREE TOWNS (comma)
import sys,os,json,itertools,numpy as np; sys.path.insert(0,os.getcwd()); import film, prep_common as pc
from film import width
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; W,H=1920,1080
c,A,B,J,O=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),json.load(open(sys.argv[4])),json.load(open(sys.argv[5])); T=sys.argv[6]; g=lambda v:np.linspace(*[float(x) for x in v.split(',')[:2]],int(v.split(',')[2]))
LO,LA=g(sys.argv[7]),g(sys.argv[8]); WS=[float(x) for x in sys.argv[9].split(',')]; SZ=float(sys.argv[10]); GP=[float(x) for x in sys.argv[11].split(',')]; FREE=sys.argv[12].split(',')
s=film.Film(c); F=np.arange(A,B,15); n=len(F); G={v[0]:v[1:3] for v in s.T}
for k,(lo,la) in J.get('at',{}).items(): G[k]=pc.ll2(lo,la,s.area)
D=[str(np.datetime64(int(s.date[f]),'ms'))[:10] for f in F]; sc=s.sc[F]; V=[s.view(f) for f in F]
v=np.r_[0,np.abs(np.diff(np.log(s.sc)))*900+np.hypot(*np.diff(s.ck,axis=0).T)*s.sc[1:]]; mov=np.array([v[max(0,f-3):f+4].mean()>.12 for f in F])
hit=lambda a,b:(a[...,0]<b[...,2])&(a[...,2]>b[...,0])&(a[...,1]<b[...,3])&(a[...,3]>b[...,1])
def at(P): return np.array([V[i](np.atleast_2d(np.array(P,float)))[0] for i in range(n)])
N=[]; DOT=[]; FR={}
near=[k for k in J['towns'] if k in O or k in FREE]
for nm in near:
    P=at(G[nm]); lk=J['towns'][nm]['look']; st=J['towns'][nm].get('stop',0); ks=[[k for g_,k in lk if g_<=d][-1]+'+'*st for d in D]; U={k:np.array(s.boxes(nm,k,0.,0.))[:,:4] for k in set(ks)}; al=np.stack([U[k] for k in ks])+np.concatenate([P,P],1)[:,None,:]
    DOT.append(np.concatenate([P-5,P+5],1))
    if nm in FREE: FR[nm]=al; continue
    b=np.full((n,4),np.nan)
    for a_,b_,sd in O[nm]: k=(F>=a_)&(F<b_); b[k]=al[k,sd]
    N.append(b)
N=np.array(N); DOT=np.array(DOT); cap=np.full((n,3,4),np.nan)
for i,f in enumerate(F):
    q=next((q for q in s.C['captions'] if q['f0']-4<=f<q['f1']+4),None)
    if q: L=s.caps(q)[1]; cap[i,:len(L)]=[(960-width(l,'m',42)/2-8,H-64-(len(L)-1-j)*56-38-14*(j==0),960+width(l,'m',42)/2+8,H-64-(len(L)-1-j)*56+13) for j,l in enumerate(L)]
WAY=[]
for i,f in enumerate(F):
    L=[p for p,*_ in s.lines(f)]+[p for q in s.rest(f) for p,_ in q[1]]; o=[V[i](s.dense(q[s.thin(q,.5/sc[i])],6/sc[i])) for q in L if len(q)>1]; o=np.vstack(o) if o else np.zeros((0,2)); WAY.append(o[(o[:,0]>-20)&(o[:,0]<1940)&(o[:,1]>-20)&(o[:,1]<1100)])
# the towns that may choose their side: which sides are free of the other names, dots and his line, whatever the region does
ok={k:[] for k in FR}
R=[]
for lo,la in itertools.product(LO,LA):
    P=at(np.array(pc.ll2(lo,la,s.area),float).ravel())
    for w,gp in itertools.product(WS,GP):
        q=[film.spread(T,w,SZ,z,gp) for z in sc]; Z=np.array([x[0] for x in q])*.36; bs=[]
        for j in range(len(T.split())): e=np.array([x[2][j] for x in q]); bs.append(np.stack([P[:,0]+e[:,0]-5,P[:,1]-Z-3,P[:,0]+e[:,1]+5,P[:,1]+Z+3],1))
        bs=np.array(bs); vis=hit(bs,np.array([0,0,W,H])).any(0)&(F<5500); bad=0; why={}
        h=(hit(N[:,None],bs[None]).any((0,1))&vis).sum(); why['name']=int(h)
        why['dot']=int((hit(DOT[:,None],bs[None]).any((0,1))&vis).sum())
        why['line']=int(sum(vis[i] and len(WAY[i])>0 and bool(hit(np.concatenate([WAY[i]-3,WAY[i]+3],1)[:,None],bs[:,i][None]).any()) for i in range(n)))
        why['cap']=int((hit(cap[:,:,None],bs.transpose(1,0,2)[:,None]).any((1,2))&vis&~mov).sum()); cut=vis&~mov&~((bs[...,0]>8)&(bs[...,2]<W-8)&(bs[...,1]>6)&(bs[...,3]<H-6)).all(0); why['cut']=int(cut.sum())
        fs={}
        for k,al in FR.items():
            sd=[]
            for z in range(8):
                x=al[:,z]; vi=hit(x,np.array([0,0,W,H])); m=(hit(x[None],bs).any(0)&vi).sum()*3+(hit(N,x[None]).any(0)&vi).sum()+(hit(DOT,x[None]).sum(0)>1).sum()*0; sd.append(int(m))
            fs[k]=(int(np.argmin(sd)),min(sd))
        R.append((why['dot']*2+why['name']*2+why['line']+why['cap']*4+why['cut']*4+sum(v_[1] for v_ in fs.values()),round(lo,2),round(la,3),w,gp,why,fs))
R.sort(key=lambda r:(r[0],-r[3])); [print(r) for r in R[:12]]
