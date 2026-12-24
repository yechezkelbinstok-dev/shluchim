# where the borders are drawn with long straight pieces: rough.py AREA KM
import sys,json,pickle,numpy as np,collections; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import prep_common as pc
A,km=sys.argv[1],float(sys.argv[2]); S=json.load(open(f'atlas/{A}/states/states.json')); inv=pc.tr(A)[1]; seen={}
for a,b,k in S:
    if A=='east' and a>'1929-07': break
    o=pickle.load(open(f'atlas/{A}/states/{k}.pkl','rb')); L=o['lines'][5.5 if A=='east' else 3.2]
    for l in L:
        d=np.hypot(*np.diff(l,axis=0).T); f=1
        for i in np.nonzero(d>km)[0]:
            p,q=l[i],l[i+1]; key=tuple(sorted([tuple(np.round(p/3).astype(int)),tuple(np.round(q/3).astype(int))])); s=seen.setdefault(key,[a,b,d[i],p,q]); s[1]=b
R=sorted(seen.values(),key=lambda s:-s[2]); print(len(R),'pieces, together',round(sum(s[2] for s in R)),'km')
out=[]
for a,b,d,p,q in R:
    lo,la=inv.transform(np.array([p[0],q[0]])*1000,-np.array([p[1],q[1]])*1000); out.append((a,b,round(float(d),1),[round(float(lo[0]),2),round(float(la[0]),2)],[round(float(lo[1]),2),round(float(la[1]),2)]))
json.dump(out,open(f'rough_{A}.json','w'))
