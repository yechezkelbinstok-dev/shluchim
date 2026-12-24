# p3blink.py: Part 3's country and town names: when each comes and goes, and whether the picture stands still then
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import part3 as p3, numpy as np, pickle, os, time
t0=time.time(); P=p3.Part3() if hasattr(p3,'Part3') else [v for v in vars(p3).values() if isinstance(v,type) and hasattr(v,'script')][0](); print('ready',round(time.time()-t0),flush=True)
W,H=p3.W,p3.H; ST=10; N=range(0,P.n,ST); A={}
for k,f in enumerate(N):
    cx,cy,sc=P.cam[f]; X=lambda p:((p[0]-cx)*sc+W/2,(p[1]-cy)*sc+H/2); mix=P.mix(f); seen={}
    for t,X0,Y0,z,al,b in P.countries(f,mix,X,sc):
        a0=al; al*=P.dim(f,b,True)*(1-P.crowd(f,b,cx,cy,sc)); key=('L',t.replace('\n',' ')); q=seen.get(key); 
        if q is None or al>q[0]: seen[key]=(al,a0,X0,Y0)
    for key,v in seen.items(): A.setdefault(key,{})[k]=v
cam=np.array([P.cam[f] for f in N],float); mv=np.r_[0,np.hypot(*np.diff(cam[:,:2],axis=0).T)*cam[1:,2]+np.abs(np.diff(np.log(cam[:,2])))*600]
R=[]
for key,D in A.items():
    a=np.zeros(len(N)); 
    for k,v in D.items(): a[k]=v[0]
    on=a>.35; d=np.diff(np.r_[0,on.astype(int),0]); S1=np.nonzero(d==1)[0]; E=np.nonzero(d==-1)[0]
    for i,(x,y) in enumerate(zip(S1,E)):
        gap=(S1[i+1]-y)*ST/60 if i+1<len(S1) else None; still=mv[max(0,y-3):y+3].max()<4 if y<len(N) else False
        why='caption/other name' if y in D and D[y][1]>.5 else 'edge/size/map'
        R.append((x*ST,y*ST,key[1],round((y-x)*ST/60,1),gap and round(gap,1),still,why))
R.sort(); b=[r for r in R if (r[4] and r[4]<9 and r[6][0]=='c') or r[3]<3]; print(len(R),'stands,',len(b),'blinks or flashes'); [print(*r) for r in b]
