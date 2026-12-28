# as many towns as fit in a scene, each on one side of its dot for the whole of it, nothing in anything's way at any frame: python3 pack.py CLIP FROM TO CAPEND scene.json
# (a name may go down behind the caption and out of the picture, never come out from behind it)
import sys,os,json,numpy as np; sys.path.insert(0,os.getcwd()); import film, prep_common as pc
from film import width; from scipy.optimize import milp,LinearConstraint,Bounds; from scipy.sparse import csr_matrix; W,H=1920,1080
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
c,A,B,J=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),json.load(open(sys.argv[4])); s=film.Film(c); F=np.arange(A,B,4)
G={v[0]:v[1:3] for v in s.T}
for n,(lo,la) in J.get('at',{}).items(): G[n]=pc.ll2(lo,la,s.area)
def scr(f,P): P=np.atleast_2d(P); t=s.cam[f,3]; d=(P-s.ck[f])*s.sc[f]; return np.stack([960+np.cos(t)*d[:,0]-np.sin(t)*d[:,1],540+np.sin(t)*d[:,0]+np.cos(t)*d[:,1]],1)
way=np.array([s.at_d(s.dist[f])[0] for f in range(A,B,2)]); dot=np.array([s.at_d(s.dist[f])[0] for f in F])
wayS=[scr(f,way) for f in F]; hisS=[scr(f,d)[0] for f,d in zip(F,dot)]
def caption(f):
    q=next((q for q in s.C['captions'] if q['f0']<=f<q['f1']),None)
    if not q or (J.get('capend') and f>=J['capend'] and q['f0']<J['capend']): return []
    L=s.caps(q)[1]; return [(W/2-width(l,'m',42)/2-6,H-64-(len(L)-1-j)*56-36,W/2+width(l,'m',42)/2+6,H-64-(len(L)-1-j)*56+12) for j,l in enumerate(L)]
CAP=[caption(f) for f in F]; DAT=[[(66,61,66+width(s.DS[f][0],'h',64),114),(66,128,66+width(s.DS[f][1],'r',30),162)] for f in F]
LAND=[]
for i,R in s.PC.items():
    L=[]
    for f in F:
        b=None
        if any(a<=f<e for a,e,*_ in R):
            t,x,y,sz,ls=s.N[i][2:7]; x,y=s.mv[i][f] if i in s.mv else (x,y); X,Y=scr(f,(x,y))[0]; q=film.co.lines(t); w=max(s.w(v,'m',sz,ls) for v in q); h=len(q)*sz*1.35; b=(X-w/2-8,Y-h/2-4,X+w/2+8,Y+h/2+4)
        L.append(b)
    if any(L): LAND.append((s.N[i][2],L))
