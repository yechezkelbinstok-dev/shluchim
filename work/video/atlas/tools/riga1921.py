# the Polish-Soviet border of 1921-39 (Treaty of Riga): today's district limits of Belarus still follow it; by Kletsk it went down the Moroch to the Sluch
import sys,json,pickle,numpy as np,shapely; sys.path.insert(0,'/tmp/claude-0/s/744041121381/scratchpad/raion'); import plot as p; from plot import pc
import snap; from shapely.ops import polygonize,unary_union,linemerge,substring
C,_,_=pickle.load(open(p.R+'c.pkl','rb')); J=json.load(open(p.S+'east/states/states.json')); n=next(q[2] for q in J if q[0]<='1929-01-01'<=q[1]); v=pickle.load(open(f'{p.S}east/states/{n}.pkl','rb')); lo=max(v['fills']); print(sorted(v['fills']))
F={k:unary_union([shapely.make_valid(shapely.Polygon(q[0],[r for r in q[1:] if len(r)>3])) for q in P]) for k,P in v['fills'][5.5] if k in ('Poland','Soviet')}
red=F['Poland'].boundary.intersection(F['Soviet'].buffer(.05)); red=linemerge([g for g in getattr(red,'geoms',[red]) if g.geom_type=='LineString']); red=max(getattr(red,'geoms',[red]),key=lambda g:g.length)
inv=pc.tr('east')[1]; K=lambda *q:np.array(pc.ll2(*q,'east'),float).ravel(); ll=lambda X:np.stack(inv.transform(np.asarray(X)[:,0]*1000,-np.asarray(X)[:,1]*1000),1)
if ll(red.coords)[0][1]>ll(red.coords)[-1][1]: red=red.reverse()
c0,c1=C[0],C[1]; c0=c0 if ll(c0.coords)[0][1]<ll(c0.coords)[-1][1] else c0.reverse(); c1=c1 if ll(c1.coords)[0][1]<ll(c1.coords)[-1][1] else c1.reverse()
P=shapely.Point; sub=lambda l,a,b:np.asarray(substring(l,l.project(P(a)),l.project(P(b))).coords)
R=snap.Rivers('east'); mou=R.P[R.T.query(K(27.601,52.572))[1]]; top=R.P[R.T.query(K(26.937,52.842))[1]]
mor=snap.route(R,[tuple(ll([mou])[0]),'~',tuple(ll([top])[0])],'east')[1:-1]; print('Moroch',len(mor),round(shapely.LineString(mor).length),'km; meets the districts at',round(c0.distance(P(mor[-1])),2),'km')
s0=red.interpolate(red.project(P(mou))-40).coords[0]                      # (begins on the old line, 40 km before the change)
A=sub(red,s0,mor[0]); B=sub(c0,mor[-1],K(26.94,53.83)); D=sub(red,B[-1],K(27.03,53.93)); E=sub(c0,D[-1],K(27.66,54.68)); near=lambda l,o,a,b,t:next(tuple(l.interpolate(d).coords[0]) for d in np.arange(l.project(P(a)),l.project(P(b)),.2) if l.interpolate(d).distance(o)<t); G=sub(red,E[-1],near(red,c1,E[-1],K(27.99,55.68),.6)); H=sub(c1,G[-1],K(27.86,55.62)); e1=red.interpolate(red.project(P(H[-1]))+1).coords[0]; I=sub(red,H[-1],e1)
T=np.concatenate([A,mor,B,D,E,G,H,I]); T=T[np.r_[True,np.hypot(*np.diff(T,axis=0).T)>.02]]; L=shapely.LineString(shapely.simplify(shapely.LineString(T),.05).coords)
for nm,q in (('A-Moroch',(A[-1],mor[0])),('Moroch-B',(mor[-1],B[0])),('B-D',(B[-1],D[0])),('D-E',(D[-1],E[0])),('E-G',(E[-1],G[0])),('G-H',(G[-1],H[0])),('H-I',(H[-1],I[0]))): print(nm,round(np.hypot(*(np.array(q[0])-q[1])),2),'km',ll([q[0]])[0].round(2))
print(len(L.coords),'points',round(L.length),'km; simple:',L.is_simple)
if not L.is_simple:
    # small loops at the joins are cut off
    X=list(np.asarray(L.coords)); ch=True
    while ch:
        ch=False
        for i in range(len(X)-1):
            for j in range(i+2,min(i+60,len(X)-1)):
                a,b,c,d=X[i],X[i+1],X[j],X[j+1]; k=shapely.LineString([a,b]).intersection(shapely.LineString([c,d]))
                if not k.is_empty and k.geom_type=='Point' and np.hypot(k.x-X[j][0],k.y-X[j][1])<1e9: print('loop cut',i,j,round(shapely.LineString(X[i:j+2]).length,2),'km',ll([a])[0].round(2)); X=X[:i+1]+[np.array([k.x,k.y])]+X[j+1:]; ch=True; break
            if ch: break
    L=shapely.LineString(X); print('simple now:',L.is_simple,len(X))
W=L.buffer(28,cap_style='flat',join_style='round'); z=np.asarray(L.coords); far=lambda a,b:a+(a-b)/np.hypot(*(a-b))*1.0; Lx=shapely.LineString(np.vstack([far(z[0],z[1]),z,far(z[-1],z[-2])])); faces=sorted(polygonize(unary_union([W.boundary,Lx])),key=lambda g:-g.area)[:2]; print([round(f.area) for f in faces],round(W.area))
x=np.asarray(L.coords); out={}
for f in faces:
    w='Poland' if F['Poland'].intersection(f).area>F['Soviet'].intersection(f).area else 'Soviet'; other='Soviet' if w=='Poland' else 'Poland'; print(w,'gains',round(F[other].intersection(f).area),'km2; third lands inside:',round(f.area-F['Poland'].intersection(f).area-F['Soviet'].intersection(f).area)); out[w]=f
pickle.dump((L,out,red),open(p.R+'riga.pkl','wb'))
p.pic((26.0,51.7,28.7,56.0),{},p.R+'riga.jpg',w=1100,extra=[L.coords])
