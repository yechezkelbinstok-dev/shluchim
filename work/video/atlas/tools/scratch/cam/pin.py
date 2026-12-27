# pin.py PART IN.npz OUT.npz "NAME|YEAR@clip:frame=x,y" ...: a name's place set by hand: all the frames round that one in which it stands at one place on the land move together, so that it is at x,y (px) in that frame
import sys,os,numpy as np; os.environ['NOWAYS']='1'; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))
import names_plan as NP
p=int(sys.argv[1]); S=NP.Part(p); Z=dict(np.load(sys.argv[2])); fr=Z['fr']; n0=[int(q) for q in S.n0]
for t in sys.argv[4:]:
    n,r=t.split('@'); a,xy=r.split('='); c,F=a.split(':'); x,y=map(float,xy.split(',')); f=n0[S.clips.index(c)]+int(F); m=int(np.searchsorted(fr,f)); k=[q for q in Z if q[0]=='w' and q[1:].startswith(n)]; k=[q for q in k if Z['u'+q[1:]][m]] or k; k=k[0]; w=Z[k]
    A,B=np.cos(S.rot[fr[m]])*S.sc[fr[m]],np.sin(S.rot[fr[m]])*S.sc[fr[m]]; d=w[m]-S.ck[fr[m]]; X,Y=960+A*d[0]-B*d[1],540+B*d[0]+A*d[1]; q=A*A+B*B; g=S.ck[fr[m]]+np.array((A*(x-960)+B*(y-540),-B*(x-960)+A*(y-540)))/q
    i=j=m; e=1.5
    while i>0 and np.hypot(*(w[i-1]-w[i]))<e: i-=1
    while j<len(fr)-1 and np.hypot(*(w[j+1]-w[j]))<e: j+=1
    z=lambda i: (lambda h: f'{S.clips[h]}:{int(fr[i])-n0[h]}')(int(np.searchsorted(n0,fr[i],'right'))-1)
    w=w.copy(); w[i:j+1]+=g-w[m]; Z[k]=w; u=Z['u'+k[1:]].copy(); a0=b0=m
    def seen(q):                                                        # (it stays up till the last of it is out of the picture, and is there before the first of it comes in)
        A,B=np.cos(S.rot[fr[q]])*S.sc[fr[q]],np.sin(S.rot[fr[q]])*S.sc[fr[q]]; d=w[q]-S.ck[fr[q]]; return -110<960+A*d[0]-B*d[1]<2030 and -40<540+B*d[0]+A*d[1]<1120
    while a0>i and u[a0-1]: a0-=1
    while b0<j and u[b0+1]: b0+=1
    while a0>i and seen(a0-1): a0-=1; u[a0]=True
    while b0<j and seen(b0+1): b0+=1; u[b0]=True
    Z['u'+k[1:]]=u; print(k[1:],f'({X:.0f},{Y:.0f}) -> ({x:.0f},{y:.0f})',z(i),'to',z(j),'up',int(Z['u'+k[1:]][i:j+1].sum())/10,'s')
np.savez_compressed(sys.argv[3],**Z)
