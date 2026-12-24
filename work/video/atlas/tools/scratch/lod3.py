# lod3.py: Part 3's map at every change of its level of detail: the same frame drawn with the one before and the one after, and how much changes
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import numpy as np,cv2,part3,world; cv2.setNumThreads(1)
P=part3.Part3() if hasattr(part3,'Part3') else part3.Film3() if hasattr(part3,'Film3') else None
W=P.w if hasattr(P,'w') else next(v for v in P.__dict__.values() if isinstance(v,world.World)); L=[W.lod(*P.cam[f]) for f in range(len(P.cam))]; J=[f for f in range(1,len(L)) if L[f]!=L[f-1]]; print(len(L),'frames',len(J),'changes',flush=True); o=W.lod
im=lambda s: np.asarray(s[0].makeImageSnapshot().toarray())[...,:3].astype(np.int16)
for f in J:
    m=P.mix(f); W.now=1947; W.lod=lambda *a,k=L[f-1],**q:k; a=im(W.base(*P.cam[f],m)); W.lod=lambda *a,k=L[f],**q:k; b=im(W.base(*P.cam[f],m)); W.lod=o; d=np.abs(a-b).max(2); big=cv2.blur((d>24).astype(np.float32),(15,15)); y,x=np.unravel_index(big.argmax(),big.shape); print(f,L[f-1],'->',L[f],'sc %.3f'%P.cam[f][2],'px that change',int((d>24).sum()),'worst spot',x,y,round(float(big.max()),2),flush=True)
