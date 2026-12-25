# The mountains under Part 3's map (the owner, Dec 25, note 282: "do the topographic layer"): python3 prep_relief.py -> DATA/atlas/world_shade/: shade.py's mosaics of the whole world (levels 2 to 6) and of every place Part 3's camera
# goes close to (levels 7 to 13; the boxes are found from the camera itself), read by relief.py. Run again after the camera changes: what is there already is not fetched again.
import sys, os, math, subprocess, numpy as np, concurrent.futures as cf; A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
D = os.environ.get('ATLAS_DATA', '/tmp/claude-0/s/744041121381/scratchpad') + '/atlas'; OUT = D + '/world_shade'; DEM = D + '/dem'
def part2():
    """the end of Part 2, which is on this map already (film.py POLITICAL)"""
    import film, world; o = []
    for c, (a, _) in film.POLITICAL.items():
        F = film.Film(c)
        for f in range(a, len(F.sc), 4): lo, la = film.pc.tr(F.area)[1].transform(F.ck[f][0] * 1000, -F.ck[f][1] * 1000); o.append((*world.xy(lo, la), F.sc[f]))
    return o
def boxes():
    import part3; from prep_world import LON0, R; from scipy.ndimage import label
    P = part3.Part3(); C = [tuple(P.cam[f]) for f in range(0, P.n, 4)] + [(*part3.xy(*ll), sc * 2) for _, ll, sc, _ in P.MINI.values()] + part2(); C = np.array(C, float); want = np.log2(2 * math.pi * R * C[:, 2] / 256) + .15; o = [('w', z, -179.999, -84., 179.999, 84.) for z in range(2, 7)]
    Y = lambda a, k: (1 - math.log(math.tan(math.radians(a)) + 1 / math.cos(math.radians(a))) / math.pi) / 2 * k; la_ = lambda y, k: math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / k))))
    for z in range(7, 14):
        k = 2 ** z; G = np.zeros((k, k), bool)
        for x, y, sc in C[want > z - 1]:
            lo = [(x + d * 990 / sc) / R * 180 / math.pi + LON0 for d in (-1, 1)]; la = [math.degrees(2 * math.atan(math.exp(-(y + d * 570 / sc) / R)) - math.pi / 2) for d in (1, -1)]
            G[int(Y(min(84, la[1]), k)):int(Y(max(-84, la[0]), k)) + 1, int((max(lo[0], -179.99) + 180) / 360 * k):int((min(lo[1], 179.99) + 180) / 360 * k) + 1] = 1
        L, n = label(G)
        for i in range(1, n + 1): y, x = np.nonzero(L == i); o.append((f'r{i}', z, (x.min() + .01) / k * 360 - 180, la_(y.max() + .99, k), (x.max() + .99) / k * 360 - 180, la_(y.min() + .01, k)))
    return o
if __name__ == '__main__':
    B = boxes(); os.makedirs(OUT, exist_ok=True); print(len(B), 'boxes', flush=True)
    def one(b):
        n, z, *q = b; q = [str(round(v, 6)) for v in q]
        for c in ([f'{A}/dem_get.py', DEM, *q, str(z)], [f'{A}/shade.py', DEM, OUT, n, *q, str(z)]):
            r = subprocess.run([sys.executable, '-I', *c], capture_output=True, text=True); print(n, z, (r.stdout + r.stderr[-300:]).strip().split('\n')[-1], flush=True)
    with cf.ThreadPoolExecutor(2) as ex: list(ex.map(one, B))
    r = subprocess.run([sys.executable, f'{A}/scratches.py', OUT], capture_output=True, text=True); print(r.stdout[-300:], r.stderr[-300:], flush=True)      # (the places where the elevation is at fault)
    print('RELIEFDONE', flush=True)
