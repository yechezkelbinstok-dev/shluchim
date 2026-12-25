# wayjump.py PART: how fast each country's name goes over the map while it is up (px a frame), and every jump
import sys,os,json; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); os.environ['NOWAYS']='1'
import numpy as np, names_plan as NP, countries as co
p=int(sys.argv[1]); S=NP.Part(p); J=json.load(open(f'{NP.A}/names_plan/part{p}.json')); z=np.load(f'{NP.A}/names_plan/ways{p}.npz')
C=[str(c) for c in z['clips']]; n0=z['n0']; at=lambda f:(lambda k:f'{C[k]}:{f-int(n0[k])}')(int(np.searchsorted(n0,f,'right'))-1)
fr=z['fr']; T=0
for v in J['lands'].values():
    k=f"{v['name']}|{v['d'][0]}".replace('\n','~')
    if 'w'+k not in z.files: continue
    for a,b,*_ in v['on']:
        f=np.arange(max(0,a),min(b,int(n0[-1]))); g=np.stack([np.interp(f,fr,z['w'+k][:,j]) for j in (0,1)],1); d=np.hypot(*np.diff(g,axis=0).T)*S.sc[f[1:]]
        cam=np.hypot(*(np.diff(S.ck[f],axis=0)).T)*S.sc[f[1:]]+np.abs(np.diff(np.log(S.sc[f])))*500
        T+=len(f)
        bad=(d>6)|((d>.25)&(cam<.05)); e=np.nonzero(np.diff(np.r_[0,bad.astype(int),0]))[0].reshape(-1,2)
        for x,y in e:
            if d[x:y].sum()>8: print(f"{v['name'][:20]!r:24} {at(int(f[x])):24} {y-x:4d} frames, goes {d[x:y].sum():6.0f} px, most {d[x:y].max():5.1f} px a frame, camera {cam[x:y].mean():.1f}")
print('names up',T//60,'s')
