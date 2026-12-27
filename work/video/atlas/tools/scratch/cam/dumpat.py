# dumpat.py PART CLIP F0 F1 STEP: from dumpway.npz: where the name stands, and cheapest place, at frames
import sys,os; os.environ['NOWAYS']='1'; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import numpy as np, names_plan as NP, pickle
z=np.load('/dev/shm/dumpway.npz'); print({k:z[k].shape for k in z.files})
fr,n0,clips,v=pickle.load(open(f'/dev/shm/frs{sys.argv[1]}.pkl','rb')) if os.path.exists(f'/dev/shm/frs{sys.argv[1]}.pkl') else (None,)*4
if fr is None or '--new' in sys.argv: S=NP.Part(int(sys.argv[1])); fr,n0,clips,v=S.fr,[int(q) for q in S.n0],S.clips,np.hypot(S.pan,np.abs(S.zoom)*500); pickle.dump((fr,n0,clips,v),open(f'/dev/shm/frs{sys.argv[1]}.pkl','wb'))
K,k0,A,p,g=z['K'],int(z['k0']),z['A'],z['p'],z['g']; C=z['C']
for a in sys.argv[2:]:
    if a[0]=='-': continue
    c,f0,f1,st=a.split(':'); o=[]; b=n0[clips.index(c)]
    for f in range(int(f0),int(f1),int(st)):
        k=int(np.searchsorted(fr[K],b+f))-k0; a_,b_,cx,cy=A[k]; dx,dy=g[k]-(cx,cy); X,Y=960+a_*dx-b_*dy,540+b_*dx+a_*dy; q=C[k].astype(float); j=np.unravel_index(q.argmin(),q.shape); o.append(f'{f}:'+(f'({X:.0f},{Y:.0f})c{q[int(np.clip(Y//16,0,q.shape[0]-1)),int(np.clip(X//16,0,q.shape[1]-1))]:.1f}' if p[k]>=0 else '-')+f' best({j[1]*16+8},{j[0]*16+8})c{q.min():.1f} v{v[K[k+k0]]:.0f}')
    print(c,'\n  '.join(o))
