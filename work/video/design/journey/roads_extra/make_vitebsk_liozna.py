"""Writes vitebsk_liozna.geojson: the stand-in Vitebsk-Liozna road (the 1820s atlas has none between them).

Not a traced road. It runs through real villages between the towns (positions from GeoNames, CC BY 4.0), with small
bends between them (a fixed random seed, so it comes out the same every time), then is rounded twice (Chaikin).
Run: python3 -I make_vitebsk_liozna.py
"""
import json, math, os
import numpy as np

VILLAGES = [  # Vitebsk, Zhukova, Shapury, Skinderovka, Zazybenki, Boyary, Vydemki, Reuty, Al'khovik, Liozna
    (30.205, 55.19), (30.23333, 55.15), (30.27896, 55.11476), (30.35, 55.1), (30.44417, 55.11056),
    (30.5583, 55.1335), (30.63333, 55.13333), (30.7187, 55.0952), (30.76601, 55.06291), (30.797, 55.024)]
SEED, BEND_KM, STEP_KM, ROUNDS = 3, 0.7, 1.7, 2

LAT0 = 55.1; KX = 111.32*math.cos(math.radians(LAT0)); KY = 110.57
P = np.array([[(x-30.5)*KX, (y-LAT0)*KY] for x, y in VILLAGES])

def chaikin(p, n):
    for _ in range(n):
        q = [p[0]]
        for a, b in zip(p[:-1], p[1:]):
            q += [0.75*a+0.25*b, 0.25*a+0.75*b]
        q.append(p[-1]); p = np.array(q)
    return p

rng = np.random.default_rng(SEED); out = [P[0]]
for a, b in zip(P[:-1], P[1:]):            # each stretch between two villages: small sideways bends, none at the villages
    L = np.hypot(*(b-a)); n = max(2, round(L/STEP_KM))
    s = np.linspace(0, 1, n+1)[1:]
    t = (b-a)/L; nrm = np.array([-t[1], t[0]])
    off = np.convolve(rng.normal(0, BEND_KM, n), [0.3, 0.4, 0.3], 'same')*np.sin(np.pi*s)
    out += [a + (b-a)*si + nrm*oi for si, oi in zip(s, off)]
R = chaikin(np.array(out), ROUNDS)
ln = lambda p: np.hypot(*np.diff(p, axis=0).T).sum()
ratio = ln(R)/ln(P[[0, -1]])
coords = [[round(x/KX+30.5, 5), round(y/KY+LAT0, 5)] for x, y in R]
about = ("Vitebsk-Liozna: the 1820s atlas (GARE) has no road between them. Not a traced road: a winding way through real "
         "villages between the two towns (Zhukova, Shapury, Skinderovka, Zazybenki, Boyary, Vydemki, Reuty, Al'khovik; "
         "positions from GeoNames, CC BY 4.0), with small bends between them, about %d%% longer than the straight line, "
         "as the atlas roads of the region wind: the owner, Dec 15, asked for it to look like a road of the time. "
         "Made by make_vitebsk_liozna.py." % round((ratio-1)*100))
fc = {"type": "FeatureCollection", "features": [{"type": "Feature",
      "properties": {"Road_type": "stand-in", "about": about},
      "geometry": {"type": "LineString", "coordinates": coords}}]}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vitebsk_liozna.geojson'), 'w') as f:
    json.dump(fc, f)
print("%d points, x%.3f the straight line" % (len(coords), ratio))
