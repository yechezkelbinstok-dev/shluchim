import sys,os,json,numpy as np; sys.path.insert(0,os.getcwd()); import film,landways
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
F=film.Film('alter_rebbe'); f=12110; t=F.cam[f,3]; k=next(i for i,q in enumerate(film.co.NAMES) if q[2].startswith('T’CHUM') and q[0]=='1791-12-23'); p=landways.moving(F)[k][f]
d=(p-F.ck[f])*F.sc[f]; x,y=960+np.cos(t)*d[0]-np.sin(t)*d[1],540+np.sin(t)*d[0]+np.cos(t)*d[1]; X=np.array([x-960,y-14-540])/F.sc[f]; q=F.ck[f]+np.array([np.cos(t)*X[0]+np.sin(t)*X[1],-np.sin(t)*X[0]+np.cos(t)*X[1]]); print((x,y),p,q)
z=np.load('names_plan/ways1.npz'); D={n:z[n] for n in z.files}; fr=D['fr']; m=(fr>=11764)&(fr<=12660); D['wT’CHUM HAMOSHAV|1791-12-23'][m]=q; D['uT’CHUM HAMOSHAV|1791-12-23'][m]=True; np.savez_compressed('names_plan/ways1.npz',**D)
J=json.load(open('names_plan/part1.json'))
for v in J['towns'].values():
    for s in v['on']:
        if s[1]==11998 and s[3]==90: s[1]=11956; s[3]=72
json.dump(J,open('names_plan/part1.json','w')); print([ (v['name'],v['on']) for v in J['lands'].values() if 'CHUM' in v['name']])
