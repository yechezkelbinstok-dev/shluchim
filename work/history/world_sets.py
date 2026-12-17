# The world's borders on every day they changed, 16 June 1947 to 2019, for the world map g1947 (the film from 1947 to today
# as one clip: the owner, Dec 17, "the whole world needs to be shown for the rest of it", and the border changes on their own
# days while the clock runs, not at joins). One set per day (as cshapes_sets.py makes them: 'f' fills on the land, 'b' border
# lines, lon/lat), each written to OUT/YYYY-MM-DD.json; a day already written is skipped, so the run can be picked up again.
#   python3 -I world_sets.py REPO LAND.json OUT [workers]
# The days: 16 June 1947, each day a CShapes unit (data/history-borders-cshapes-world.geojson) starts or the day after one
# ends, and the days cshapes_sets.py's hand fixes end (15 Sept 1947: Istria, Fiume and Zara to Yugoslavia; 29 Oct 1956: the
# Tangier zone to Morocco).
import json, sys, os, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool

START, END = '1947-06-16', '2019-12-31'
BOX = (-180, -60, 180, 82)

def days(repo):
    G = json.load(open(os.path.join(repo, 'data/history-borders-cshapes-world.geojson')))['features']
    ds = {START, '1947-09-15', '1956-10-29'}
    for f in G:
        p = f['properties']
        if START < p['start'] <= END: ds.add(p['start'])
        e = (dt.date.fromisoformat(p['end']) + dt.timedelta(days=1)).isoformat()
        if START < e <= END: ds.add(e)
    return sorted(ds)

S = LAND = BB = None
def init(repo, landp):
    global S, LAND, BB
    from shapely.geometry import shape, box
    from shapely.ops import unary_union
    from cshapes_sets import Sets
    BB = box(*BOX)
    LAND = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open(landp))['features']]).intersection(BB).buffer(0)
    S = Sets(repo, LAND, world=True)

def one(args):
    d, out = args
    from cshapes_sets import make_set, D
    st = make_set(S.polities(D(d)), LAND, BB)
    tmp = os.path.join(out, d + '.tmp'); json.dump(st, open(tmp, 'w'), separators=(',', ':')); os.replace(tmp, os.path.join(out, d + '.json'))
    return d, len(st['f']), len(st['b'])

if __name__ == '__main__':
    repo, landp, out = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    os.makedirs(out, exist_ok=True)
    todo = [(d, out) for d in days(repo) if not os.path.exists(os.path.join(out, d + '.json'))]
    print(len(todo), 'days to make', flush=True)
    with Pool(n, initializer=init, initargs=(repo, landp)) as P:
        for d, nf, nb in P.imap_unordered(one, todo): print(d, nf, 'fills', nb, 'lines', flush=True)
