"""Writes the stand-in roads, one geojson each, where the 1820s atlas (GARE) has no road between two towns.

Not traced roads. Each runs through real villages between the towns (positions from GeoNames, CC BY 4.0), with small
bends between them (a fixed random seed, so it comes out the same every time), then is rounded twice (Chaikin).
  vitebsk_liozna.geojson     Vitebsk-Liozna (the owner, Dec 15: make it look like a road of the time)
  lubavitch_liozna.geojson   Lubavitch-Liozna (the way from Lubavitch to Vitebsk, the Mitteler Rebbe's arrest in 1825)
Run: python3 -I make_standin_roads.py
(make_vitebsk_liozna.py until Dec 15; vitebsk_liozna.geojson comes out as it did then)
"""
import json, math, os
import numpy as np

BEND_KM, STEP_KM, ROUNDS = 0.7, 1.7, 2
ROADS = {
    'vitebsk_liozna': dict(seed=3, x0=30.5, lat0=55.1, label='Vitebsk-Liozna', villages=[
        ('Vitebsk', 30.205, 55.19), ('Zhukova', 30.23333, 55.15), ('Shapury', 30.27896, 55.11476), ('Skinderovka', 30.35, 55.1),
        ('Zazybenki', 30.44417, 55.11056), ('Boyary', 30.5583, 55.1335), ('Vydemki', 30.63333, 55.13333), ('Reuty', 30.7187, 55.0952),
        ("Al'khovik", 30.76601, 55.06291), ('Liozna', 30.797, 55.024)],
        why='the owner, Dec 15, asked for it to look like a road of the time'),
    # (Lubavitch is some 3 km inside today's Russia: the villages on that side from GeoNames' Russia file, the rest from Belarus's)
    'lubavitch_liozna': dict(seed=8, x0=30.88, lat0=54.93, label='Lubavitch-Liozna', villages=[
        ('Lubavitch', 30.956, 54.833), ('Chushai', 30.93449, 54.8679), ('Tur', 30.90903, 54.8946), ("Mogil'no", 30.89379, 54.92957),
        ('Zui', 30.8448, 54.9521), ('Pushki', 30.8199, 54.9818), ('Liozna', 30.797, 55.024)],
        why='the way from Lubavitch to Vitebsk, as the Vitebsk-Liozna one (the owner, Dec 15: roads that look like the roads of the time)'),
}

def chaikin(p, n):
    for _ in range(n):
        q = [p[0]]
        for a, b in zip(p[:-1], p[1:]):
            q += [0.75*a+0.25*b, 0.25*a+0.75*b]
        q.append(p[-1]); p = np.array(q)
    return p

for name, r in ROADS.items():
    KX = 111.32*math.cos(math.radians(r['lat0'])); KY = 110.57
    P = np.array([[(x-r['x0'])*KX, (y-r['lat0'])*KY] for _, x, y in r['villages']])
    rng = np.random.default_rng(r['seed']); out = [P[0]]
    for a, b in zip(P[:-1], P[1:]):            # each stretch between two villages: small sideways bends, none at the villages
        L = np.hypot(*(b-a)); n = max(3, round(L/STEP_KM))
        s = np.linspace(0, 1, n+1)[1:]
        t = (b-a)/L; nrm = np.array([-t[1], t[0]])
        off = np.convolve(rng.normal(0, BEND_KM, n), [0.3, 0.4, 0.3], 'same')*np.sin(np.pi*s)
        out += [a + (b-a)*si + nrm*oi for si, oi in zip(s, off)]
    R = chaikin(np.array(out), ROUNDS)
    ln = lambda p: np.hypot(*np.diff(p, axis=0).T).sum()
    ratio = ln(R)/ln(P[[0, -1]])
    coords = [[round(x/KX+r['x0'], 5), round(y/KY+r['lat0'], 5)] for x, y in R]
    vil = [v[0] for v in r['villages'][1:-1]]
    about = ("%s: the 1820s atlas (GARE) has no road between them. Not a traced road: a winding way through real "
             "villages between the two towns (%s; positions from GeoNames, CC BY 4.0), with small bends between them, about %d%% "
             "longer than the straight line, as the atlas roads of the region wind: %s. Made by make_standin_roads.py."
             % (r['label'], ', '.join(vil), round((ratio-1)*100), r['why']))
    fc = {"type": "FeatureCollection", "features": [{"type": "Feature",
          "properties": {"Road_type": "stand-in", "about": about},
          "geometry": {"type": "LineString", "coordinates": coords}}]}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '.geojson'), 'w') as f:
        json.dump(fc, f)
    print("%s: %d points, x%.3f the straight line" % (name, len(coords), ratio))
