# the pieces of the kept map in which a country can be seen:  seen_land.py COUNTRY CLIP...   (for drawing only those again when its colour or border changes)
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,skia,math,json,countries as co
film.at.Atlas=lambda a:None; import names; names.plan=lambda F,c=None:[setattr(F,k,{}) for k in ('P','PC','last')]; col=co.COL[sys.argv[1]]
for c in sys.argv[2:]:
    F=film.Film(c); o=set(); N=len(F.date)
    for f in range(0,N,40):
        k=f//500*500
        if k in o: continue
        i=int(np.searchsorted(F.S0,F.date[f],'right')-1); fi,_=F.seen(F.S[max(0,i)][0],F.sc[f],f); s=skia.Surface(192,108); v=s.getCanvas(); v.clear(0); sc=F.sc[f]; M=skia.Matrix(); M.setTranslate(-float(F.ck[f][0]),-float(F.ck[f][1])); M.postRotate(math.degrees(F.cam[f,3])); M.postScale(sc,sc); M.postTranslate(960,540); M.postScale(.1,.1); v.concat(M)
        for q,p in fi:
            if q==col: v.drawPath(p,skia.Paint(Color=0xFFFFFFFF))
        if s.makeImageSnapshot().toarray()[...,3].any(): o.add(k)
    print(c,N,sorted(o),flush=True)
