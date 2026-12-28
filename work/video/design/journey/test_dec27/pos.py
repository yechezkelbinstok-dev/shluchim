import sys,os,json,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
F=film.Film('alter_rebbe')
def scr(f,p): t=F.cam[f,3]; d=(np.array(p)-F.ck[f])*F.sc[f]; return round(960+np.cos(t)*d[0]-np.sin(t)*d[1]),round(540+np.sin(t)*d[0]+np.cos(t)*d[1])
LL={'Lubavitch':(30.97,54.83),'Polotzk':(28.78,55.49),'Horodok':(29.99,55.46),'Disna':(28.22,55.57),'Dokshitz':(27.77,54.9),'Velizh':(31.2,55.6),'Vitebsk':(30.2,55.19),'Liozna':(30.8,55.02),'Nevel':(29.93,56.02),'Novgorod':(31.27,58.52),'Mezhibuzh':(27.41,49.44)}
P={n:np.array(film.pc.ll2(*q,F.area)).ravel() for n,q in LL.items()}
for f in (11824,11950,12000,12110,12200,12260,12330): print(f,round(F.sc[f],2),{n:scr(f,p) for n,p in P.items() if n!='Mezhibuzh'})
print([(f,scr(f,P['Mezhibuzh'])) for f in range(60,220,12)])
