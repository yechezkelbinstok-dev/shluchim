import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,names,prep_common as pc,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
clip,f0,f1,txt=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; F=film.Film(clip)
i=next(i for i,n in enumerate(F.N) if n[2].replace('\n',' ')==txt and n[0]<=str(np.datetime64(int(F.date[(f0+f1)//2]),'ms'))[:10]<n[1]); n=F.N[i]; print(n,F.PC.get(i))
P=[tuple(map(float,a.split(','))) for a in sys.argv[5:]] or [None]; sz,ls=n[5],n[6]; L=n[2].split('\n'); w=max(F.w(v,'m',sz,ls) for v in L); h=sz*1.35*len(L)-sz*.2
for q in P:
    xy=np.array([n[3:5]] if q is None else [np.ravel(pc.ll2(q[0],q[1],F.area))],float); out=[]
    for f in range(f0,f1,30):
        p=F.view(f)(xy)[0]; b=(p[0]-w/2,p[1]-h/2,p[0]+w/2,p[1]+h/2); r=''
        if not(b[0]>10 and b[2]<1910 and b[1]>8 and b[3]<1072): r+='o' if (b[2]<0 or b[0]>1920 or b[3]<0 or b[1]>1080) else 'x'
        if b[0]<493 and b[1]<193: r+='t'
        for c in F.C['captions']:
            if c['f0']<=f<c['f1']:
                cw,cl=F.caps(c)
                if b[0]<960+cw/2+35 and b[2]>960-cw/2-35 and b[3]>1016-(len(cl)-1)*56-57: r+='c'
        d=F.dist[f]; o=[Q for Q,*_ in F.lines(f)]; g=next((g for g in F.C['legs'] if g['d0']<=d+1 and d<g['d1']-.5),None)
        if g: o.append(F.path[(F.pd>=g['d0'])&(F.pd<=g['d1'])])
        if o:
            k=F.view(f)(np.vstack([F.dense(Q,6/F.sc[f]) for Q in o]))
            if ((k[:,0]>b[0]-5)&(k[:,0]<b[2]+5)&(k[:,1]>b[1]-4)&(k[:,1]<b[3]+4)).any(): r+='l'
        for t,rr in F.P.items():
            T=F.T[t]
            for a,e,side,look,*_ in rr:
                if a<=f<=e and (T[3]=='place' or look in('hq','place','mid')):
                    X,Y=F.view(f)(np.array([T[1:3]],float))[0]; B=F.boxes(T[0],look,np.array([X]),np.array([Y]))[side]; B=[float(np.ravel(z)[0]) for z in B]
                    if b[0]<B[2]+5 and b[2]>B[0]-5 and b[1]<B[3]+3 and b[3]>B[1]-3: r+=f'[{T[0]}]'
        out.append(r or '.')
    print(q,' '.join(out))
