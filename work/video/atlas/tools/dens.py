import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,names,numpy as np
film.at.Atlas=lambda a:None; F=film.Film(sys.argv[1]); 
for st in (1,2):
    names.STRICT=st; names.plan(F); N=len(F.date); cnt=[]; ev=0
    for f in range(0,N,120):
        v=F.view(f); n=0
        for i,R in F.P.items():
            if any(a<=f<b for a,b,*_ in R): X,Y=v(np.array(F.T[i][1:3],float)); n+=0<X<1920 and 0<Y<1080
        cnt.append(n)
    ev=sum(r[4]+r[5] for R in F.P.values() for r in R); L=sum(b-a for R in F.PC.values() for a,b,*_ in R)/N
    print(st,'names on the picture: mean',round(np.mean(cnt),1),'least',min(cnt),'most',max(cnt),'comings/goings in zooms',ev,'countries on',round(L,2), 'zoom share',round(names.looks(F)[2].mean(),2))
