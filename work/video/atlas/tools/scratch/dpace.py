import sys; sys.path.insert(0, sys.argv[1]); import film, numpy as np
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
F = film.Film(sys.argv[2]); d = F.date.astype('datetime64[ms]').astype('datetime64[D]'); a, b = int(sys.argv[3]), int(sys.argv[4]); p = a
for f in range(a + 1, b):
    if d[f] != d[f - 1]: print(p, f - p, d[p]); p = f
print([(q['text'][:40], round(q['f0']), round(q['f1'])) for q in F.C['captions'] if a - 400 < q['f0'] < b]); print(F.C.get('full_dates'), F.C.get('month_only'))
