import sys,pickle; sys.path.insert(0,'.'); import film,numpy as np, warflow as flow
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
c=sys.argv[1]; s=film.Film(c); q=pickle.load(open(f'{film.at.D}/fronts/flow_{c}.pkl','rb')); t=np.array(s.date,float)/86400000.
print(c,'t' in q, q['key'], 'date',flow.key(t), 'st', flow.key(s.t) if hasattr(s,'t') else '-', list(q)[:6])
