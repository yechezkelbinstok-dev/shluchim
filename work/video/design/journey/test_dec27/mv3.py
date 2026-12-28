import sys,os,json,numpy as np; sys.path.insert(0,os.getcwd()); import film,landways
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
F=film.Film('alter_rebbe')
def inv(f,x,y): t=F.cam[f,3]; X=np.array([x-960,y-540])/F.sc[f]; return F.ck[f]+np.array([np.cos(t)*X[0]+np.sin(t)*X[1],-np.sin(t)*X[0]+np.cos(t)*X[1]])
def scr(f,p): t=F.cam[f,3]; d=(np.array(p)-F.ck[f])*F.sc[f]; return round(960+np.cos(t)*d[0]-np.sin(t)*d[1]),round(540+np.sin(t)*d[0]+np.cos(t)*d[1])
D={n:v for n,v in np.load('names_plan/ways1.npz').items()}; fr=D['fr']
r=inv(0,1545,482); m=fr<=1000; D['wRUSSIAN EMPIRE|1745-01-01'][m]=r; D['uRUSSIAN EMPIRE|1745-01-01'][m]=True
t=np.array(film.pc.ll2(29.4,51.35,F.area)).ravel(); m=(fr>=11764)&(fr<=12660); D['wT’CHUM HAMOSHAV|1791-12-23'][m]=t; D['uT’CHUM HAMOSHAV|1791-12-23'][m]=True
np.savez_compressed('names_plan/ways1.npz',**D)
print('russia',r.round(1),[(f,scr(f,r)) for f in (0,72,150,200,240,260,280)]); print('tchum',t.round(1),[(f,scr(f,t)) for f in range(11824,12640,60)])
