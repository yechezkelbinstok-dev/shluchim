import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; film.Film.plan=lambda s:None
for p in (film.PARTS[:6], film.PARTS[6:]):
    for c in p:
        F=film.Film(c); print('##',c)
        for q in F.C['captions']: print(int(q['f0']),int(q['f1']),str(F.date[int(min(max(q['f0'],0),len(F.date)-1))])[:10],q.get('text') or q)
