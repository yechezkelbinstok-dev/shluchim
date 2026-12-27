# bare.py PART WAYS.npz: every stretch in which no country's name is on the picture, with how fast the camera goes
import sys,numpy as np,os; os.environ['NOWAYS']='1'; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import names_plan as NP
p=int(sys.argv[1]); z=np.load(sys.argv[2]); S=NP.Part(p); fr=z['fr']; M=len(fr); n=np.zeros(M,int); A,B=np.cos(S.rot[S.fr])*S.sc[S.fr],np.sin(S.rot[S.fr])*S.sc[S.fr]; ck=S.ck[S.fr]
for k in z.files:
    if k[0]!='u': continue
    w=z['w'+k[1:]]; d=w-ck; X=960+A*d[:,0]-B*d[:,1]; Y=540+B*d[:,0]+A*d[:,1]; n+=z[k]&(X>40)&(X<1880)&(Y>20)&(Y<1060)
v=np.hypot(S.pan,np.abs(S.zoom)*500); d=np.diff(np.r_[0,(n==0).astype(int),0]); n0=[int(q) for q in S.n0]; T=0
for a,b in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]):
    if b-a<20: continue
    j=int(np.searchsorted(n0,fr[a],'right'))-1; T+=b-a; print(S.clips[j],int(fr[a])-n0[j],int(fr[b-1])-n0[j],f'{(b-a)/10:.1f} s, of them still {int((v[a:b]<4).sum())/10:.1f} s')
print('all',T/10,'s')
