# whoseland.py PART: for every country's name, look by look, on whose land the finished map really has it (the states' own names as the map draws them, not my groups): middle, left and right end
import sys, os, collections; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.environ['NOWAYS'] = '1'
import numpy as np, cv2, names_plan as NP, landways as lw, countries as co
p = int(sys.argv[1]); S = NP.Part(p); L = lw.Land(S); z = np.load(lw.FILE(p)); T = collections.defaultdict(collections.Counter); ex = {}; mem = {}
def at(day, x, y):
    key = next((q for a, b, q in L.J if a <= day < b), None); k = (key, round(x / 4), round(y / 4))
    if k not in mem:
        mem[k] = 'sea / none'
        for n, g in L.states(day, L.ks[0]) or []:
            if any(cv2.pointPolygonTest(np.asarray(q[0], np.float32).reshape(-1, 1, 2), (float(x), float(y)), False) >= 0 for q in g): mem[k] = n; break
    return mem[k]
for i, q in enumerate(co.NAMES):
    w = f'{q[2]}|{q[0]}'.replace('\n', '~')
    if 'w' + w not in z.files: continue
    for m in range(0, len(S.fr), 9):
        if not z['u' + w][m]: continue
        n = at(S.day[m], *z['w' + w][m]); c = int(S.ci[m]); T[w][n] += 1; ex.setdefault((w, n), f'{S.F[c].clip}:{int(S.fr[m]) - int(S.n0[c])}')
for w, c in T.items(): print(w.replace('~', ' '), '|', ', '.join(f'{n} {round(v * .9)}s ({ex[w, n]})' for n, v in c.most_common()))
