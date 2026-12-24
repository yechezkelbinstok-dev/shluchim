# names that go away and come back while their place is in the picture the whole time: python3 blink.py CODE_DIR CLIP
import sys; sys.path.insert(0,sys.argv[1]); import os; os.chdir(sys.argv[1]); import film, names, numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
F=film.Film(sys.argv[2]); N=len(F.date); n=0
def scr(x,y):
    r=F.cam[:,3]; A,B=np.cos(r)*F.sc,np.sin(r)*F.sc; cx,cy=F.ck[:,0],F.ck[:,1]; return 960+A*(x-cx)-B*(y-cy),540+B*(x-cx)+A*(y-cy)
for kind,P,T in (('town',F.P,lambda i:F.T[i][:3]),('country',F.PC,lambda i:(F.N[i][2],*F.N[i][3:5]))):
    for i,R in P.items():
        nm,x,y=T(i); R=sorted(R,key=lambda r:r[0]); X,Y=scr(x,y); inn=(X>40)&(X<1880)&(Y>40)&(Y<1040)
        for p,q in zip(R,R[1:]):
            a,b=int(p[1]),int(q[0])
            if 0<b-a<N and inn[max(0,a):b].all(): n+=1; print(kind,nm.replace('\n',' '),a,b,'gone %.1f s'%((b-a)/60),str(np.datetime64(int(F.date[a]),'ms'))[:10],'scale %.2f..%.2f'%(F.sc[a],F.sc[min(b,N-1)]))
print(sys.argv[2],'total',n)
