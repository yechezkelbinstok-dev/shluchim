import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.Film.plan=lambda s:None
F=film.Film('poland'); G=F.C['legs']; print([(i,g['mode'],round(g['d0']),round(g['d1'])) for i,g in enumerate(G)])
j=[i for i,g in enumerate(G) if g['mode']=='sea']; d=G[j[0]]['d1']; m=(F.pd>d-260)&(F.pd<d+260); inv=film.pc.tr('west')[1]
for p,q in zip(F.path[m],F.pd[m]): lo,la=inv.transform(p[0]*1000,-p[1]*1000); print(round(q-d,1),round(lo,2),round(la,2),end=' | ')
