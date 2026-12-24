import sys,pickle,json,numpy as np,shapely; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import prep_common as pc
S='/tmp/claude-0/s/744041121381/scratchpad/atlas/'; A,day=sys.argv[1:3]; mn=float(sys.argv[3]); J=json.load(open(f'{S}{A}/states/states.json')); n=next(q[2] for q in J if q[0]<=day<=q[1]); v=pickle.load(open(f'{S}{A}/states/{n}.pkl','rb')); inv=pc.tr(A)[1]; lo=[k for k in v['lines'] if k<20][-1]
L=v['lines'][lo]; print(n,lo,len(L)); out=[]
for l in L:
    l=np.asarray(l[-1] if isinstance(l,tuple) else l,float)
    if l.ndim!=2: continue
    q=np.asarray(shapely.simplify(shapely.LineString(l),1.2).coords); d=np.hypot(*np.diff(q,axis=0).T)
    for i in np.nonzero(d>mn)[0]: a,b=(inv.transform(x*1000,-y*1000) for x,y in (q[i],q[i+1])); out.append((round(d[i]),tuple(round(z,2) for z in a),tuple(round(z,2) for z in b)))
for o in sorted(out,reverse=True): print(*o)
