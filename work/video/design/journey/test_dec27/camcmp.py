import sys,os,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); np.savez(sys.argv[2],ck=s.ck,sc=s.sc,date=s.date,dist=s.dist)
