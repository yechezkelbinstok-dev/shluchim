import sys, os, re, numpy as np; sys.path.insert(0, os.getcwd()); import film
if len(sys.argv) > 3: film.QUICK = {}
film.at.Atlas = lambda a: None; film.Film.plan = lambda s: None; film.FRONTS = {}; film.co.PUSH = []
F = film.Film(sys.argv[1]); np.save(sys.argv[2], F.f_old); print(sys.argv[1], len(F.f_old))
