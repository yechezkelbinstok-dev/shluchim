import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,names,numpy as np
film.at.Atlas=lambda a:None; F=film.Film('rr1930'); print(F.lost); i=[t[0] for t in F.T].index('Yaffo'); j={t[0]:k for k,t in enumerate(F.T)}
for n in ('Tel Aviv','Mikveh Yisroel','Bnei Brak','Petach Tikva','Yaffo','Rechovos','Lod'): print(n,[r for r in F.P.get(j[n],[])])
for f in range(4188,6079,90):
    v=F.view(f); print(f,round(float(F.sc[f]),2),{n:tuple(int(x) for x in v(np.array(F.T[j[n]][1:3],float))) for n in ('Tel Aviv','Yaffo','Mikveh Yisroel','Bnei Brak')}, next((q['text'][:25] for q in F.C['captions'] if q['f0']<=f<q['f1']),''))
