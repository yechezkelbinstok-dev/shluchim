# How much of a river or a border runs through a town's name on each of its eight sides, measured on the drawn map itself (the map without names, layers.py): names_plan.py then puts names where none does.
#   names_lines.py CODEDIR MAPDIR PART      CODEDIR: the code the map was drawn with; writes names_plan/lines.json here
import sys, os, json; C, MAP, PART = sys.argv[1], sys.argv[2], int(sys.argv[3]); sys.path.insert(0, C); os.environ['NUMBA_CACHE_DIR'] = '/tmp/nb_lines'
import names_plan as NP, numpy as np, cv2; from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); EVERY = 10; S = NP.Part(PART); T = [q for q in S.items if not q['land']]
def piece(a):
    ci, f0 = a; n0 = int(S.n0[ci]); p = f'{MAP}/{S.clips[ci]}.{f0:05d}.mp4'; v = cv2.VideoCapture(p); L = [m for m in range(0, S.M, EVERY) if S.ci[m] == ci and f0 <= S.fr[m] - n0 < f0 + 500]; o = {}; k = 0
    for m in L:
        while k < S.fr[m] - n0 - f0: v.grab(); k += 1
        ok, g = v.read(); k += 1
        if not ok: break
        d = np.abs(g.astype(np.int16) - cv2.medianBlur(g, 25)).max(2) > 26
        for q in T:
            if not (q['on'][m] and q['ok'][m]) or q['near'] > S.sc[S.fr[m]] * 1.2: continue
            b = q['B'][q['bi'][m]] + np.array([q['X'][m], q['Y'][m]] * 2); w = o.setdefault(q['name'], np.zeros((8, 2)))
            for e in range(len(b)):
                x0, y0, x1, y1 = [int(round(z)) for z in b[e]]
                if x0 < 0 or y0 < 0 or x1 > 1920 or y1 > 1080: continue
                c = d[y0:y1, x0:x1]; i0, j0 = int(q['X'][m]) - x0, int(q['Y'][m]) - y0; w[e] += min(1., c.sum() / 3. / max(1, y1 - y0)), 1
    return o
if __name__ == '__main__':
    J = [(ci, f) for ci in range(len(S.clips)) for f in range(0, int(S.n0[ci + 1] - S.n0[ci]), 500)]; W = {}
    with ProcessPoolExecutor(4) as ex:
        for o in ex.map(piece, J):
            for n, w in o.items(): W[n] = W.get(n, 0) + w
    f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'names_plan/lines.json'); R = json.load(open(f)) if os.path.exists(f) else {}
    R[str(PART)] = {n: [round(float(a / max(b, 1)), 2) for a, b in w] for n, w in sorted(W.items())}; json.dump(R, open(f, 'w'), ensure_ascii=False, indent=0); print(PART, len(W), {k: R[str(PART)].get(k) for k in ('Kiev', 'Grodno', 'Peterburg', 'Paris', 'Vilna')})
