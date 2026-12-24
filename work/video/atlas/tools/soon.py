# names_soon.json: which names, standing at the end of one clip, he comes to at the start of the next (names.py leaves room for his dot from the start, so that no name moves at a join):   python3 soon.py CODEDIR OUT.json
import sys, json; sys.path.insert(0, sys.argv[1]); import film
film.at.Atlas = lambda a: None; film.FRONTS = {}; L = []
for c in film.PARTS: F = film.Film(c); L.append((c, F.area, F.first, {F.T[i][0] for i, R in F.P.items() if R[-1][1] > len(F.date)}))
o = {}; nxt = {}
for i in range(len(L) - 1, -1, -1):
    c, area, first, end = L[i]; o[c] = sorted(n for n in end if nxt.get(n)); wide = {n: st or thr and n in o[c] for n, (st, thr) in first.items()}; nxt = wide if i and L[i - 1][1] == area else {}
json.dump(o, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1); print({k: v for k, v in o.items() if v})
