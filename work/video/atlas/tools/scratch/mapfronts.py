# mapfronts.py CODEDIR MAPDIR CLIP FROM TO [LIMIT]: how fast land changes colour on the drawn map: the width of the strip taken within 4 frames, as px a second (the camera's own move taken out)
import sys; sys.path.insert(0,sys.argv[1]); import film,numpy as np,cv2; cv2.setNumThreads(1)
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
c,A,B=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); lim=float(sys.argv[6]) if len(sys.argv)>6 else 500; F=film.Film(c); N=4; Z=.5; B=min(B,len(F.sc)); p=None; R=[]; v=None
def M(f,sg=1): r=sg*F.cam[f,3]; a=F.sc[f]*np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]]); q=np.eye(3); q[:2,:2]=a; q[:2,2]=np.array([960,540])-a@F.ck[f]; return np.diag([Z,Z,1])@q
f=A//500*500; cur=-1
while f<B:
    if f//500!=cur: cur=f//500; v=cv2.VideoCapture(f'{sys.argv[2]}/{c}.{cur*500:05d}.mp4')
    if f<A or f%N: v.grab(); f+=1; continue
    g=cv2.medianBlur(cv2.resize(v.read()[1],(960,540),interpolation=cv2.INTER_AREA),5)
    if p is not None:
        w=cv2.warpAffine(p,(M(f)@np.linalg.inv(M(f-N)))[:2],(960,540),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,0,255)); k=(np.abs(w.astype(int)-(255,0,255)).sum(2)<40); m=(np.abs(g.astype(np.int16)-w).max(2)>9)&~k; m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))); d=cv2.distanceTransform(m,cv2.DIST_L2,3); y,x=np.unravel_index(d.argmax(),d.shape); R.append((f-N,max(0,2*float(d.max())/Z)/N*60,int(x/Z),int(y/Z),int(m.sum()/Z/Z)))
    p=g; f+=1
np.save(f'{c}_{A}.npy',np.array(R)); o=[]
for r in R:
    if r[1]>lim:
        if o and r[0]-o[-1]['b']<=2*N: o[-1]['b']=r[0]
        else: o.append(dict(a=r[0],b=r[0],v=0))
        if r[1]>o[-1]['v']: o[-1].update(v=r[1],x=r[2],y=r[3])
for q in o: print(c,q['a'],q['b']+N,str(np.datetime64(int(F.date[q['a']]),'ms'))[:10],str(np.datetime64(int(F.date[min(len(F.date)-1,q['b']+N)]),'ms'))[:10],'px/s',round(q['v']),'at',q['x'],q['y'])
v=np.array([r[1] for r in R]); print(c,A,B,'95%',round(float(np.percentile(v,95))),'99%',round(float(np.percentile(v,99))),'max',round(float(v.max())))
