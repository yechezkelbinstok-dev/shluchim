import sys,json,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,prep_common as pc
film.at.Atlas=lambda a:None; film.Film.plan=lambda s:None; film.FRONTS={}
for c in sys.argv[1:]:
    F=film.Film(c); inv=pc.tr(F.area)[1]; ll=lambda q:tuple(round(float(v),3) for v in inv.transform(q[0]*1000,-q[1]*1000))
    V=[(d,F.C.get('rename',{}).get(p['name'],p['name']) if F.C.get('rename') else p['name']) for p in F.C.get('places') or [] for d in p['visits']]
    for k,g in enumerate(F.C['legs']):
        P=F.path[(F.pd>=g['d0']-1e-6)&(F.pd<=g['d1']+1e-6)]; L=np.hypot(*np.diff(P,axis=0).T).sum(); n=lambda d:min(V,key=lambda q:abs(q[0]-d))[1]
        print(c,k,n(g['d0']),'>',n(g['d1']),g.get('mode') or g.get('kind') or '',round(L),'km, crow',round(float(np.hypot(*(P[0]-P[-1])))),len(P),'NEW' if k in F.new else '',ll(P[0]),ll(P[-1]))
    print({k:str(v)[:80] for k,v in F.C['legs'][0].items()})
