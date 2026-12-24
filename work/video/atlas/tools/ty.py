import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,prep_common as pc
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}; F=film.Film('rr1930'); inv=pc.tr('west')[1]
for t in F.T:
    lo,la=inv.transform(t[1]*1000,-t[2]*1000)
    if 33.9<lo<36.6 and 29.4<la<34: print(t[0],t[3],round(lo,3),round(la,3),t[4] if t[3]!='place' else t[4].get('imp'))
print(F.C.get('town_from'))
import collections; print(len(F.T),collections.Counter(t[3] for t in F.T))
