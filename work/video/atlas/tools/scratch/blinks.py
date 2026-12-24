# blinks.py PART [max s]: names that go out in view and come back in view within so many seconds, and what the camera did
import sys,json,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
p=int(sys.argv[1]); lim=float(sys.argv[2]) if len(sys.argv)>2 else 5; d=json.load(open(f'/home/user/shetachim/work/video/atlas/names_plan/part{p}.json')); C=sorted((r['from'],c,r['n']) for c,r in d['clips'].items()); FS={}
def F(c):
    if c not in FS: FS[c]=film.Film(c)
    return FS[c]
def sc(f): q=[z for z in C if z[0]<=f][-1]; s=F(q[1]).sc; return s[min(len(s)-1,max(0,f-q[0]))]
o=[]
for g in('towns','lands'):
    for k,v in d[g].items():
        for (a,b,x,y),(a2,b2,x2,y2) in zip(v['on'],v['on'][1:]):
            if y and x2 and a2-b<lim*60: q=[z for z in C if z[0]<=b][-1]; L=np.array([sc(f) for f in range(b,a2,4)] or [sc(b)]); o.append((q[1],b-q[0],a2-q[0],v.get('name',k).replace('\n',' '),round(float(sc(b)),2),round(float(L.min()),2),round(float(L.max()),2),round(float(sc(a2)),2)))
o.sort(); print(len(o),'blinks'); [print(*t) for t in o]
