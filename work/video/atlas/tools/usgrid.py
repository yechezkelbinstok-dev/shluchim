import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,names,prep_common as pc,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
clip,f0,f1,sz,ls,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); txt='UNITED STATES' if H==1 else 'UNITED\nSTATES'
F=film.Film(clip); fr=np.arange(f0,min(f1,len(F.date)),30); L=txt.split('\n'); w=max(F.w(v,'m',sz,ls) for v in L); h=sz*1.35*len(L)-sz*.2; print('box',w,h)
G=[(lo,la) for la in np.arange(35,46,.5) for lo in np.arange(-96,-72,.75)]; xy=np.array([np.ravel(pc.ll2(lo,la,F.area)) for lo,la in G]); ok=np.zeros((len(fr),len(G)),bool); why={}
for j,f in enumerate(fr):
    p=F.view(f)(xy); B=np.stack([p[:,0]-w/2,p[:,1]-h/2,p[:,0]+w/2,p[:,1]+h/2],1); a=(B[:,0]>10)&(B[:,2]<1910)&(B[:,1]>8)&(B[:,3]<1072); a&=~((B[:,0]<493)&(B[:,1]<193)); inv=a.copy()
    for q in F.C['captions']:
        if q['f0']<=f<q['f1']: cw,cl=F.caps(q); a&=~((B[:,0]<960+cw/2+35)&(B[:,2]>960-cw/2-35)&(B[:,3]>1016-(len(cl)-1)*56-57))
    d=F.dist[f]; o=[P for P,*_ in F.lines(f)]; g=next((g for g in F.C['legs'] if g['d0']<=d+1 and d<g['d1']-.5),None)
    if g: o.append(F.path[(F.pd>=g['d0'])&(F.pd<=g['d1'])])
    if o:
        q=F.view(f)(np.vstack([F.dense(P,6/F.sc[f]) for P in o]))
        for i in np.nonzero(a)[0]:
            b=B[i]
            if ((q[:,0]>b[0]-5)&(q[:,0]<b[2]+5)&(q[:,1]>b[1]-4)&(q[:,1]<b[3]+4)).any(): a[i]=False
    ok[j]=a
def best(m):
    r=0;c=0;e=0
    for k,v in enumerate(m):
        c=c+1 if v else 0
        if c>r: r,e=c,k
    return r,e
R=sorted(((best(ok[:,i])[0]*.5,ok[:,i].sum()*.5,G[i],fr[best(ok[:,i])[1]]) for i in range(len(G))),reverse=True)[:14]
for r in R: print('longest %.0f s, in all %.0f s'%r[:2],r[2],'until',r[3])
