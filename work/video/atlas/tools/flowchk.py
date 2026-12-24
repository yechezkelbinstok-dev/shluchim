# how the fronts of warflow.py move:  flowchk.py CLIP [OUT.jpg]    the fastest any front goes (pixels a second at the wide view's scale), what comes up or goes, and a sheet of pictures
import sys,pickle,numpy as np,cv2; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import atlas as at,civil
from scipy.ndimage import distance_transform_edt as edt,label
c=sys.argv[1]; R=pickle.load(open(f'{at.D}/fronts/flow_{c}.pkl','rb'))['rings']; G=civil.Grid(); fr=sorted(R); ST=8.; W,H=G.W//2,G.H//2; A=['Red']+civil.WHO; hx=lambda h:[int(h[i:i+2],16) for i in (5,3,1)]
import countries as co; LAND=(civil.mask(G,'Soviet','1917-12-06')|civil.mask(G,'Poland','1921-04-10'))[::2,::2][:H,:W]; I=[]; P=None; O=[]; N={}; B=[]
def pic(f):
    m=np.zeros((H,W),np.uint8)
    for w,r in R[f]: cv2.fillPoly(m,[np.round((q-(G.x0,G.y0))/ST*16).astype(np.int32) for q in r],A.index(w),cv2.LINE_8,4)
    return m
for k,f in enumerate(fr[::6]):
    m=pic(f)
    if P is not None:
        v=0; ch=(m!=P)&LAND
        for i in np.unique(np.r_[m[ch],P[ch]]) if ch.any() else ():
            a,b=(P==i),(m==i)
            if a.any() and b.any(): g=ch&b&~a; v=max(v,np.percentile(edt(~a)[g],98) if g.any() else 0)
        O.append((f,v*ST*.8*10,ch.sum()*ST*ST))
    for i in range(1,len(A)):
        n=label((m==i)&LAND)[1]
        if n!=N.get(i,0) and k: B.append((f,A[i],N.get(i,0),n))
        N[i]=n
    P=m
    if k%12==0:
        q=np.full((H,W,3),235,np.uint8); q[LAND]=hx(co.COL['Soviet'])
        for i in range(1,len(A)): q[(m==i)&LAND]=hx(civil.TINT[A[i]])
        cv2.putText(q,str(f),(6,18),0,.55,(0,0,160),1,cv2.LINE_AA); I.append(q)
O=np.array(O); print(c,len(fr),'frames; front speed px/s: middle',round(float(np.median(O[:,1]))),'95th',round(float(np.percentile(O[:,1],95))),'most',round(O[:,1].max()),'at',int(O[O[:,1].argmax(),0])); print('fast stretches',[(int(a),round(b)) for a,b,_ in O if b>220]); print('land km2 a tenth of a second: 95th',round(np.percentile(O[:,2],95)),'most',round(O[:,2].max())); print('pieces come or go',B)
if len(sys.argv)>2: k=6; I+=[np.full_like(I[0],255)]*(-len(I)%k); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]))
