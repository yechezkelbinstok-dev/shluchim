# edges.py PART WAYS: names cut by the picture's edge (5 to 95 % of them in it) for longer than 1.5 s, and names within 60 px of it for longer than 4 s
import sys,pickle,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import countries as co
part=int(sys.argv[1]); z=np.load(sys.argv[2]); fr=z['fr']; C=list(map(str,z['clips'])); n0=z['n0']; CAM,NN,WW=pickle.load(open(f'/dev/shm/cams{part}.pkl','rb')); x,y,sc,r=(CAM[j][fr] for j in range(4)); L=[]
for k in [k for k in z.files if k[0]=='w' and 'u'+k[1:] in z.files]:
    i=next((i for i,q in enumerate(NN) if f'{q[2]}|{q[0]}'.replace('\n','~')==k[1:]),None)
    if i is None: continue
    W,u=z[k],z['u'+k[1:]]&~z['c'+k[1:]]; h=NN[i][5]*1.35*len(co.lines(co.NAMES[i][2]))-NN[i][5]*.2; w=WW[i]; a,b=np.cos(r)*sc,np.sin(r)*sc; dx,dy=W[:,0]-x,W[:,1]-y; X,Y=960+a*dx-b*dy,540+b*dx+a*dy; x0=X-w/2
    if len(NN[i])>7: x0=X-w+89
    s=np.clip((np.minimum(x0+w,1920)-np.maximum(x0,0))/w,0,1)*np.clip((np.minimum(Y+h/2,1080)-np.maximum(Y-h/2,0))/h,0,1); near=np.minimum.reduce([x0,1920-x0-w,Y-h/2,1080-Y-h/2])
    for nm,m,t in (('CUT',u&(s>.05)&(s<.95),15),('near',u&(s>=.95)&(near<45),40)):
        d=np.diff(np.r_[0,m.astype(int),0])
        for p,q in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]):
            if q-p>=t: g=int(fr[p]); j=int(np.searchsorted(n0,g,'right'))-1; L.append((nm,-(q-p)/10,k[1:].split('|')[0],f'{C[j]}:{g-int(n0[j])}'))
for l in sorted(L): print('%-5s %5.1f s %-24s %s'%(l[0],-l[1],l[2],l[3]))
