# back.py PART FROM.npz "NAME|YEAR@clip:A-clip:B" ...: a name's way between two frames as it was in an earlier file
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, landways as lw
p = sys.argv[1]; f = lw.FILE(p); Z = dict(np.load(f)); O = np.load(sys.argv[2]); fr = Z['fr']; n0 = Z['n0']; cl = [str(c) for c in Z['clips']]; at = lambda t: int(np.searchsorted(fr, n0[cl.index(t.split(':')[0])] + int(t.split(':')[1])))
for t in sys.argv[3:]:
    n, r = t.split('@'); a, b = map(at, r.split('-'))
    for k in [z for z in O if z[0] in 'wuc' and z[1:].startswith(n)]: Z[k] = Z[k].copy(); Z[k][a:b + 1] = O[k][a:b + 1]; print('ok', k, a, b)
np.savez_compressed(f, **Z)
