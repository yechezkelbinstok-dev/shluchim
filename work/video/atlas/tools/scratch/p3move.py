# p3move.py CODEDIR FROM-TO...: does Part 3's map hold still under the camera? Each frame's ground is laid over the one before it by the camera's own move; what still differs is popping or flicker.
# prints per stretch: the usual difference, the worst frame, and every frame well over its neighbours
import sys; C=sys.argv[1]; sys.path.insert(0,C); import cv2; cv2.setNumThreads(1); import part3,skia,numpy as np,multiprocessing as mp; P=part3.Part3(); W,H=1920,1080
def g(f): return cv2.cvtColor(P.ground(f,P.mix(f))[0].makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)
def run(q):
    a,b=q; o=[]; p=g(a)
    for f in range(a+1,b):
        n=g(f); (x0,y0,s0),(x1,y1,s1)=P.cam[f-1],P.cam[f]; k=s0/s1; M=np.float32([[k,0,(x1-x0)*s0+(W/2-.5)-k*(W/2-.5)],[0,k,(y1-y0)*s0+(H/2-.5)-k*(H/2-.5)]])
        w=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderValue=-1); m=w>=0; m[:4]=m[-4:]=0; d=cv2.blur(np.where(m,np.abs(w-n),0).astype(np.float32),(48,48))[24::48,24::48]; o.append((f,float(np.abs(w-n)[m].mean()),float(d.max()))); p=n
    return o
if __name__=='__main__':
    J=[tuple(map(int,q.split('-'))) for q in sys.argv[2:]]; K=[(i,min(i+40,b)) for a,b in J for i in range(a,b,40)]
    with mp.get_context('fork').Pool(3) as p: R=sum(p.map(run,K,chunksize=1),[])
    for a,b in J:
        q=np.array([r for r in R if a<r[0]<b]); md=np.array([np.median(q[max(0,i-6):i+7,2]) for i in range(len(q))]); i=q[:,2].argmax(); print(f'{a}-{b}: mean {q[:,1].mean():.2f}, worst patch {q[i,2]:.1f} at {int(q[i,0])}; sudden:',[(int(r[0]),round(r[2],1)) for r,m in zip(q,md) if r[2]>m*1.7+2.5][:12])
