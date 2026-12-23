# Elevation tiles (open terrain tiles, terrarium) for a box and zoom levels, 8 at a time:  python3 -I dem_get.py OUT W S E N Z [Z ...]
import sys, os, math, urllib.request, concurrent.futures as cf
OUT = sys.argv[1]; w, s, e, n = map(float, sys.argv[2:6]); T = []
def xy(lo, la, z): k = 2 ** z; return (lo + 180) / 360 * k, (1 - math.log(math.tan(math.radians(la)) + 1 / math.cos(math.radians(la))) / math.pi) / 2 * k
for z in map(int, sys.argv[6:]):
    os.makedirs(f'{OUT}/{z}', exist_ok=True); x0, y0 = xy(w, n, z); x1, y1 = xy(e, s, z)
    T += [(z, x, y) for x in range(int(x0), int(x1) + 1) for y in range(int(y0), int(y1) + 1) if not os.path.exists(f'{OUT}/{z}/{x}_{y}.png')]
print('to fetch', len(T), flush=True)
def get(t):
    z, x, y = t; p = f'{OUT}/{z}/{x}_{y}.png'
    for i in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png', headers={'User-Agent': 'shetachim-map-build/1.0'}), timeout=30).read()
            open(p + '.t', 'wb').write(b); os.replace(p + '.t', p); return 1
        except Exception: pass
    return 0
with cf.ThreadPoolExecutor(8) as ex:
    ok = 0
    for i, r in enumerate(ex.map(get, T), 1):
        ok += r
        if i % 500 == 0: print(i, ok, flush=True)
print('DONE', ok, 'of', len(T), flush=True)
