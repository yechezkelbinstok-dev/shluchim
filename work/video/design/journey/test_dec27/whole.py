# The towns of a whole stretch of a clip, planned at once:  python3 whole.py CLIP FROM TO towns.json out.json
# A town is on the picture from when the camera brings it in at an edge till the camera leaves it at an edge: on for all of that, on one side of its dot, or not at all (notes 298, 301, 304).
# It may pass behind the caption or the date while the camera moves; it never rests there. Never on his line, his dot, a country's name, another town's name or dot, never cut by the edge while the picture stands.
import sys,os,json,time,numpy as np; sys.path.insert(0,os.getcwd()); import film, prep_common as pc
from film import width; from scipy.optimize import milp,LinearConstraint,Bounds; from scipy.sparse import csr_matrix
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; W,H=1920,1080; t0=time.time()
c,A,B,J=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),json.load(open(sys.argv[4])); s=film.Film(c); ST=6; F=np.arange(A,B,ST); n=len(F); G={v[0]:v[1:3] for v in s.T}
for k,(lo,la) in J.get('at',{}).items(): G[k]=pc.ll2(lo,la,s.area)
D=[str(np.datetime64(int(s.date[f]),'ms'))[:10] for f in F]; sc=s.sc[F]; ro=s.cam[F,3]; ck=s.ck[F]
def scr(P): d=(np.asarray(P,float)-ck)*sc[:,None]; return np.stack([960+np.cos(ro)*d[:,0]-np.sin(ro)*d[:,1],540+np.sin(ro)*d[:,0]+np.cos(ro)*d[:,1]],1)
v=np.r_[0,np.abs(np.diff(np.log(s.sc)))*900+np.hypot(*np.diff(s.ck,axis=0).T)*s.sc[1:]]; mov=np.array([v[max(0,f-3):f+4].mean()>.12 for f in F])
N=np.full((n,4,4),np.nan)
for i,f in enumerate(F):
    q=next((q for q in s.C['captions'] if q['f0']-4<=f<q['f1']+4),None)
    if q: L=s.caps(q)[1]; N[i,:len(L)]=[(960-width(l,'m',42)/2-8,H-64-(len(L)-1-j)*56-38-14*(j==0),960+width(l,'m',42)/2+8,H-64-(len(L)-1-j)*56+13) for j,l in enumerate(L)]
DT=np.array([[(62,58,70+width(s.DS[f][0],'h',64),117),(62,124,70+width(s.DS[f][1],'r',30),163)] for f in F])
LAND=[]
for i,R in s.PC.items():
    b=np.full((n,4),np.nan)
    for k,f in enumerate(F):
        if any(a<=f<e for a,e,*_ in R):
            t,x,y,sz,ls=s.N[i][2:7]; x,y=s.mv[i][f] if i in s.mv else (x,y); d=(np.array((x,y))-ck[k])*sc[k]; X,Y=960+np.cos(ro[k])*d[0]-np.sin(ro[k])*d[1],540+np.sin(ro[k])*d[0]+np.cos(ro[k])*d[1]; q=film.co.lines(t); w=max(s.w(u,'m',sz,ls) for u in q); h=len(q)*sz*1.35; b[k]=(X-w/2-8,Y-h/2-4,X+w/2+8,Y+h/2+4)
    if not np.isnan(b).all(): LAND.append((s.N[i][2].replace('\n',' '),b))
REG=[]
for t in sorted({r[0] for f in F for r in s.regions(f)}):
    for j,wd in enumerate(t.split()):
        b=np.full((n,4),np.nan)
        for k,f in enumerate(F):
            r=next((r for r in s.regions(f) if r[0]==t),None)
            if r: X,Y=s.view(f)(np.atleast_2d(np.array(r[1],float)))[0]; h=r[2]*.36; b[k]=(X+r[4][j][0]-5,Y-h-3,X+r[4][j][1]+5,Y+h+3)
        o=lambda a,c: (a[...,0]<c[...,2])&(a[...,2]>c[...,0])&(a[...,1]<c[...,3])&(a[...,3]>c[...,1]); vis=o(b,np.array([0,0,W,H])); cut=vis&~((b[:,0]>8)&(b[:,2]<W-8)&(b[:,1]>6)&(b[:,3]<H-6))&~mov
        bad={'cut at rest':cut,'caption at rest':(o(b[:,None],N).any(1)|o(b[:,None],DT).any(1))&vis&~mov,**{k:o(b,L)&vis for k,L in LAND}}; print('    REGION',t,wd,'seen',int(F[vis].min()) if vis.any() else None,{k:[int(F[g].min()),int(F[g].max()),int(g.sum())] for k,g in bad.items() if g.any()}); REG.append((t,b))
