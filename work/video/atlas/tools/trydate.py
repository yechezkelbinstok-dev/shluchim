# a second spot from a day on:  trydate.py CLIP NAME DAY lon,lat …
import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,countries as co,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}
clip,name,day=sys.argv[1:4]; name=name.replace('\\n','\n'); k=next(k for k,n in enumerate(co.NAMES) if n[2]==name and (n[0] or '')<=day<(n[1] or '9')); o=co.NAMES[k]; co.NAMES[k]=(o[0],day,*o[2:]); co.NAMES.append(None)
for q in sys.argv[4:]:
    lo,la=map(float,q.split(',')); co.NAMES[-1]=(day,o[1],o[2],lo,la,*o[5:]); F=film.Film(clip)
    print(clip,repr(name),q,F.PC.get(k),F.PC.get(len(co.NAMES)-1),'lost',F.lost,flush=True)
