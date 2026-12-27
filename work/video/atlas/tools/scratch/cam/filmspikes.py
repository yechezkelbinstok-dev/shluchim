# filmspikes.py CODEDIR DIR CLIP: the finished clip DIR/CLIP.mp4, the whole clip: what pops from one frame to the next that the camera's move does not explain
import sys,os; sys.path.insert(0,sys.argv[1]); import film,cv2,numpy as np,scipy.ndimage as nd
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None; cv2.setNumThreads(1); clip=sys.argv[3]; F=film.Film(clip); Z=.25; N=len(F.sc)
def M(f,sg): r=sg*F.cam[f,3]; a=F.sc[f]*np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]]); q=np.eye(3); q[:2,:2]=a; q[:2,2]=np.array([960,540])-a@F.ck[f]; return np.diag([Z,Z,1])@q
SG=None; p=None; T=[]; g=None
def frames():
    for k in (0,):
        c=cv2.VideoCapture(f'{sys.argv[2]}/{clip}.mp4')
        while True:
            ok,x=c.read()
            if not ok: break
            yield cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA)
for f,g in enumerate(frames()):
    if p is not None:
        E=[]
        for sg in ((SG,) if SG else (1,-1)):
            w=cv2.warpAffine(p,(M(f,sg)@np.linalg.inv(M(f-1,sg)))[:2],(480,270),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(255,0,255)); k=(w==(255,0,255)).all(2); d=np.abs(g.astype(np.int16)-w).max(2).astype(np.float32); d[cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0]=0; E.append((cv2.blur(d,(6,6))[3::6,3::6],sg))
        if not SG and abs(F.cam[f,3]-F.cam[f-1,3])>2e-5 and abs(E[0][0].mean()-E[1][0].mean())>.02: SG=min(E,key=lambda q:q[0].mean())[1]
        T.append(np.array(min(E,key=lambda q:q[0].mean())[0],np.float32))
    p=g
T=np.stack(T); m=nd.median_filter(T,(9,1,1)); r=T-m*2.4-2.5; q=r.reshape(len(T),-1); v=q.max(1); k=q.argmax(1); o=[]
for i in np.nonzero(v>.8)[0]:
    y,x=divmod(int(k[i]),T.shape[2]); o.append((int(i)+1,str(np.datetime64(int(F.date[i+1]),'ms'))[:10],round(float(T[i,y,x]),1),round(float(m[i,y,x]),1),x*24+12,y*24+12,int((r[i]>.8).sum())))
print(clip,len(T)+1,'of',N,'|',len(o),'spikes',SG,flush=True); [print(*q) for q in o]
