# where the countries' names stand: python3 land.py CLIP F,F,...
import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1])
for f in map(int,sys.argv[2].split(',')):
    o=[]
    for i,R in s.PC.items():
        if any(a<=f<e for a,e,*_ in R):
            p=np.array(s.mv[i][f] if i in s.mv else s.N[i][3:5],float); X=s.view(f)(np.atleast_2d(p))[0]; o.append((s.N[i][2].replace('\n',' '),[int(v) for v in X],[round(float(v),1) for v in p],'moves' if i in s.mv else ''))
    print(f,round(float(s.sc[f]),2),*o)
