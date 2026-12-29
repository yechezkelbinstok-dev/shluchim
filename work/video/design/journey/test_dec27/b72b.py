# the border of 1775 as lon/lat points: the act's straight lines, the rampart, then the Drut's own course (OSM) until the river net has it
import sys,os,json,numpy as np,shapely; sys.path.insert(0,os.getcwd())
from shapely.ops import linemerge
import prep_common as pc, snap; pc.AREA='east'; S='/tmp/claude-0/s/744041121381/scratchpad/'
F,I=pc.tr('east'); km=lambda lo,la: np.array(pc.ll2(lo,la,'east'),float).ravel()
# the act: angles between the lines -> their directions; versts of 500 sazhen = 1.0668 km
v=1.0668; legs=[(4+305/500)*v,(3+423/500)*v,(6+55/500)*v,(16+180/500)*v,(1+68/500)*v]; ang=[123,160.25,171+10/60,139.5]; side=[-1,1,1,1]
a=km(29.7127,55.112); b=km(29.4062,54.8696); print('mouth to lake, km',np.hypot(*(b-a)).round(1),'sum of legs',round(sum(legs),1))
best=None
for sg in __import__('itertools').product((-1,1),repeat=4):
    d=0; P=[np.zeros(2)]; P.append(P[-1]+legs[0]*np.array([1,0]))
    for L,A,s in zip(legs[1:],ang,sg): d+=s*(180-A); P.append(P[-1]+L*np.array([np.cos(np.radians(d)),np.sin(np.radians(d))]))
    P=np.array(P); print(sg,'end to end',np.hypot(*P[-1]).round(1), 'turned to fit: first leg points', end=' ')
    z=(b-a)[0]+1j*(b-a)[1]; w=P[-1,0]+1j*P[-1,1]; r=z/w; first=np.degrees(np.angle(r)); print('compass',round((90+first)%360),'scale',abs(r).round(3))
J=json.load(open(S+'osm/drut.json')); rel=[e for e in J['elements'] if e.get('id')==7759736][0]
g=linemerge([shapely.LineString([(q['lon'],q['lat']) for q in m['geometry']]) for m in rel['members'] if m['type']=='way' and m.get('role') in ('','main_stream')]); g=max(getattr(g,'geoms',[g]),key=lambda x:x.length); D=np.array(g.coords); D=D if D[0,1]>D[-1,1] else D[::-1]
sg=(-1,1,1,-1); d=0; P=[np.zeros(2),legs[0]*np.array([1.,0])]
for L,A,s in zip(legs[1:],ang,sg): d+=s*(180-A); P.append(P[-1]+L*np.array([np.cos(np.radians(d)),np.sin(np.radians(d))]))
P=np.array(P); r=((b-a)[0]+1j*(b-a)[1])/(P[-1,0]+1j*P[-1,1]); W=(P[:,0]+1j*P[:,1])*r; W=np.stack([W.real+a[0],W.imag+a[1]],1); lo,la=I.transform(W[:,0]*1000,-W[:,1]*1000); Z=[(round(float(x),4),round(float(y),4)) for x,y in zip(lo,la)]; print(Z)
R=snap.Rivers('east'); K=np.stack(pc.ll2(*D.T,'east'),1); dd,_=R.T.query(K); u=np.r_[0,np.cumsum(np.hypot(*np.diff(K,axis=0).T))]; near=[u[i] for i in range(len(D)) if dd[i]<.3]; 
i0=next(i for i in range(len(D)) if (dd[i:i+400]<.6).mean()>.9); print('net has the Drut from',D[i0],'at km',u[i0])
top=shapely.simplify(shapely.LineString(K[:i0+1]),.12); T=np.array(top.coords); lo,la=I.transform(T[:,0]*1000,-T[:,1]*1000); T=[(round(float(x),4),round(float(y),4)) for x,y in zip(lo,la)]; print(len(T),T[:3],T[-1])
json.dump({'what':'The border between Russia and Poland, 1772 to 1793, from the Dvina to the river net on the Drut. Border act of 1 August 1775 (Complete Collection of Laws of the Russian Empire no. 14346, article 2): five measured lines from the mouth of the Chernogostye by Budilovo to Lake Sterzhen, the straight rampart from there to the source of the Drut, then the Drut (its course: OpenStreetMap).','lines':Z,'drut':T},open(os.getcwd()+'/border1775.json','w'))
