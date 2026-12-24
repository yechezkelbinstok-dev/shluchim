# Part 3's countries against CShapes 2.0, date by date: where the film gives land to another country than the dataset does
import sys, json, pickle, collections, math, shapely; sys.path.insert(0,'/home/user/shetachim/work/video/atlas')
from shapely.geometry import shape
import owners as W
S=__import__('os').environ.get('ATLAS_DATA','/tmp/claude-0/s/744041121381/scratchpad')
U={k:shapely.simplify(shapely.from_wkb(v),.004) for k,v in pickle.load(open(S+'/dots/units_ll.pkl','rb')).items()}; U={k:(g if g.is_valid else shapely.make_valid(g)) for k,g in U.items()}
C=[(q['properties'],shape(q['geometry'])) for q in json.load(open('/home/user/shetachim/data/history-borders-cshapes-world.geojson'))['features']]; C=[(p,g if g.is_valid else shapely.make_valid(g)) for p,g in C]
K=list(U); T=shapely.STRtree([U[k] for k in K]); memo={}
def over(i):                                                            # one CShapes outline: the pieces of our units in it
    if i in memo: return memo[i]
    g=C[i][1]; r={}
    for j in T.query(g,predicate='intersects'):
        x=shapely.intersection(g,U[K[j]]); 
        if x.area>1e-4: r[K[j]]=x
    memo[i]=r; return r
km2=lambda g: g.area*12364*math.cos(math.radians(g.centroid.y)) if not g.is_empty else 0
seen={}
for day in sys.argv[1:]:
    act=[i for i,(p,g) in enumerate(C) if p['start']<=day<=p['end']]
    for i in act:
        by=collections.defaultdict(list)
        for u,x in over(i).items(): by[W.owner(u,day)].append((u,x))
        if not by: continue
        A={o:sum(km2(x) for u,x in v) for o,v in by.items()}; main=max(A,key=A.get)
        for o,v in by.items():
            if o==main: continue
            for u,x in v:
                e=shapely.buffer(x,-.035)                                   # (thin slivers: only two drawings of one line)
                a=km2(shapely.buffer(e,.035)) if not e.is_empty else 0
                if a<120: continue
                key=(C[i][0]['name'],main,o,u,round(a,-2)); c=e.representative_point()
                if key not in seen: seen[key]=[day,day,round(a),(round(c.x,2),round(c.y,2))]
                else: seen[key][1]=day
for k,v in sorted(seen.items(), key=lambda z:-z[1][2]): print(f'{v[2]:>8} km2  {v[0]}..{v[1]}  dataset: {k[0]} ({k[1]})  film: {k[2]} [{k[3]}] at {v[3]}')
print('BORDOK')