LAND+=REG; RG={id(b) for _,b in REG}; RG0=set(RG)
hit=lambda a,b: (a[...,0]<b[...,2])&(a[...,2]>b[...,0])&(a[...,1]<b[...,3])&(a[...,3]>b[...,1])
WAY=[]; hd=np.zeros((n,2))
for i,f in enumerate(F):
    V=s.view(f); L=[p for p,*_ in s.lines(f)]+[p for q in s.rest(f) for p,_ in q[1]]; o=[V(s.dense(q[s.thin(q,.5/sc[i])],6/sc[i])) for q in L if len(q)>1]; o=np.vstack(o) if o else np.zeros((0,2)); WAY.append(o[(o[:,0]>-20)&(o[:,0]<1940)&(o[:,1]>-20)&(o[:,1]<1100)]); hd[i]=V(np.atleast_2d(s.at_d(s.dist[f])[0]))[0]
[print('    REGION ON HIS LINE',t,int(F[i])) for t,b in REG for i in range(0,n,5) if len(WAY[i]) and hit(np.concatenate([WAY[i]-3,WAY[i]+3],1),b[i]).any()][:0]
print('ready',round(time.time()-t0,1),n,flush=True); IT=[]; why={}
for nm,q in J['towns'].items():
    P=scr(G[nm]); wt=q['w']; lk=q['look']; look=lambda d:[k for g,k in lk if g<=d][-1]; ks=[look(d)+'+'*q.get('stop',0) for d in D]; U={k:np.array(s.boxes(nm,k,0.,0.))[:, :4] for k in set(ks)}
    al=np.stack([U[k] for k in ks]); al=al+np.concatenate([P,P],1)[:,None,:]                                   # look, side, box
    ak=al[:,q['sides']] if 'sides' in q else al; big=np.stack([ak[...,0].min(1),ak[...,1].min(1),ak[...,2].max(1),ak[...,3].max(1)],1); on=(big[:,2]>0)&(big[:,0]<W)&(big[:,3]>0)&(big[:,1]<H); e=np.flatnonzero(np.diff(np.r_[0,on.astype(int),0])); yr=q.get('years',['0','9'])
    for a,b in zip(e[::2],e[1::2]):
        if not any(yr[k]<=D[a]<yr[k+1] for k in range(0,len(yr),2)): why.setdefault(nm,[]).append((int(F[a]),int(F[b-1]),'not its years')); continue
        # the look is that at its start, but for the towns the Rebbeim led from
        fx=J.get('fix',{}) if a==0 else {}                                             # (what stands at the start stands as it does there already)
        if fx and nm not in fx and not q.get('opt'): why.setdefault(nm,[]).append((int(F[a]),int(F[b-1]),'not at the start')); continue
        for sd in ([fx[nm]] if fx and nm in fx and nm not in J.get('free',[]) else q.get('sides',range(8))):
            bx=al[a:b,sd]; p=P[a:b]; dt=np.concatenate([p-1,p+1],1); vis=hit(bx,np.array([0,0,W,H]))|hit(dt,np.array([0,0,W,H])); m=mov[a:b]; r=None; pen=[0,.03,.05,.06,.07,.08,.10,.11][sd]
            if not vis.any(): continue
            full=(bx[:,0]>10)&(bx[:,2]<W-10)&(bx[:,1]>8)&(bx[:,3]<H-8)&(p[:,1]>4)&(p[:,1]<H-6)&(p[:,0]>4)&(p[:,0]<W-4); z=vis&~full&~m
            if z.sum()>3: r=('cut by the edge at rest',F[a+np.flatnonzero(z)[0]])
            uc=(hit(bx[:,None],N[a:b])|hit(dt[:,None],N[a:b])).any(1)&vis; ud=(hit(bx[:,None],DT[a:b])|hit(dt[:,None],DT[a:b])).any(1)&vis
            for t_,u in (('caption',uc),('date',ud)):
                if (u&~m).sum()>1: r=r or (t_+' at rest',F[a+np.flatnonzero(u&~m)[0]])
                if u.sum()*ST>150: r=r or (t_+' too long',F[a+np.flatnonzero(u)[0]])
                pen+=u.sum()*ST/60*(.25 if t_=='caption' else .5)
            for t_,L in LAND:
                if q.get('must') and t_ in ('UKRAINIAN NATIONALISTS','WHITE ARMY'): continue      # (those two find their own way round the towns: warnames.py)
                L=L+np.array([16,10,-16,-10]) if id(L) in RG and q.get('must') else L; h=(hit(bx,L[a:b])|(id(L) in RG and hit(np.concatenate([p-3,p+3],1),L[a:b])))&vis
                if h.any(): r=r or (t_,F[a+np.flatnonzero(h)[0]])
            nd=16; hits=0
            for i in range(a,b):
                if r: break
                if not vis[i-a]: continue
                w=WAY[i]; x0,y0,x1,y1=bx[i-a]; X,Y=p[i-a]
                if len(w):
                    k=(w[:,0]>x0-3)&(w[:,0]<x1+3)&(w[:,1]>y0-1)&(w[:,1]<y1+2)&(np.hypot(w[:,0]-X,w[:,1]-Y)>nd)
                    if k.any(): r=('his line',F[i]); break
                h=hd[i]
                mg=1 if q.get('must') else 7
                if x0-mg<h[0]<x1+mg and y0-mg<h[1]<y1+mg and np.hypot(h[0]-X,h[1]-Y)>(30 if q.get('stop') else 15): hits+=1; r=('his dot',F[i]) if hits>2 or q.get('stop') else None
            if r and nm in J.get('show',[]): print('    ',nm,sd,int(F[a]),r[0],int(r[1]))
            if r: why.setdefault(nm,[]).append((int(F[a]),int(F[b-1]),sd,r[0],int(r[1]))); continue
            IT.append(dict(n=nm,a=a,b=b,s=sd,bx=bx,dt=dt,vis=vis,v=wt*(vis.sum()*ST/60)**.5-pen*wt*.5+(.25*wt if q.get('like')==sd else 0),must=not q.get('opt') and (q.get('must') or bool(fx))))
