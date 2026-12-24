# every time a name comes or goes in the middle of the picture: python3 inout.py CODE_DIR CLIP
import sys; sys.path.insert(0,sys.argv[1]); import os; os.chdir(sys.argv[1]); import film,names,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
F=film.Film(sys.argv[2]); N=len(F.date); r=F.cam[:,3]; A,B=np.cos(r)*F.sc,np.sin(r)*F.sc; o=[]
for P,T in ((F.P,lambda i:F.T[i][:3]),(F.PC,lambda i:(F.N[i][2].replace('\n',' '),*F.N[i][3:5]))):
    for i,R in P.items():
        n,x,y=T(i); X=960+A*(x-F.ck[:,0])-B*(y-F.ck[:,1]); Y=540+B*(x-F.ck[:,0])+A*(y-F.ck[:,1])
        for q in R:
            for f,w in ((int(q[0]),'comes'),(int(q[1]),'goes')):
                if 0<f<N-1 and 40<X[f]<1880 and 40<Y[f]<1040: o.append((f,n,w,round(X[f]),round(Y[f])))
for q in sorted(o): print(*q)
print(sys.argv[2],'total',len(o),'at',len({q[0]//30 for q in o}),'moments')
