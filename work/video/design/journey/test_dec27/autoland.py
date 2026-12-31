# every country's name in one fixed spot for as long as it is seen, in the middle of the land one sees: python3 autoland.py PART CLIP FROM TO [towns_out.json] [only=NAME,NAME] [off=NAME,NAME]
# Writes names_plan. The spot changes only while both the old and the new one are out of the picture. No spot that fits: the name stays outside the picture (note 296). Notes 249, 286, 289, 299, 300, 316, 327.
import sys,os,json,pickle,re,numpy as np,cv2; sys.path.insert(0,os.getcwd()); import film, atlas as at0
from scipy.ndimage import distance_transform_edt as edt
at=at0; film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; co=film.co; part,c,A,B=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); K=dict(a.split('=',1) for a in sys.argv[5:] if '=' in a)
s=film.Film(c); B=min(B,len(s.dist)); P=f'names_plan/part{part}.json'; J=json.load(open(P)); c0=J['clips'][c]['from']; ST=6; F=np.arange(A,B,ST); n=len(F); sc=s.sc[F]; ck=s.ck[F]; ro=s.cam[F,3]
v=np.r_[0,np.abs(np.diff(np.log(s.sc)))*900+np.hypot(*np.diff(s.ck,axis=0).T)*s.sc[1:]]; mov=np.array([v[max(0,f-3):f+4].mean()>.12 for f in F]); D=[str(np.datetime64(int(s.date[f]),'ms'))[:10] for f in F]
def scr(p,i): d=(np.asarray(p,float)-ck[i])*sc[i]; a,b=np.cos(ro[i]),np.sin(ro[i]); return 960+a*d[...,0]-b*d[...,1],540+b*d[...,0]+a*d[...,1]
def km(x,y,i): a,b=np.cos(ro[i]),np.sin(ro[i]); dx,dy=(x-960)/sc[i],(y-540)/sc[i]; return ck[i][0]+a*dx+b*dy,ck[i][1]-b*dx+a*dy
W_=lambda t,*a: s.w(t,*a)
# the still views: from, to, middle look
R=[]; i=0
while i<n:
    j=i
    while j<n and mov[j]==mov[i]: j+=1
    if not mov[i]: R.append((i,j))
    i=j
if not R: R=[(0,n)]
# obstacles of a look: captions, date, his lines, the T'chum's line, towns
Tw=json.load(open(next((a for a in sys.argv[5:] if a.endswith('.json')),'/dev/null'))) if any(a.endswith('.json') for a in sys.argv[5:]) else {}
G={v[0]:v[1:3] for v in s.T}
def capbox(f):
    q=next((q for q in s.C['captions'] if q['f0']-4<=f<q['f1']+4),None)
    if not q: return None
    w,L=s.caps(q); return (960-w/2-30,1016-(len(L)-1)*56-56,960+w/2+30,1080)
O=[]
for i,f in enumerate(F):
    b=[(40,40,90+max(film.width(s.DS[f][0],'h',64),film.width(s.DS[f][1],'r',30)),180)]; q=capbox(f)
    if q: b.append(q)
    O.append(b)
import pickle as pk
def rings(k,day,x,y,w):
    """the land of the group k on that day, as rings"""
    st=s.state(day,.6,None); nn=next(q for a,b,q in s.S if a<=day<b); lod=at.level(s.area,.6); return [np.asarray(r,float) for g in s._own[nn,lod].get(k,[]) for p in g for r in [p]]
