import sys; sys.path.insert(0, sys.argv[1]); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
F=film.Film(sys.argv[2])
for q in F.C.get('others') or []:
    print({k:(v if not isinstance(v,(list,dict)) else '..') for k,v in q.items()}); [print('   ',{k:(round(float(v),1) if isinstance(v,(int,float)) else type(v).__name__) for k,v in g.items()}) for g in q['segs']]
print([(t['a'],t['b'],t['go']) for t in F.trip])
import numpy as np
if len(sys.argv)>3:
    p=None
    for f in range(int(sys.argv[3]),int(sys.argv[4])):
        r=F.rest(f); k=[(len(L), [round(a,2) for _,a in L], round(float(sum(np.hypot(*np.diff(P,axis=0).T).sum() for P,_ in L))), round(float(a),2), nd) for _,L,_,a,nd in r]
        if f%20==0 or p is None or str(k)[:3]!=p: print(f,k)
        p=str(k)[:3]
