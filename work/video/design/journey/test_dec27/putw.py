# the answer of whole.py into names_plan: python3 putw.py PART CLIPSTART FROM TO towns.json out.json AREA  (frames of the clip; FROM..TO is planned anew, the rest stays)
import json,os,sys; sys.path.insert(0,os.getcwd()); import prep_common as pc, numpy as np
part,c0,A,B=[int(v) for v in sys.argv[1:5]]; W,R,area=json.load(open(sys.argv[5])),json.load(open(sys.argv[6])),sys.argv[7]; p=f'names_plan/part{part}.json'; J=json.load(open(p)); T=J['towns']; a,b=A+c0 if A+c0 else -99,B+c0
import film; film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; G={v[0]:v[1:3] for v in film.Film(sys.argv[8]).T}
for n in R:
    if n not in T: T[n]=dict(side=R[n][0][2],stop=False,at=[float(v) for v in (pc.ll2(*W['at'][n],area) if n in W['at'] else G[n])],size=[[0,'town']],on=[]); print('new',n)
for n,q in T.items():
    keep=[]
    for x in q['on']:
        if x[0]<b and x[1]>a:
            if x[0]<a: keep.append([x[0],a,x[2],False,*x[4:]])
            if x[1]>b: keep.append([b,x[1],False,*x[3:]])
        else: keep.append(x)
    q['on']=sorted(keep+[[(r[0]+c0-18*(r[0]>A)) if r[0]+c0>0 else -99,min(r[1]+c0+18*(r[1]<B),b),False,False,r[2]] for r in R.get(n,[])],key=lambda x:x[0])
    if n in W['towns']:
        lk=W['towns'][n]['frames']; z=q['size']; at=lambda f:[v for g,v in z if g<=max(f,z[0][0])][-1]; f0=max(a,0)
        q['size']=sorted([x for x in z if x[0]<f0]+[[f,k] for f,k in lk]+[[b,at(b)]]+[x for x in z if x[0]>b],key=lambda x:x[0])
json.dump(J,open(p,'w')); print('written',len(R))
