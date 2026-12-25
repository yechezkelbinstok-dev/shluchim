import sys; sys.path.insert(0, sys.argv[1]); import film
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
for c in film.PARTS:
    F = film.Film(c); S = F.DS; q = 0
    for f in range(1, len(S) + 1):
        if f == len(S) or S[f] != S[f - 1]: print(c, q, f - q, S[q][2], S[q][1], S[q][0], flush=True); q = f
