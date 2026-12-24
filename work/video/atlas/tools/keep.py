# names_kept.json from plans of the clips (names.py keeps names where they were in the copy that was looked at):   python3 keep.py CODEDIR OUT.json CLIPS
import sys, json; sys.path.insert(0, sys.argv[1]); import film
film.at.Atlas = lambda a: None; film.FRONTS = {}; o = {}
for c in sys.argv[3].split(','):
    F = film.Film(c); o[c] = {'n': len(F.date), 'T': {f'{F.T[i][0]}|{F.T[i][1]:.0f}|{F.T[i][2]:.0f}': [[int(r[0]), int(r[1]), int(r[2])] for r in R] for i, R in F.P.items() if R}}
open(sys.argv[2], 'w').write('{\n' + ',\n'.join(f' "{k}": {json.dumps(v, ensure_ascii=False)}' for k, v in o.items()) + '\n}\n')
