# midchk.py PART NAME...: planner's middle of a land (centre()), its plain centroid, and where the name stands (land places, km), with how far off in shares of its spread
import sys, os, pickle; os.environ['NOWAYS']='1'; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import numpy as np, names_plan as NP, countries as co, landways as lw
S_='/tmp/claude-0/s/744041121381/scratchpad'; part=int(sys.argv[1]); z=np.load(sys.argv[2]); R=pickle.load(open(f'{S_}/cam/looks{part}.pkl','rb')); S=NP.Part(part); K=np.arange(0,S.M,lw.EACH); n0=[int(v) for v in S.n0]
print(type(R[0]), {type(v[0]) for v in R[0].values()}, [len(v) for v in R[0].values()][:2])
for i,q in enumerate(co.NAMES):
    if q[2] not in sys.argv[3:]: continue
    key=f'{q[2]}|{q[0]}'.replace('\n','~'); last=None
    for k in range(len(K)):
        if i not in R[k] or 'u'+key not in z.files or not z['u'+key][K[k]]: continue
        m=K[k]; r=R[k][i]; mid=r[2]; f=S.fr[m]; g=z['w'+key][m]; A,B=np.cos(S.rot[f])*S.sc[f],np.sin(S.rot[f])*S.sc[f]; d=g-S.ck[f]; X,Y=960+A*d[0]-B*d[1],540+B*d[0]+A*d[1]
        t=(round(float(g[0])),round(float(g[1])),None if mid is None else (round(float((mid[0]-X)/mid[2]),2),round(float((mid[1]-Y)/mid[3]),2)))
        if t!=last and (last is None or t[:2]!=last[:2] or (t[2] and (last[2] is None or abs(t[2][0]-last[2][0])+abs(t[2][1]-last[2][1])>.1))): j=int(np.searchsorted(n0,f,'right'))-1; print(q[2],S.clips[j],int(f)-n0[j],'name',t[:2],'scale',round(float(S.sc[f]),2),'middle is off by (spreads)',t[2],'px',None if mid is None else (round(float(mid[0]-X)),round(float(mid[1]-Y))),'spread px',None if mid is None else (round(float(mid[2])),round(float(mid[3])))); last=t
