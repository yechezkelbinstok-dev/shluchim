# The colours the film has used so far, for world_borders.py (TINTS): run in WORK/design with the pieces in journeys/.
#   python3 -I tint_all.py OUT.json
# 6g (nesius)'s colours first, then each later old piece's for the countries 6g never had (6h ... 6r, in film order), then the
# United States and Canada as paris (6f) ends with them, the join being at New York harbour (HANDOFF: "keep the colours paris
# ends with for the United States and Canada ... and 6g's TINT for the rest"). Written down Dec 20: the first tint_all.json
# was merged by hand on the old machine and lost with it.
import sys, json, importlib.util
def tint(name):
    spec = importlib.util.spec_from_file_location(name, f'journeys/{name}.py'); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return dict(m.JOURNEY.get('tint') or getattr(m, 'TINT', {}) or {})
ORDER = ['nesius', 'mivtzoim', 'chabad_house', 'hakhel', 'tut_altz', 'p1991a', 'stroke', 'p1992', 'gimmel_tammuz', 'p2006', 'p2008', 'today']
T = {}
for p in ORDER:
    for n, c in tint(p).items(): T.setdefault(n, c)
P = tint('paris')
for n in ('United States of America', 'Canada', 'Dominion of Canada'):
    if n in P: T[n] = P[n]
json.dump(T, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0)
print(len(T), 'colours')
