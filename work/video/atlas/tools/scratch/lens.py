import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film, numpy as np
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in sys.argv[1:]: F=film.Film(c); print(c,len(F.date),flush=True)
