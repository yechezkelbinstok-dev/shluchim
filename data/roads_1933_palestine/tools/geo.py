# pixel on the 1933 motor map scan -> Palestine Grid km -> lon/lat (WGS84), from the tracked grid lines
import json, numpy as np
from pyproj import Transformer
TR = Transformer.from_crs(28191, 4326, always_xy=True)
class Geo:
    def __init__(self, path):
        L = json.load(open(path))
        self.V = sorted((180 + 20 * int(k), np.array(a), np.array(c)) for k, (a, c) in L['V'].items() if len(a) >= 6)
        H = {240 - 20 * int(k): (np.array(a), np.array(c)) for k, (a, c) in L['H'].items()}
        dense = {n: v for n, v in H.items() if len(v[0]) >= 12}
        self.H = []
        for n, (a, c) in sorted(H.items(), reverse=True):
            if n not in dense:      # a line lost in a fold: neighbours' shape, shifted onto the bits found
                up, dn = dense.get(n + 20), dense.get(n - 20)
                if up is None or dn is None: continue
                mid = lambda x: (np.interp(x, *up) + np.interp(x, *dn)) / 2
                off = float(np.median(c - mid(a))) if len(a) else 0.0
                xs = np.linspace(0, 9000, 61); self.H.append((n, xs, mid(xs) + off))
            else: self.H.append((n, a, c))
    def grid(self, x, y):
        xs = np.array([np.interp(y, a, c) for _, a, c in self.V]); E = np.array([e for e, _, _ in self.V], float)
        ys = np.array([np.interp(x, a, c) for _, a, c in self.H]); N = np.array([n for n, _, _ in self.H], float)
        def lin(v, ps, ks):
            o = np.argsort(ps); ps, ks = ps[o], ks[o]
            i = int(np.clip(np.searchsorted(ps, v) - 1, 0, len(ps) - 2))
            return ks[i] + (ks[i + 1] - ks[i]) * (v - ps[i]) / (ps[i + 1] - ps[i])
        return lin(x, xs, E), lin(y, ys, N)
    def lonlat(self, x, y):
        e, n = self.grid(x, y); return TR.transform(e * 1000, n * 1000)
if __name__ == '__main__':
    import sys
    G = Geo(sys.argv[1])
    print('Tabor grid 187/232 ->', TR.transform(187000, 232000))
    for name, x, y, ll in [('Tabor summit', 5787, 4073, (35.3903, 32.6869)), ('Kafr Kanna', 5544, 3754, None), ('Saffuriya', 5280, 3727, None)]:
        print(name, [round(v, 2) for v in G.grid(x, y)], [round(v, 4) for v in G.lonlat(x, y)], ll)
