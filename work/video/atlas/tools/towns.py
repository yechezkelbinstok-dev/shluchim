import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,numpy as np,prep_common as pc,json
film.at.Atlas=lambda a:None; film.FRONTS={}
G=[l.split('\t') for l in open('/tmp/claude-0/s/744041121381/scratchpad/geon/c.txt',encoding='utf-8')]; LA=np.array([float(g[4]) for g in G]); LO=np.array([float(g[5]) for g in G]); PO=np.array([int(g[14]) for g in G])
seen={}
for c in sys.argv[1].split(','):
    F=film.Film(c); inv=pc.tr(F.area)[1]
    for i,t in enumerate(F.T):
        lo,la=inv.transform(t[1]*1000,-t[2]*1000)
        k=(t[0],round(lo,3),round(la,3))
        if k in seen: seen[k][1].append(c); continue
        d=np.hypot((LO-lo)*111.2*np.cos(np.radians(la)),(LA-la)*111.2); j=np.argsort(d)[:6]; seen[k]=([(G[q][2],round(float(d[q]),1),int(PO[q])) for q in j if d[q]<15],[c],bool(F.P.get(i)))
json.dump([[*k,*v] for k,v in seen.items()],open(sys.argv[2],'w'))
for k,v in sorted(seen.items()):
    if not v[0] or v[0][0][1]>.9: print(*k,v[1][:2],'shown' if v[2] else '-',v[0][:4])
