# captions, dates and rides of a stretch: python3 capl.py CLIP FROM TO
import sys,os; sys.path.insert(0,os.getcwd()); import film,numpy as np
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); A,B=map(int,sys.argv[2:4]); d=lambda f:str(np.datetime64(int(s.date[f]),'ms'))[:10]
for c in s.C['captions']:
    if A<=c['f0']<B: print(int(c['f0']),int(c['f1']),d(int(c['f0'])),d(min(int(c['f1']),len(s.date)-1)),c['text'])
