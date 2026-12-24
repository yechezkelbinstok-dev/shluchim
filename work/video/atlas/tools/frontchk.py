# how even the other fronts move:  frontchk.py CLIP   (1812, 1915, 1939, 1940): the land that changes hands every six frames, and how fast the front goes on the picture
import sys,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,names,fronts as fr
from scipy.ndimage import distance_transform_edt as edt,label
film.at.Atlas=lambda a:None; names.plan=lambda F,c=None:[setattr(F,k,{}) for k in ('P','PC','last')]; c=sys.argv[1]; F=film.Film(c)
for x in F.fronts:
    i=np.nonzero((x.t>x.a-1)&(x.t<x.b+1))[0]; L={}; P=None; o=[]; st=max(6,len(i)//400*6//6)
    for f in range(i[0],i[-1]+1,st):
        m=[L.setdefault(q,fr.land(x.G,x.w['on'],q))&(p>0) for p,_,q in x.w['held'](x.Z,min(x.t[f],x.b))]
        if P is not None:
            v=0
            for a,b in zip(P,m):
                g=(a^b)
                if a.any() and g.any(): v=max(v,np.percentile(np.maximum(edt(~a),edt(a))[g],98))
            o.append((f,v*fr.ST*F.sc[f]*60/st,sum(int((a^b).sum()) for a,b in zip(P,m))*fr.ST**2,sum(label(b)[1] for b in m)))
        P=m
    o=np.array(o); print(c,x.w['on'],'frames',i[0],i[-1],'step',st,'| px/s middle',round(np.median(o[:,1])),'95th',round(np.percentile(o[:,1],95)),'most',round(o[:,1].max()),'at',int(o[o[:,1].argmax(),0]),'| km2 a step: middle',round(np.median(o[:,2])),'95th',round(np.percentile(o[:,2],95)),'most',round(o[:,2].max()),'at',int(o[o[:,2].argmax(),0]),'| pieces',sorted({int(q) for q in o[:,3]}))
