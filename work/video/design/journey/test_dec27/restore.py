# countries' names of an earlier plan put back for a stretch: python3 restore.py PART SRC.json SRC.npz FROM TO   (frames of the part)
import sys,json,numpy as np
P,a,b,A,B=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); p=f'names_plan/part{P}.json'; J=json.load(open(p)); O=json.load(open(a)); z=np.load(f'names_plan/ways{P}.npz'); D={k:z[k] for k in z.files}; z=np.load(b); E={k:z[k] for k in z.files}; fr=D['fr']; m=(fr>=A)&(fr<=B)
assert len(E['fr'])==len(fr) and (E['fr']==fr).all()
cut=lambda on,x0,x1:[x for x in on if x[1]<=x0 or x[0]>=x1]+[[x[0],x0,*x[2:]] for x in on if x[0]<x0<x[1]]+[[x1,*x[1:]] for x in on if x[0]<x1<x[1]]
n=0
for j in {*J['lands'],*O['lands']}:
    new=[[max(A,x[0]),min(B,x[1]),x[2] or x[0]<A,x[3] or x[1]>B] for x in O['lands'].get(j,{'on':[]})['on'] if x[1]>A and x[0]<B]
    if j not in J['lands']:
        if not new: continue
        J['lands'][j]=dict(name=O['lands'][j]['name'],on=[])
    J['lands'][j]['on']=sorted(cut(J['lands'][j]['on'],A,B)+new,key=lambda x:x[0]); n+=len(new)
for k in E:
    if k=='fr' or E[k].shape[:1]!=fr.shape: continue
    if k not in D: D[k]=E[k].copy() if k[0]!='c' else np.zeros_like(E[k])
    D[k][m]=E[k][m]
np.savez_compressed(f'names_plan/ways{P}.npz',**D); json.dump(J,open(p,'w')); print('back',A,B,n,'names')
