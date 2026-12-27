# joins.py: the camera at the end of each clip beside the camera at the start of the next (px on the picture, zoom), so that no join jumps
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, film
film.at.Atlas = lambda a: None; film.co.PUSH = []; film.FRONTS = {}; film.Film.plan = lambda s: None; L = None
for c in 'alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe rr1930 poland france chicago paris'.split():
    F = film.Film(c)
    if L: d = (F.ck[0] - L[1]) * L[2]; print(f'{L[0]} -> {c}: {np.hypot(*d):.1f} px, zoom {F.sc[0] / L[2]:.4f}' if F.area == L[3] else f'{L[0]} -> {c}: another projection', d.round(1))
    L = c, F.ck[-1].copy(), F.sc[-1], F.area