def mask(k,day,i,q=4):
    """the land of k as seen at look i, on a picture a quarter the size"""
    m=np.zeros((1080//q,1920//q),np.uint8)
    s.state(day,sc[i]); nn=next(z for a,b,z in s.S if a<=day<b); lod=at.level(s.area,sc[i])
    for g in s._own[nn,lod].get(k,[]):
        for p in g:
            x=[]
            for r in p: X,Y=scr(np.asarray(r,float),i); x.append(np.round(np.stack([X,Y],1)/q*16).astype(np.int32))
            if x: t=np.zeros_like(m); cv2.fillPoly(t,x,1,cv2.LINE_8,4); m|=t
    return m
def group(j):
    a,b,t,lo,la=co.NAMES[j][:5]; days=[d for d in D if a<=d<b]
    if not days: return None
    X=np.array(s.N[j][3:5],float).astype(np.float32); day=days[len(days)//2]; s.state(day,.6); nn=next(z for a_,b_,z in s.S if a_<=day<b_); lod=at.level(s.area,.6)
    for d in (0,30,-30,60,-60):
        for e in (0,30,-30,60,-60):
            for k,G_ in s._own[nn,lod].items():
                for g in G_:
                    for p in g:
                        if len(p) and len(p[0])>2 and cv2.pointPolygonTest(np.asarray(p[0],np.float32).reshape(-1,1,2),(float(X[0]+d),float(X[1]+e)),False)>=0: return k
    return None
PREV={q:[list(x) for x in v_['on']] for q,v_ in J['lands'].items()}
Z=np.load(f'names_plan/ways{part}.npz'); DD={q:Z[q] for q in Z.files}; fr=DD['fr']; mm=(fr>=A+c0-6)&(fr<=B+c0+6); placed=[]; rep=[]; off=set(filter(None,K.get('off','').split(','))); only=set(filter(None,K.get('only','').split(',')))
PUT={v.split(':')[0]:tuple(int(z) for z in v.split(':')[1:]) for v in K.get('put','').split(',') if v}
OWN={'T’CHUM HAMOSHAV':None,'WHITE ARMY':0,'RED ARMY':0,'UKRAINIAN NATIONALISTS':0,'GERMAN AND AUSTRIAN ARMIES':0}
order=sorted(range(len(co.NAMES)),key=lambda j:(not co.NAMES[j][2].startswith('T’CHUM'),-co.NAMES[j][5]))
for j in order:
    a,b,t,lo,la,sz,ls=co.NAMES[j][:7]; nm=t.replace('\n',' '); key=nm+'|'+a
    if OWN.get(nm,1)==0 or only and nm not in only: continue
    ok=np.array([a<=d<b for d in D]); old=J['lands'].get(str(j))
    def write(seg):
        r=J['lands'].setdefault(str(j),dict(name=t,on=[])); x0,x1=(A+c0) if A+c0 else -99,B+c0
        r['on']=sorted([x for x in r['on'] if x[1]<=x0 or x[0]>=x1]+[[x[0],x0,*x[2:]] for x in r['on'] if x[0]<x0<x[1]]+[[x1,*x[1:]] for x in r['on'] if x[0]<x1<x[1]]+seg,key=lambda x:x[0])
    if not ok.any() or nm in off:
        if old: write([])
        continue
    L=co.lines(t); w=max(s.w(u,'m',sz,ls) for u in L); h=len(L)*sz*1.35; hw,hh=w/2,h/2; asp=max(1.,w/h*.6)
    if nm.startswith('T’CHUM'): spots=[np.array(__import__('prep_common').ll2(29.,51.35,s.area),float).ravel()]; k=None
    else:
        k=group(j)
        if k=='Soviet' and nm not in ('RUSSIA','RUSSIAN EMPIRE','SOVIET UNION'): rep.append(nm+': left as it was (its land is a front, not a state)'); continue
        if k is None: write([]) if old else None; rep.append(nm+': no land'); continue
    # how good every place of every still view is, on a grid of the land
    V=[]; C=[]
    if k is not None:
        for i0,i1 in R:
            im=(i0+i1)//2; g=[x for x in range(i0,i1) if ok[x]]
            if not g: V.append(None); continue
            im=g[len(g)//2]; m=mask(k,D[im],im)
            if m.sum()*16<w*h*1.6: V.append(None); continue
            wh=m.copy(); 
            for q in {tuple(np.round(b_).astype(int)) for x in g for b_ in O[x]}: m[max(0,q[1]//4):max(0,q[3]//4),max(0,q[0]//4):max(0,q[2]//4)]=0
            sm=cv2.resize(m,(max(8,int(480/asp)),270),interpolation=cv2.INTER_AREA); e=edt(np.pad((sm>=1),1))[1:-1,1:-1]*4      # (px on the picture up and down; sideways the same times asp)
            V.append((im,e,g,m)); 
            if e.max()<hh+6: continue
            for y,x in zip(*np.nonzero(e>.72*e.max())):
                if (y%6==0 and x%max(1,int(24/asp))==0) or e[y,x]==e.max(): C.append(km((x+.5)*asp*4,(y+.5)*4,im))
        if not C and nm not in PUT: write([]) if old else None; rep.append(nm+': no room anywhere'); continue
        if not C: C=[(0.,0.)]
        C=np.array(C)
        far=np.array([[ck[:,0].min()-9000,ck[:,1].min()-9000]]); C=np.vstack([C,far])
        if len(C)>700: C=np.vstack([C[np.linspace(0,len(C)-2,700).astype(int)],far])
    else: C=np.array([spots[0],[ck[:,0].min()-9000,ck[:,1].min()-9000]]); V=[None]*len(R)
    if nm in PUT: f_,x_,y_=PUT[nm]; C=np.array([km(x_,y_,int(np.abs(F-f_).argmin())),C[-1]])      # (put=NAME:FRAME:X:Y,...: this place, chosen by eye)
    # what stands at the join with the clip before stays where it is
    wk0=key if 'w'+key in DD else key.replace(' ','~'); pin=None; g0=A+c0-1; k0=int(np.abs(fr-g0).argmin())
    if A+c0>0 and ok[0] and 'w'+wk0 in DD and old and any(x[0]<=g0<=x[1] for x in PREV.get(str(j),[])) and fr[k0]<=g0+3:
        p0=DD['w'+wk0][k0-1 if fr[k0]>g0 else k0]; x0,y0=scr(p0,0)
        if x0+hw>0 and x0-hw<1920 and y0+hh>0 and y0-hh<1080: pin=p0; C=np.vstack([C,p0])
    # what stands right after the stretch (planned before) is where this stretch ends
    epin=None; g1=B+c0+1; nxt=any(x[0]<=g1<=x[1] for x in PREV.get(str(j),[])) and K.get('endpin')
    if K.get('endpin') and ok[-1] and nxt and 'w'+wk0 in DD:
        p1=DD['w'+wk0][int(np.abs(fr-g1).argmin())]; x1,y1=scr(p1,n-1)
        if x1+hw>0 and x1-hw<1920 and y1+hh>0 and y1-hh<1080: epin=p1; C=np.vstack([C,p1]) if pin is None else np.vstack([C[:-1],p1,C[-1:]])
    # worth of each place at each look
    N=len(C); val=np.zeros((n,N)); out=np.zeros((n,N),bool)
    for i in range(n):
        X,Y=scr(C,i); out[i]=(X+hw<-4)|(X-hw>1924)|(Y+hh<-4)|(Y-hh>1084)
    for r,(i0,i1) in enumerate(R):
        q=V[r]; im=q[0] if q else (i0+i1)//2; X,Y=scr(C,im); inn=~out[im]; g=q[2] if q else [x for x in range(i0,i1) if ok[x]]
        if not g: continue
        full=(X-hw>14)&(X+hw<1906)&(Y-hh>10)&(Y+hh<1070); val_=np.where(inn,-6.,0.)
        if q is not None:
            e=q[1]; yi=np.clip((Y/4).astype(int),0,269); xi=np.clip((X/4/asp).astype(int),0,e.shape[1]-1); d=e[yi,xi]; good=full&inn&(d>=hh+4); m_=mask(k,D[im],im); fill=np.r_[m_[0],m_[-1],m_[:,0],m_[:,-1]].mean()>.55; val_=np.where(good,(-.6+1.35*np.minimum(1,d/min(e.max(),hh*2+70))+.25*d/max(e.max(),1)) if fill else -.6+1.6*d/max(e.max(),1),val_)      # (a land that fills the whole picture: clear of its edges is enough; one that is seen with its borders: its middle, note 286)
        elif k is None: val_=np.where(full&inn,.6,np.where(inn,-3,0))
        bad=np.zeros(N,bool)
        for b_ in {tuple(np.round(b_).astype(int)) for x in g for b_ in O[x]}: bad|=(X-hw<b_[2])&(X+hw>b_[0])&(Y-hh<b_[3])&(Y+hh>b_[1])
        val_=np.where(bad&inn,-6.,val_)
        for x in range(i0,i1): val[x]=np.where(ok[x],val_,0)
    # his lines, the T'chum's line, the names that stand already, and the big towns
    for i in range(0,n,3):
        if not ok[i]: continue
        f=F[i]; X,Y=scr(C,i); Vw=s.view(f); Q=[p for p,*_ in s.lines(f)]+[p for q_ in s.rest(f) for p,_ in q_[1]]; pts=[Vw(s.dense(q_[s.thin(q_,.5/sc[i])],14/sc[i])) for q_ in Q if len(q_)>1]; hb=np.zeros(N)
        if pts:
            p=np.vstack(pts); p=p[(p[:,0]>-20)&(p[:,0]<1940)&(p[:,1]>-20)&(p[:,1]<1100)][::1]
            if len(p): hb+=4*((np.abs(X[:,None]-p[None,:,0])<hw+12)&(np.abs(Y[:,None]-p[None,:,1])<hh+8)).any(1)
        if s.tch and not nm.startswith('T’CHUM'):
            z=int(np.searchsorted([x for x,_ in s.tch],s.date[f],'right'))-1
            if z>=0 and s.tch[z][1] is not None:
                z=s.tch[z][0],max(s.tch[z][1])
                if s.tchraw.get(z): p=Vw(np.vstack([s.dense(q_,12/sc[i]) for q_ in s.tchraw[z]])); p=p[(p[:,0]>-20)&(p[:,0]<1940)&(p[:,1]>-20)&(p[:,1]<1100)]; hb+=(1.2*((np.abs(X[:,None]-p[None,:,0])<hw+8)&(np.abs(Y[:,None]-p[None,:,1])<hh+6)).any(1)+.5*((np.abs(X[:,None]-p[None,:,0])<hw+120)&(np.abs(Y[:,None]-p[None,:,1])<hh+60)).any(1)+.3*((np.abs(X[:,None]-p[None,:,0])<hw+200)&(np.abs(Y[:,None]-p[None,:,1])<hh+120)).any(1)) if len(p) else 0      # (well away from it: note 299)
        for u in s.regions(f): x2,y2=scr(np.array(u[1],float),i); near_=.35*np.exp(-(np.maximum(np.abs(X-x2)-hw-90,0)/160)**2-(np.maximum(np.abs(Y-y2)-hh,0)/130)**2); hb+=near_+3*((np.abs(X-x2)<hw+175)&(np.abs(Y-y2)<hh+40))+.6*((np.abs(X-x2)<hw+260)&(np.abs(Y-y2)<hh+90))
        for p,hw2,hh2,okk in placed:
            if okk[i]: x2,y2=scr(p[i],i); hb+=5*((np.abs(X-x2)<hw+hw2+20)&(np.abs(Y-y2)<hh+hh2+14))+.35*np.exp(-(np.maximum(np.abs(X-x2)-hw-hw2,0)/160)**2-(np.maximum(np.abs(Y-y2)-hh-hh2,0)/130)**2)
        for tn,tv in Tw.get('towns',{}).items():
            if tn in G or tn in Tw.get('at',{}):
                if tv['w']<4 or not any(tv.get('years',['0','9'])[z]<=D[i]<tv.get('years',['0','9'])[z+1] for z in range(0,len(tv.get('years',['0','9'])),2)): continue
                if tn not in G: G[tn]=np.array(film.pc.ll2(*Tw['at'][tn],s.area) if hasattr(film,'pc') else __import__('prep_common').ll2(*Tw['at'][tn],s.area),float).ravel()
                x2,y2=scr(np.array(G[tn],float),i); hb+=.12*np.exp(-(np.maximum(np.abs(X-x2)-hw-40,0)/160)**2-(np.maximum(np.abs(Y-y2)-hh,0)/120)**2); hm=(np.abs(X-x2)<hw+(120 if tv.get('must') else 34))&(np.abs(Y-y2)<hh+18); hb+=(4 if tv.get('must') else .35)*hm; hb+=(20 if tv.get('must') and mov[i] else 0)*((np.abs(X-x2)<hw+34)&(np.abs(Y-y2)<hh+18))
        val[i:i+3]-=np.where(out[i],0,hb)*(1 if not mov[i] else .12)
    if nm in PUT: val[:,0]=1.
    # the best way through: a change of place only out of the picture
    S=val[0].copy(); S[~ok[0]]=0
    if A+c0>0 and ok[0]:
        if pin is not None: S[:-1]-=1e6
        elif not K.get('fresh'): S-=1e6*~out[0]
    back=np.zeros((n,N),np.int32); back[0]=np.arange(N)
    for i in range(1,n):
        fr_=out[i]|out[i-1] if ok[i] and ok[i-1] else np.ones(N,bool); fo=out[i-1]&fr_ if ok[i-1] else np.ones(N,bool); fi=out[i] if ok[i] and ok[i-1] else np.ones(N,bool)
        bk=np.arange(N); s2=S.copy()
        if fo.any(): z=np.flatnonzero(fo)[S[fo].argmax()]; g_=fi&(S[z]-.05>S); s2[g_]=S[z]-.05; bk[g_]=z
        back[i]=bk; S=s2+val[i]/10
    if K.get('endpin') and ok[-1]: S=S-1e5*(np.arange(N)!=(N-1 if pin is None else N-2)) if epin is not None else S-1e5*~out[-1]
    z=int(S.argmax()); way=np.zeros(n,int)
    for i in range(n-1,-1,-1): way[i]=z; z=back[i][z]
    q=C[way]; seen=~out[np.arange(n),way]&ok; vis=[(int(F[r0]),round(float(val[(r0+r1)//2,way[(r0+r1)//2]]),2),[int(z_) for z_ in scr(q[(r0+r1)//2],(r0+r1)//2)]) for r0,r1 in R if seen[(r0+r1)//2]]
    # bad all through a still view: rather no name in this stretch
    idx=np.clip(((fr[mm]-c0-A)/ST).round().astype(int),0,n-1); wk=key if 'w'+key in DD else key.replace(' ','~')
    if 'w'+wk not in DD: DD['w'+wk]=np.zeros((len(fr),2)); DD['u'+wk]=np.zeros(len(fr),bool)
    DD['w'+wk][mm]=q[idx]; DD['u'+wk][mm]=ok[idx]
    if 'c'+wk in DD: DD['c'+wk][mm]=False
    e=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0])); seg=[]
    for x,y in zip(e[::2],e[1::2]):
        if seen[x:y].any(): seg.append([int((F[x] if x else A)+c0) if (F[x] if x else A)+c0>0 else -99,int((F[y] if y<n else B)+c0),bool(x>0 and seen[x]),False if y==n or not seen[y-1] else True])
    write(seg)
    if seen.any(): placed.append((q,hw,hh,seen)); rep.append(f'{nm}: '+(' '.join(f'{f_}({v_}){tuple(p_)}' for f_,v_,p_ in vis) or 'only while the camera moves')+(f' {int(((~out[np.arange(n),way])&ok).sum()*ST)}f'))
np.savez_compressed(f'names_plan/ways{part}.npz',**DD); json.dump(J,open(P,'w')); print('\n'.join(rep)); print('views',[(int(F[a_]),int(F[b_-1])) for a_,b_ in R])
