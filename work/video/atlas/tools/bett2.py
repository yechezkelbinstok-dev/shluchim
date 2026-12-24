import pickle,sys,numpy as np,shapely; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import snap, prep_common as pc
n,g,d,a=pickle.load(open('/tmp/claude-0/s/744041121381/scratchpad/bet.pkl','rb')); pc.AREA=a; G=dict(zip(n,g)); L,P=G['Lithuania'],G['Poland']
ll=lambda q:tuple(round(float(v),3) for v in pc.tr(a)[1].transform(q[0]*1000,-q[1]*1000))
R=snap.Rivers(a); I=shapely.line_merge(shapely.intersection(L.boundary,P.boundary)); I=[x for x in getattr(I,'geoms',[I]) if x.geom_type=='LineString']; print(len(I),[(round(x.length),ll(x.coords[0]),ll(x.coords[-1])) for x in I])
for x in I:
    o,ch=snap.snap(np.asarray(x.coords),R); q=shapely.LineString(o); print(round(x.length),round(q.length),q.is_simple,len(ch),ll(o[0]),ll(o[-1]), max(np.hypot(*np.diff(o,axis=0).T)))
import inspect
src=inspect.getsource(snap.better).replace("    T = shapely.STRtree(np.array(geo)); own","    T = shapely.STRtree(np.array(geo)); own").replace("    keep = best >","    globals()['DBG']=(F,own,best,alone,new)\n    keep = best >"); exec(src, snap.__dict__); snap.better(n,g,d,a); F,own,best,alone,new=snap.DBG
from shapely.geometry import Point
c=L.representative_point(); j=[i for i in range(len(F)) if F[i].contains(c)]; print('face at Lith',[(i,round(F[i].area),own[i],n[own[i]],round(best[i])) for i in j], round(L.area))
from shapely.ops import unary_union
U=unary_union([shapely.LineString(x) for x in alone+new if len(x)>1]); f=F[j[0]]
# where does the face cross the old border: pieces of old border strictly inside the face
x=I[0].intersection(f.buffer(-.5)); print(round(x.length), [ (round(z.length),ll(z.coords[0]),ll(z.coords[-1])) for z in getattr(x,'geoms',[x])][:20])
for nm,A in (('alone',alone),('new',new)):
    for l in A:
        q=shapely.LineString(l) if len(l)>1 else None
        for e in (I[0].coords[0],I[0].coords[-1]):
            if q is not None and q.distance(Point(e))<3: print(nm,len(l),round(q.length),round(q.distance(Point(e)),4),ll(l[0]),ll(l[-1]),[round(float(np.hypot(*(np.array(l[k])-e))),3) for k in (0,-1)],q.is_simple)
D=shapely.LineString(I[0]); near=[q for q in new if len(q)>1 and shapely.LineString(q).distance(D.interpolate(.5,normalized=True))<20]; print([(round(shapely.LineString(q).length),ll(q[0]),ll(q[-1])) for q in near])
dang=[g for g in getattr(shapely.polygonize_full([U])[1],'geoms',[])]; print('dangles',[(round(z.length),ll(z.coords[0]),ll(z.coords[-1])) for z in dang if z.length>20][:10]); cut=[g for g in getattr(shapely.polygonize_full([U])[2],'geoms',[])]; print('cuts',[(round(z.length),ll(z.coords[0]),ll(z.coords[-1])) for z in cut if z.length>20][:10])
