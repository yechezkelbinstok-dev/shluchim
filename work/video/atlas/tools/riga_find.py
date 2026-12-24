import sys,json,numpy as np,shapely,shapely.ops; sys.path.insert(0,'/tmp/claude-0/s/744041121381/scratchpad/raion'); import plot as p; from plot import pc,rel,E
from shapely.ops import unary_union,linemerge
W=[70690,70691,70701,70703,70707,70719,70568,70566,70565,70752,71128,71130,71117,71121,71124,71125,70751,71119,70716]; O=[70684,70671,70669,70679,70542,59190,70563,70561,71132,71134,71133,71149,71147,70680]
A=unary_union([pc.pr(rel(E[i]),'east') for i in W]); B=unary_union([pc.pr(rel(E[i]),'east') for i in O]); C=A.boundary.intersection(B.buffer(.03)); C=linemerge([g for g in getattr(C,'geoms',[C]) if g.geom_type=='LineString']); C=sorted(getattr(C,'geoms',[C]),key=lambda g:-g.length)
inv=pc.tr('east')[1]
for g in C[:6]: a,b=g.coords[0],g.coords[-1]; print(round(g.length),[tuple(round(z,3) for z in inv.transform(q[0]*1000,-q[1]*1000)) for q in (a,b)])
import pickle
J=json.load(open(p.S+'east/states/states.json')); n=next(q[2] for q in J if q[0]<='1929-01-01'<=q[1]); v=pickle.load(open(f'{p.S}east/states/{n}.pkl','rb')); F={k:unary_union([shapely.make_valid(shapely.Polygon(q[0],[r for r in q[1:] if len(r)>3])) for q in P]) for k,P in v['fills'][5.5] if k in ('Poland','Soviet','Latvia','Estonia')}
red=F['Poland'].boundary.intersection(F['Soviet'].buffer(.05)); red=linemerge([g for g in getattr(red,'geoms',[red]) if g.geom_type=='LineString']); red=max(getattr(red,'geoms',[red]),key=lambda g:g.length); print('red',red.length)
pickle.dump((C,red,F),open(p.R+'c.pkl','wb'))
c=C[0]
for d in np.arange(0,c.length,6): q=c.interpolate(d); print(round(d),tuple(round(z,2) for z in inv.transform(q.x*1000,-q.y*1000)),round(q.distance(red),1),end=' | ')
