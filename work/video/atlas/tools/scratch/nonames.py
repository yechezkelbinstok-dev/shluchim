# nonames.py CODEDIR: where the camera stands (4 s and more) and no country has its name, or a land that fills a good part of the picture has none
import sys,os,json; sys.path.insert(0,sys.argv[1]); import film,numpy as np,prep_common as pc
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}
_h={}
for c in film.PARTS:
    F=film.Film(c); v=np.r_[0,np.hypot(*np.diff(F.ck,axis=0).T)*F.sc[1:]+np.abs(np.diff(np.log(F.sc)))*960]; q=np.r_[0,(v<.25).astype(int),0]; d=np.diff(q)
    for a,b in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]):
        if b-a<240: continue
        f=(a+b)//2; up=[]
        for i,R in F.PC.items():
            for r in R:
                if r[0]<=f<r[1]:
                    x,y=F.N[i][3:5]; X,Y=F.view(f)(np.array([[x,y]],float))[0]
                    if 0<X<1920 and 0<Y<1080: up.append(F.N[i][2].replace('\n',' '))
        t=pc.tr(F.area)[1]; P=[t.transform((F.ck[f][0]+dx/F.sc[f])*1000,-(F.ck[f][1]+dy/F.sc[f])*1000) for dx,dy in ((-960,-540),(960,540))]
        print(c,a,b,str(np.datetime64(int(F.date[f]),'ms'))[:10],f'{(b-a)/60:.0f}s','lon %.1f-%.1f lat %.1f-%.1f'%(P[0][0],P[1][0],P[1][1],P[0][1]),'|',', '.join(up) or '---')
