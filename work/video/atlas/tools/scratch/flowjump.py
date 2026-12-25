# flowjump.py FLOW.pkl: how far any side's edge goes between two looks 3 frames apart, km; the worst moments (what looks like a leap)
import sys,pickle,numpy as np,cv2
from scipy.ndimage import distance_transform_edt as edt
q=pickle.load(open(sys.argv[1],'rb'))['rings']; K=sorted(q); xs=np.concatenate([r[:, 0] for k in K[::60] for _,R in q[k] for r in R]); ys=np.concatenate([r[:,1] for k in K[::60] for _,R in q[k] for r in R]); x0,y0=xs.min(),ys.min(); H,W=int((ys.max()-y0)/4)+3,int((xs.max()-x0)/4)+3
def ras(k):
    o={}
    for w,R in q[k]: m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.round((r-[x0,y0])/4)) for r in R],1); o[w]=(m>0)&LAND
    return o
sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import civil; G=civil.Grid(); V=civil.War(); g=civil.mask(G,'Soviet','1917-12-06')|civil.mask(G,'Poland','1921-04-10'); yy,xx=np.mgrid[:H,:W]; gy=np.int32((yy*4+y0-V.y0)/civil.ST).clip(0,g.shape[0]-1); gx=np.int32((xx*4+x0-V.x0)/civil.ST).clip(0,g.shape[1]-1); LAND=g[gy,gx]      # (only where the war was: past it nothing is drawn)
o=[]; a=ras(K[0])
for i in range(3,len(K),3):
    b=ras(K[i])
    for w in b:
        if w in ('Romania','Lithuania','Latvia','Estonia'): continue      # (their own borders cut them; past them they run on unseen)
        n=b[w]&~a[w] if w in a else b[w]
        if n.any(): d=edt(~a[w])*4 if w in a and a[w].any() else np.full(n.shape,999.); y,x=np.unravel_index(np.argmax(np.where(n,d,0)),n.shape); o.append((float(d[y,x]),K[i],w,int(n.sum()*16),int(x*4+x0),int(y*4+y0)))
    a=b
o=np.array(o,dtype=object); d=np.array([float(v[0]) for v in o])
print(len(K),'frames; km between two looks: half',np.median(d).round(1),'90%',np.quantile(d,.9).round(1),'99%',np.quantile(d,.99).round(1),'over 30:',int((d>30).sum()))
for v in sorted(o.tolist(),key=lambda v:-v[0])[:14]: print(v)
