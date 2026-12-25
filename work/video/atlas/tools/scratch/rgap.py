import pickle,numpy as np,shapely,sys; from pyproj import Transformer
for A in ('west','east'):
    r=pickle.load(open(f'/tmp/claude-0/s/744041121381/scratchpad/atlas/{A}/rivers.pkl','rb')); L=[(k,shapely.LineString(l)) for k in r for l in r[k] if len(l)>1]; g=[l for _,l in L]; t=shapely.STRtree(g); n=0; O=[]
    lk=pickle.load(open(f'/tmp/claude-0/s/744041121381/scratchpad/atlas/{A}/lakes.pkl','rb')); ld=pickle.load(open(f'/tmp/claude-0/s/744041121381/scratchpad/atlas/{A}/land.pkl','rb')); lk=[shapely.Polygon(p[0]).buffer(0) for p in lk[max(k for k in lk)] if len(p[0])>3]; tl=shapely.STRtree(lk); sea=[shapely.LinearRing(p[0]) for p in ld[sorted(ld)[-1]] if len(p[0])>3]; ts=shapely.STRtree(sea)
    for i,(k,l) in enumerate(L):
        if k<3: continue
        for e in (l.coords[0],l.coords[-1]):
            p=shapely.Point(e); q=[j for j in t.query(p.buffer(6),predicate='intersects') if j!=i]; d=min((g[j].distance(p) for j in q),default=99)
            if .25<d<6 and not len(tl.query(p.buffer(1),predicate='intersects')) and not len(ts.query(p.buffer(2),predicate='intersects')): O.append((k,round(d,2),round(l.length),[round(v) for v in e]))
    print(A,len(O)); print(*sorted(O,reverse=True)[:25],sep='\n')
