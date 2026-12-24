# p3tags.py: Part 3's town names and dots' names: does one step back for a caption and come again
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import part3 as p3,numpy as np,math
P=p3.Part3(); W,H=p3.W,p3.H; A={}
for f in range(0,P.n,10):
    cx,cy,sc=P.cam[f]
    for k,q in enumerate(P.tags):
        n,x,y,sd,a,b,sz=q[:7]; n=n.lstrip('*')
        if not a+30<f<b-30 or not sz: continue
        if len(q)>7 and math.log(sc)-math.log(.062)>0: continue
        x,y=(x-cx)*sc+W/2,(y-cy)*sc+H/2; bx=P.tagbox(x,y,n,P.gap(f,sc,n),sz,sd)
        if bx[0]<0 or bx[2]>W or bx[1]<0 or bx[3]>H: continue
        A.setdefault((k,n),[]).append((f,P.dim(f,(bx[0],bx[1],bx[2],bx[3]-sz*.1))))
for (k,n),v in A.items():
    d=np.array([q[1] for q in v]); 
    if d.min()<.6: i=np.nonzero(d<.6)[0]; print(n,'dimmed to',round(float(d.min()),2),'frames',v[i[0]][0],v[i[-1]][0],len(i)*10,'of',v[0][0],v[-1][0])
