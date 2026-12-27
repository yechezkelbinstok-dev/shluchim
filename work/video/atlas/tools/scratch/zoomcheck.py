# zoomcheck.py FILE.npz KEY ...: every move of the camera: does it zoom one way only, without a stall and without a tiny zoom (note 293)
import sys, numpy as np
def moves(sc, ck):
    """the stretches in which the camera moves, and what is wrong with the zoom in each"""
    l = np.log(sc); w = np.ones(13) / 13; v = np.r_[0, np.diff(l)] * 6000; v = np.convolve(np.pad(v, 6, 'edge'), w, 'valid'); p = np.r_[0, np.hypot(*np.diff(ck, axis=0).T) * sc[1:] * 60]; m = (np.abs(v) > .15) | (p > 2); d = np.diff(np.r_[0, m.astype(int), 0]); o = []
    for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
        if b - a < 20: continue
        z = v[a:b]; s = np.sign(np.where(np.abs(z) > .5, z, 0)); k = s[s != 0]; turn = int((np.diff(k) != 0).sum()); g = l[a:b]; back = 0.
        if turn:      # (how far it goes the other way: the smaller of the two legs round each turn)
            e = [0] + [i for i in range(1, len(g) - 1) if (g[i] - g[i - 1]) * (g[i + 1] - g[i]) < 0] + [len(g) - 1]; back = min(abs(np.diff(g[e]))[abs(np.diff(g[e])) > .004], default=0.)
        dip = 0.; q = np.abs(z); pk = [i for i in range(1, len(q) - 1) if q[i] >= q[i - 1] and q[i] > q[i + 1] and q[i] > 2]
        for i, j in zip(pk[:-1], pk[1:]): dip = max(dip, 1 - q[i:j + 1].min() / min(q[i], q[j]))
        o.append((a, b, float(np.exp(g[-1] - g[0])), turn, back * 100, dip, float(np.exp(np.ptp(g)) - 1) * 100))
    return o
if __name__ == '__main__':
    Z = np.load(sys.argv[1])
    for key in sys.argv[2:]:
        C = Z[key]; M = moves(C[:, 2], C[:, :2]); small = [q for q in M if q[3] and 0 < q[4] < 12]; dips = [q for q in M if q[5] > .4]; tiny = [q for q in M if 1 < q[6] < 8]
        print(f"{sys.argv[1].split('zoom_')[-1][:-4]:17s} {key:7s} moves {len(M):3d} | goes a little back {len(small):2d} | stalls midway {len(dips):2d} | tiny zoom {len(tiny):2d}", [(q[0] // 60, q[1] // 60) for q in small][:9] if key == 'new' else '')
