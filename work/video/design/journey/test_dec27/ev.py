import sys, os, json, numpy as np; sys.path.insert(0, os.getcwd()); import film, landways
film.at.Atlas = lambda a: None; film.FRONTS = {}; film.co.PUSH = []
c, part, A, B = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); F = film.Film(c); J = json.load(open(f'names_plan/part{part}.json')); o = J['clips'][c]['from']; T = {t[0]: np.array(t[1:3], float) for t in F.T}; mv = landways.moving(F)
def px(p, f): t = F.cam[f, 3]; d = (np.asarray(p) - F.ck[f]) * F.sc[f]; return np.round([960 + np.cos(t) * d[0] - np.sin(t) * d[1], 540 + np.sin(t) * d[0] + np.cos(t) * d[1]]).astype(int).tolist()
v = np.hypot(*np.diff(F.ck, axis=0).T) * F.sc[:-1] * 60; z = np.diff(np.log(F.sc)) * 6000
print(c, A, B, 'pan max %.0f' % v[A:B].max(), 'zoom max %.0f' % np.abs(z[A:B]).max(), 'change a frame: pan %.1f zoom %.2f' % (np.abs(np.diff(v[A:B])).max(), np.abs(np.diff(z[A:B])).max()), 'zoom turns', int((np.diff(np.sign(np.where(np.abs(z[A:B]) < .3, 0, z[A:B]))) != 0).sum()))
for w in ('towns', 'lands'):
    for n, q in J[w].items():
        for s in q['on']:
            for f, k in ((s[0] - o, 'comes'), (s[1] - o, 'goes')):
                if A <= f < B:
                    p = px(q.get('at') or T[n], f) if w == 'towns' else px(mv[int(n)][f], f) if int(n) in mv else None
                    if p and -80 < p[0] < 2000 and -40 < p[1] < 1120: print('   ', k, q.get('name', n).replace('\n', ' '), f, p, 'zoom %.0f pan %.0f' % (z[f], v[f]))
# a country's name that jumps to another place while it is in the picture
for i, W in mv.items():
    n = J['lands'].get(str(i)); 
    if not n: continue
    d = np.nonzero(np.hypot(*np.diff(W[A:B], axis=0).T) * F.sc[A:B - 1] > .3)[0] + A
    for f in d:
        if any(s[0] - o <= f < s[1] - o for s in n['on']):
            a, b = px(W[f], f), px(W[f + 1], f + 1)
            if any(-60 < p[0] < 1980 and -20 < p[1] < 1100 for p in (a, b)): print('    moves', n['name'].replace('\n', ' '), f, a, b)
