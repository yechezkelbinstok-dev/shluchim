import sys,glob,json,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,prep_common as pc
from scipy.spatial import cKDTree
for p in sorted(glob.glob('atlas/rides/*.json')):
    g=np.array(json.load(open(p)),float); ar='east' if '/rashab' in p or '/mitteler' in p or '/frierdiker' in p else 'west'; P=np.stack(pc.ll2(g[:,0],g[:,1],ar),1); d=np.arange(len(P)); f=np.cos(np.radians(g[:,1].mean())) if ar=='west' else 1
    A,_=film.unhook(P,d)
    if len(A)==len(P) and np.allclose(A,P): continue
    q=np.r_[0,np.cumsum(np.hypot(*np.diff(A,axis=0).T))]; u=np.arange(0,q[-1],.3); D,_=cKDTree(np.stack([np.interp(u,q,A[:,0]),np.interp(u,q,A[:,1])],1)).query(P); i=np.nonzero(D>.8)[0]
    for r in (np.split(i,np.nonzero(np.diff(i)>5)[0]+1) if len(i) else []): m=r[int(np.argmax(D[r]))]; print(p.split('/')[-1],round(float(D[m]),1),'km',g[m].round(3).tolist())
