# capcross.py PART [SECONDS .4] [date]: every time a town's or a country's name lies in the letters of a caption (or, with the word date, under the date in the corner), how long, how many px deep, how fast the camera goes
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import numpy as np, names_plan as NP, pickle
p=int(sys.argv[1]); least=float(sys.argv[2]) if len(sys.argv)>2 else .4; S=NP.Part(p); J=json.load(open(f'{NP.A}/names_plan/part{p}.json')); M=S.M; fr=S.fr
C=np.stack(pickle.load(open(f'/dev/shm/cams{p}.pkl','rb'))[0],1); v=np.r_[0,np.hypot(*np.diff(C[:,:2],axis=0).T)*C[1:,2]*60]
at=lambda f:(lambda k:f'{S.clips[k]}:{f-int(S.n0[k])}')(int(np.searchsorted(S.n0,f,'right'))-1)
K=np.full((M,4),np.nan)
for a,b,t in S.said:
    m=(fr>=a)&(fr<b); 
    if m.any(): K[m]=S.cap[m]+np.array([12,24,-12,-49])
if 'date' in sys.argv: K=S.title+np.array([4,4,-10,-22])
o=[]; tot=0
for q in S.items:
    r=J['lands'].get(str(q['i'])) if q['land'] else J['towns'].get(q['name'])
    if not r: continue
    up=np.zeros(M,bool)
    for a,b,*_ in r['on']: up|=(fr>=a)&(fr<b)
    up&=np.asarray(q['on'],bool); e=0 if q['land'] else min(r['side'],q['B'].shape[1]-1); b=q['B'][np.asarray(q['bi'],int),e]; X,Y=np.asarray(q['X'],float),np.asarray(q['Y'],float)
    B=np.stack([X+b[:,0],Y+b[:,1],X+b[:,2],Y+b[:,3]],1); w=np.minimum(B[:,2],K[:,2])-np.maximum(B[:,0],K[:,0]); h=np.minimum(B[:,3],K[:,3])-np.maximum(B[:,1],K[:,1]); hit=up&(w>3)&(h>3)
    d=np.diff(np.r_[0,hit.astype(int),0])
    for s,e in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]):
        z=(e-s)*6/60
        if z>=least: k=s+int(np.argmax((w*h)[s:e])); f0,f1=int(fr[s]),int(fr[e-1]); o.append((z,q['name'].replace('\n',' '),q['land'],at(f0),int(w[k]),int(h[k]),int(np.median(v[f0:f1+1])),next((t[:46] for a,b,t in S.said if a<=f0+3<b),'')))
o.sort(reverse=True)
for q in o: print(f'{q[0]:5.1f} s {q[1]:22s} {"land" if q[2] else "town"} {q[3]:>24s} {q[4]:4d}x{q[5]:<3d} camera {q[6]:3d}  {q[7]}')
print(len(o),'times,',round(sum(q[0] for q in o)),'s')
