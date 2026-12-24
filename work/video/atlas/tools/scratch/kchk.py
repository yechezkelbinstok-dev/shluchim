import sys,pickle; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,warflow,numpy as np
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in ('rashab','frierdiker_rebbe'):
    F=film.Film(c); q=pickle.load(open(film.at.D+f'/fronts/flow_{c}.pkl','rb')); print(c,len(F.date),'key holds',q['key']==warflow.key(F.date/86400000.)); 
    if c=='rashab': [print(x['f0'],x['f1'],x['text']) for x in F.C['captions'] if 5900<x['f0']<9300]; print('width',film.width('NATIONALISTS','m',19,3))
