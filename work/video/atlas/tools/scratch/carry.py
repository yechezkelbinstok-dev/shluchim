# carry.py OLD_DIR NEW_DIR [say]: when the clips' timing changes (a ride became longer or shorter), everything kept by frame number goes along: room.json, film.py's HOLD / STRAIGHT / THRU / SKIP / LEAST, names_plan/partN.json, waysN.npz. OLD_DIR, NEW_DIR: CLIP.npy = film.Film(CLIP).f_old before and after
import sys, os, re, json, numpy as np
A, B = sys.argv[1:3]; P = [['alter_rebbe', 'mitteler_rebbe', 'tzemach_tzedek', 'maharash', 'rashab', 'frierdiker_rebbe'], ['rr1930', 'poland', 'france', 'chicago', 'paris']]; G = {}
def up(v):                                                                # (a pause: the clip's own frame stands still; there the frames are matched by how far on in the pause they are)
    v = np.maximum.accumulate(np.asarray(v, float)); o = v.copy(); e = np.r_[0, np.nonzero(np.diff(v) > 1e-9)[0] + 1, len(v)]
    for a, b in zip(e[:-1], e[1:]): o[a:b] += .4 * np.arange(b - a) / max(1, b - a) * (min(1, (v[b] - v[a]) if b < len(v) else 1))
    return o
LEN = {c: v['n'] for p in (1, 2) for c, v in json.load(open(f'names_plan/part{p}.json'))['clips'].items()}      # (a clip without files: its timing is the same)
for c in sum(P, []): a, b = (np.load(f'{D}/{c}.npy') if os.path.exists(f'{B}/{c}.npy') else np.arange(LEN[c], dtype=float) for D in (A, B)); G[c] = up(a), up(b), len(a), len(b)
def to(c, f): a, b, n, m = G[c]; f = np.asarray(f, float); o = np.where(f <= 0, f, np.where(f >= n - 1, f - n + m, np.interp(np.interp(f, np.arange(n), a), b, np.arange(m)))); return o
I = lambda c, f: int(round(float(to(c, f))))
R = json.load(open('room.json')); json.dump({c: [[I(c, r[0]), I(c, r[1]), *r[2:]] for r in v] if c in G else v for c, v in R.items()}, open('room.json', 'w'))
t = open('film.py').read()
for n, g in (('HOLD', lambda c, q: tuple(I(c, v) for v in q)), ('STRAIGHT', I), ('SKIP', I), ('THRU', lambda c, q: (I(c, q[0]), q[1])), ('LEAST', lambda c, q: (I(c, q[0]), q[1], I(c, q[2]), I(c, q[3]))), ('REST', I), ('TRIP', lambda c, q: (I(c, q[0]), I(c, q[1]), I(c, q[2]), *q[3:])), ('INTO', lambda c, q: (I(c, q[0]), I(c, q[1])))):
    if not re.search(rf'(?m)^{n} = ', t): continue
    m = re.search(rf'(?m)^{n} = (\{{.*?\}})(?=\s*(#|$))', t); d = eval(m.group(1)); t = t[:m.start(1)] + repr({c: [g(c, q) for q in v] for c, v in d.items()}) + t[m.end(1):]
open('film.py', 'w').write(t)
for p, C in ((1, P[0]), (2, P[1])):
    a = np.r_[0, np.cumsum([G[c][2] for c in C])]; b = np.r_[0, np.cumsum([G[c][3] for c in C])]
    def F(f):
        if f < 0: return f
        if f >= a[-1]: return f - int(a[-1]) + int(b[-1])
        i = int(np.searchsorted(a, f, 'right')) - 1; return int(b[i]) + I(C[i], f - a[i])
    J = json.load(open(f'names_plan/part{p}.json')); J['clips'] = {c: {'from': int(b[i]), 'n': int(G[c][3])} for i, c in enumerate(C)}
    for v in J['towns'].values(): v['size'] = [[F(q[0]), *q[1:]] for q in v['size']]
    for w in ('towns', 'lands'):
        for v in J[w].values(): v['on'] = [[F(q[0]), F(q[1]), *q[2:]] for q in v['on']]
    json.dump(J, open(f'names_plan/part{p}.json', 'w'))
    z = np.load(f'names_plan/ways{p}.npz'); o = {k: z[k] for k in z.files}; fr = o['fr']; N = int(b[-1]); st = int(fr[1] - fr[0]); nf = np.r_[np.arange(0, N - 1, st), N - 1]; q = np.array([F(int(f)) for f in fr], float); q += np.arange(len(q)) * 1e-6; k = np.clip(np.searchsorted(q, nf + .01, 'right') - 1, 0, len(fr) - 1)
    for w in o:
        if w not in ('clips', 'n0', 'fr') and len(o[w]) == len(fr): o[w] = o[w][k]
    o['fr'] = nf.astype(fr.dtype); o['n0'] = b.astype(o['n0'].dtype); np.savez_compressed(f'names_plan/ways{p}.npz', **o)
print({c: (G[c][2], G[c][3]) for c in G})
