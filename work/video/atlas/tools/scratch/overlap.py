# overlap.py PART [-b]: every moment two names on the picture touch one another (towns, countries), how long, how much; -b: the two boxes at the start, the worst moment and the end
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import numpy as np, names_plan as NP
p=int(sys.argv[1]); S=NP.Part(p); J=json.load(open(f'{NP.A}/names_plan/part{p}.json')); M=S.M; fr=S.fr
at=lambda f:(lambda k:f'{S.clips[k]}:{f-int(S.n0[k])}')(int(np.searchsorted(S.n0,f,'right'))-1)
N=[]
for q in S.items:
    r=J['lands'].get(str(q['i'])) if q['land'] else J['towns'].get(q['name'])
    if not r: continue
    up=np.zeros(M,bool)
    for a,b,*_ in r['on']: up|=(fr>=a)&(fr<b)
    up&=np.asarray(q['on'],bool); e=0 if q['land'] else r['side']; e=min(e,q['B'].shape[1]-1); b=q['B'][np.asarray(q['bi'],int),e]; X,Y=np.asarray(q['X'],float),np.asarray(q['Y'],float)
    N.append((q['name'].replace('\n',' '),q['land'],up,np.stack([X+b[:,0],Y+b[:,1],X+b[:,2],Y+b[:,3]],1)))
o=[]
for i in range(len(N)):
    for j in range(i):
        a,b=N[i],N[j]; m=a[2]&b[2]
        if not m.any(): continue
        A,B=a[3],b[3]; w=np.minimum(A[:,2],B[:,2])-np.maximum(A[:,0],B[:,0]); h=np.minimum(A[:,3],B[:,3])-np.maximum(A[:,1],B[:,1]); hit=m&(w>3)&(h>3)&(A[:,0]<1920)&(A[:,2]>0)&(A[:,1]<1080)&(A[:,3]>0)
        d=np.diff(np.r_[0,hit.astype(int),0])
        for s,e in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]): k=s+int(np.argmax((w*h)[s:e])); o.append(((e-s)*6,a[0],b[0],at(int(fr[s])),at(int(fr[k])),int(w[k]),int(h[k]),bool(a[1] or b[1]),[[int(v) for v in B_[t]] for t in (s,k,e-1) for B_ in (A,B)]))
o.sort(reverse=True)
for q in o: print(f'{q[0]:4d} frames  {q[1]:22s} {q[2]:22s} {q[3]:>24s}  most {q[4]:>24s} {q[5]}x{q[6]}',*(q[8] if '-b' in sys.argv else ()))
print('touching',len(o),'times,',sum(q[0] for q in o)/60,'s')