TL=[]
if J.get('tchum'):
    R=s.tchraw; d_=max(k[0] for k in R if k[0]<=s.date[F[len(F)//2]]); q=[v for k,v in R.items() if k[0]==d_]; P_=[]
    def walk(v):
        a=None
        try: a=np.asarray(v,float)
        except Exception: pass
        if a is not None and a.ndim==2 and a.shape[1]==2: P_.append(a)
        elif isinstance(v,dict): [walk(x) for x in v.values()]
        elif isinstance(v,(list,tuple)): [walk(x) for x in v]
    walk(q); TL=np.concatenate([s.dense(p,3.) for p in P_ if len(p)>1]); print('line points',len(TL)); TLS=[scr(f,TL) for f in F]
hitb=lambda b,r: b[0]<r[2] and b[2]>r[0] and b[1]<r[3] and b[3]>r[1]
V=[]; why={}
for n,(kd,wt,must) in J['towns'].items():
    P=np.array([scr(f,G[n])[0] for f in F]); BX=[s.boxes(n,kd,X,Y) for X,Y in P]
    for q in J.get('sides',{}).get(n,range(8)):
        bad=None; pen=[0,.03,.05,.06,.07,.08,.10,.11][q]; under=False; ub=0
        vis=[b[q][2]>0 and b[q][0]<W and b[q][3]>0 and b[q][1]<H for b in BX]
        for k,b in enumerate(BX):
            b=b[q]
            if not vis[k]: continue
            X,Y=P[k]; bd=(X-3,Y-3,X+3,Y+3)
            g=any(hitb(b,r) or hitb(bd,r) for r in CAP[k])
            if g:
                if k==0: bad='begins under the caption'; break
                under=True; ub+=1
            elif under and CAP[k] and b[1]<CAP[k][0][1]: bad=f'comes out of the caption {F[k]}'; break
            elif under and not CAP[k] : bad=f'uncovered when the caption goes {F[k]}'; break
            if any(hitb(b,r) or hitb(bd,r) for r in DAT[k]): bad=f'date {F[k]}'; break
            l=next((m for m,L in LAND if L[k] and hitb(b,L[k])),None)
            if l: bad=f'{l} {F[k]}'; break
            w=wayS[k][:max(1,(F[k]-A)//2)]; w=w[np.hypot(*(w-P[k]).T)>(16 if kd[-1]=='+' else 9)]                    # (the line begins and ends at a town's dot)
            if ((w[:,0]>b[0]-4)&(w[:,0]<b[2]+4)&(w[:,1]>b[1]-2)&(w[:,1]<b[3]+2)).any(): bad=f'his line {F[k]}'; break
            h=hisS[k]
            if b[0]-10<h[0]<b[2]+10 and b[1]-10<h[1]<b[3]+10 and np.hypot(*(h-P[k]))>(30 if kd[-1]=='+' else 3): bad=f'his dot {F[k]}'; break
        for k in (0,len(F)-1):                                      # (a standing view: a name is whole in it or not in it)
            b=BX[k][q]; X,Y=P[k]
            if (vis[k] or (0<X<W and 0<Y<H)) and not(b[0]>14 and b[2]<W-14 and b[1]>12 and b[3]<H-10 and 4<Y<H-6 and 4<X<W-4): bad=bad or f'cut by the edge at rest {F[k]}'
        if bad: why.setdefault(n,[]).append(f'{q}:{bad}'); continue
        if len(TL) and any(vis): n_=[((l[:,0]>b[q][0]+2)&(l[:,0]<b[q][2]-2)&(l[:,1]>b[q][1]+4)&(l[:,1]<b[q][3]-4)).any() for b,l,v_ in zip(BX,TLS,vis) if v_]; pen+=J['tchum']*np.mean(n_)
        if not any(vis): why.setdefault(n,[]).append(f'{q}:not seen'); continue
        V.append((n,q,P,[b[q] for b in BX],vis,wt-pen-.002*ub+.06*(q==J.get('like',{}).get(n)),under))
N=len(V); rows=[]; PV=J.get('pad',4)
for i in range(N):
    for j in range(i):
        a,b=V[i],V[j]
        if a[0]==b[0]: rows.append((i,j)); continue
        for k in range(len(F)):
            if not(a[4][k] or b[4][k]): continue
            p,r=a[3][k],b[3][k]; pa,pb=a[2][k],b[2][k]
            if (a[4][k] and b[4][k] and p[0]-9<r[2] and p[2]+9>r[0] and p[1]-PV<r[3] and p[3]+PV>r[1]) or (a[4][k] and p[0]-9<pb[0]<p[2]+9 and p[1]-5<pb[1]<p[3]+5) or (b[4][k] and r[0]-9<pa[0]<r[2]+9 and r[1]-5<pa[1]<r[3]+5): rows.append((i,j)); break
A_=csr_matrix((np.ones(2*len(rows)),(np.repeat(np.arange(len(rows)),2),np.array(rows).ravel())),shape=(len(rows),N)); C=[LinearConstraint(A_,-np.inf,1)]
for n,(kd,wt,must) in J['towns'].items():
    if must:
        I=[i for i,v in enumerate(V) if v[0]==n]
        if not I: print('NO PLACE for',n,why.get(n)); continue
        C.append(LinearConstraint(csr_matrix((np.ones(len(I)),(np.zeros(len(I),int),I)),shape=(1,N)),1,1))
r=milp([-v[5] for v in V],constraints=C,integrality=np.ones(N),bounds=Bounds(0,1),options={'time_limit':40}); print(r.message)
if r.x is not None:
    on=[v for v,x in zip(V,r.x) if x>.5]; print(len(on),'towns:'); [print('  ',v[0],'side',v[1],'under the caption' if v[6] else '') for v in on]; json.dump({v[0]:v[1] for v in on},open(sys.argv[5],'w'))
    print('out:'); [print('  ',n,'fits:',[v[1] for v in V if v[0]==n],'no:',why.get(n)) for n in J['towns'] if n not in [v[0] for v in on]]
