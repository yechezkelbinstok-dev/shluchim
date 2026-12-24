import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None
F=film.Film('paris'); 
for n,lo,la in film.FLY['paris'][0]:
    t=np.array(film.pc.ll2(lo,la,'west'),float).ravel(); r=np.array([np.hypot(*(F.at_d(d)[0]-t)) for d in F.dist[:1700]])*F.sc[:1700]; i=int(r.argmin()); v=np.abs(np.diff(r)); print(n,i/60,r[i], 'frames under 4 px',int((r<4).sum()),'speeds',np.round(v[i-60:i+60:8],2))