GX,GY=J.get('gap',(8,3)); SH=J.get('show',[]); V=len(IT); print('places',V,round(time.time()-t0,1),flush=True); rows=[]
for i in range(V):
    p=IT[i]
    for j in range(i):
        q=IT[j]; a,b=max(p['a'],q['a']),min(p['b'],q['b'])
        if p['n']==q['n']:
            if a<b: rows.append((i,j))
            continue
        if a>=b: continue
        x=slice(a-p['a'],b-p['a']); y=slice(a-q['a'],b-q['a']); vv=p['vis'][x]&q['vis'][y]
        if not vv.any(): continue
        P,Q=p['bx'][x],q['bx'][y]; g=np.array([-GX,-GY,GX,GY]) if sorted((p['n'],q['n'])) not in J.get('near',[]) else np.array([-4,7,4,-7])                     # (two names that may stand close, one right under the other)
        if ((hit(P+g,Q)|hit(P+g*.8,q['dt'][y])|hit(Q+g*.8,p['dt'][x]))&vv).any(): rows.append((i,j)); k=np.flatnonzero((hit(P+g,Q)|hit(P+g*.8,q['dt'][y])|hit(Q+g*.8,p['dt'][x]))&vv)[0]; p['must'] and q['must'] and (p['n'] in SH or q['n'] in SH) and print('    ',p['n'],p['s'],'x',q['n'],q['s'],'@',int(F[a+k]))
R=np.array(rows); C=[LinearConstraint(csr_matrix((np.ones(2*len(R)),(np.repeat(np.arange(len(R)),2),R.ravel())),shape=(len(R),V)),-np.inf,1)]
CAP=J.get('cap')                                        # how many towns a still view holds: 22 far out, fewer the closer it is (notes 318, 326)
i0=0
while CAP is not None and i0<n:
    i1=i0
    while i1<n and mov[i1]==mov[i0]: i1+=1
    if not mov[i0] and i1-i0>4:
        k=(i0+i1)//2; z=float(sc[k]); m=(22 if z<1.3 else 18 if z<2.1 else 15 if z<3.1 else 11 if z<5 else 7)+CAP; row=np.array([float(p['a']<=k<p['b'] and p['vis'][k-p['a']]) for p in IT]); mu=len({p['n'] for p,x in zip(IT,row) if x and p['must']}); C.append(LinearConstraint(csr_matrix(row[None]),-np.inf,max(m,mu)))
    i0=i1
gr={}; [gr.setdefault((p['n'],p['a']),[]).append(i) for i,p in enumerate(IT)]
cost=np.array([-p['v']-(60 if p['must'] else 0) for p in IT]); r=milp(cost,constraints=C,integrality=np.ones(V),bounds=Bounds(0,1),options={'time_limit':45,'mip_rel_gap':.002}); print(r.message[:60],len(R),round(time.time()-t0,1))
on=[p for p,x in zip(IT,r.x) if x>.5]; out={}
for p in sorted(on,key=lambda p:(p['a'],p['n'])): out.setdefault(p['n'],[]).append([int(F[p['a']]),int(F[p['b']-1])+ST,p['s']])
json.dump(out,open(sys.argv[5],'w')); print(len(out),'towns'); [print('  ',k,v) for k,v in out.items()]
print('left out:'); got={(p['n'],p['a']) for p in on}
for k in J['towns']:
    for a,b in sorted({(p['a'],p['b']) for p in IT if p['n']==k}):
        if (k,a) not in got: print('  ',k,int(F[a]),int(F[b-1]),'no room beside others')
    w={}; [w.setdefault((x[0],x[1]),[]).append(x[2:]) for x in why.get(k,[])]
    for (a,b),x in w.items():
        if not any(p['n']==k and int(F[p['a']])==a for p in IT): print('  ',k,a,b,x[0] if isinstance(x[0][0],str) and x[0][0][:3]=='not' else ' '.join(f'{y[0]}:{y[1]}@{y[2]}' for y in x))
