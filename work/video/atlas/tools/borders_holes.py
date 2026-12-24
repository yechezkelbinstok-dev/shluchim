# loose ends: where a drawn border stops in the middle of the land (a hole in a line), on a day, at each level of detail
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import world as W, numpy as np, collections, shapely
w=W.World(); 
def lat(y):
    lo,hi=-84.,84.
    for _ in range(40):
        m=(lo+hi)/2; lo,hi=(m,hi) if float(W.merc(m))>y else (lo,m)
    return lo
import math
for l in sys.argv[2:]:
    l=float(l) if l[0].isdigit() else l; land=shapely.union_all([shapely.make_valid(shapely.Polygon(q[0],q[1:])) for q in w.land[l]]); shapely.prepare(land); bd=shapely.union_all([shapely.boundary(shapely.make_valid(shapely.Polygon(q[0]))) for q in w.land[l]])
    for d in sys.argv[1].split(','):
        n=collections.Counter()
        for (a,b),L in w.U[l][1].items():
            if W.ow.owner(a,d)!=W.ow.owner(b,d):
                for q in L: n[tuple(np.round(q[0],2))]+=1; n[tuple(np.round(q[-1],2))]+=1
        e=[k for k,v in n.items() if v==1]; tol=(W.LOD.get(l) or W.REG[l][1]); P=shapely.points(np.array(e)) if e else []
        bx=w.box.get(l); o=[]
        for k,p in zip(e,P):
            if bx and (min(k[0]-bx[0],bx[2]-k[0])<2 or min(k[1]-bx[1],bx[3]-k[1])<2): continue
            if land.contains(p) and bd.distance(p)>max(3*tol,8): o.append((round(math.degrees(k[0]/W.R)+W.LON0,2),round(lat(k[1]),2)))
        print(l,d,len(e),'loose, inland:',len(o),o[:14])
