# The captions' words and moments, and the trips left out, over the old clip data (the owner's notes of Dec 23: work/video/design/journey/REVIEW_DEC23.md, FILM_CORRECTIONS.md).
# (clip, how the old text begins) -> what is done to it:
#   then   one caption more after it, from a day on
#   text   the new words            out   no caption, and the seconds its time shrinks to
#   at     when it comes: (town, which visit) = as he gets there; ('by', lon, lat) = as he passes there
#   split  a second caption: (the words, at)
#   shift  so many seconds later (or earlier)
#   hold   stays up as long as it did (the histalkus captions do by themselves)
EDIT = {
 ('tzemach_tzedek', 'For the three months of the asifa'): dict(text='For the three months of the asifa he refuses to sign. He is put under house arrest 22 times, each time for a few days'),      # 209
 ('mitteler_rebbe', 'An informer from Vitebsk sends'): dict(text='An informer from Vitebsk falsely accuses the Mitteler Rebbe of keeping tzedakah money for himself, and of assisting the Ottoman Empire, Russia’s enemy, with the money he sends to Eretz Yisroel'),      # 205, approved Dec 25 (“fine for now”)
 ('frierdiker_rebbe', 'The Rebbe marries'): dict(then=('The Rebbe and Rebbetzin return to Riga, and live there for two months', '1928-11-28T02:00')),      # 226, approved Dec 25
 ('poland', 'The Nazis invade'): dict(text='The Nazis invade Poland, and the war begins. Days later the Frierdiker Rebbe moves from Otvotsk to Warsaw'),      # 243
 ('mitteler_rebbe', 'The Mitteler Rebbe establishes a Chabad community in Chevron'): dict(out=1.2),                                     # 81: nothing of it is seen
 ('tzemach_tzedek', 'Yidden across Russia fast and daven'): dict(text='Yidden across Russia fast and daven for him, and in the end the government gives in and drops both gezeiros'),   # 18
 ('frierdiker_rebbe', 'For years the Frierdiker Rebbe has been sending'): dict(text='The Frierdiker Rebbe is arrested in Leningrad for spreading Yiddishkeit in Russia'),   # 24
 ('frierdiker_rebbe', 'Gimmel Tammuz: the sentence'): dict(text='The sentence is changed again, and he leaves Spalerka for three years of exile in Kostroma'),   # 26, 123
 ('rr1930', 'The Frierdiker Rebbe sets out from Riga'): dict(text='The Frierdiker Rebbe sets out from Riga for Eretz Yisroel', split=('In Berlin the Rebbe joins him, and travels with him as far as Italy', ('by', 13.38, 52.52))),
 ('rr1930', 'In Tel Aviv and the moshavos'): dict(at=('Tel Aviv', 0)),                                                                  # 121
 ('rr1930', 'The Frierdiker Rebbe arrives in New York'): dict(text='The Frierdiker Rebbe arrives in New York'),                          # 147
 ('chicago', 'In Chicago he meets with the rabbonim'): dict(text='In Chicago he meets with the rabbonim about the state of Yiddishkeit'),      # 153
 ('poland', 'He settles in Warsaw'): dict(text='He settles in Warsaw, and his family joins him from Riga', at=('Warsaw', 0)),
 ('poland', 'After years of requests'): dict(shift=-1.2),
 ('france', 'The Frierdiker Rebbe moves into 770'): dict(out=.4),                                                                       # 81
 ('france', 'They cross Spain to Lisbon'): dict(at=('by', 3.16, 42.43)),                                                                # 126
 ('france', 'They sail from Lisbon on the Serpa Pinto'): dict(at=('Lisbon', 0)),
 ('paris', 'After Shavuos the chassidim make'): dict(text='After Shavuos there is a farewell farbrengen that goes on until morning, and that day he and his mother set out for New York'),
 ('chicago', 'The Frierdiker Rebbe founds Merkos'): dict(text='The Frierdiker Rebbe founds Merkos L’Inyonei Chinuch and Machne Yisroel, and puts the Rebbe at their head'),   # 86
}
# trips left out: (clip, first leg, last leg, seconds the time between them takes): from one stay to the next in the same town (64: Marienbad, summer 1933)
CUT = {'poland': (1, 2, 5.0)}
import numpy as np
def wedding(C):
    """the wedding, November 1928: the Rebbe came back from Berlin to Riga (he is registered there 10 to 24 November), and on the 25th the Frierdiker Rebbe, his family and the chosson went to Warsaw together;
    there on Monday the 26th at seven in the morning, home again on the 29th (Reshimas HaYoman p. 442; Shanim Rishonos pp. 445, 592). The old data left him in Riga, and had the Rebbe come from Berlin alone"""
    ms = lambda t: int(np.datetime64(t, 'ms').astype(np.int64)); o = C['others'][1]; G = o['segs']; F = C['frames']; W = np.array(G[2]['pts'], float); B = np.array(G[0]['pts'], float); D = float(C['pathd'][-1]); L = float(np.hypot(*np.diff(W, axis=0).T).sum()); r = np.r_[0, np.cumsum(np.hypot(*np.diff(W, axis=0).T))]
    out, on, back, home = 6150, 6215, 6598, 6670; n = len(F['dist']); f = np.arange(n); e = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
    C['path'] = [*C['path'], *W[::-1].tolist(), *W.tolist()]; C['pathd'] = [*C['pathd'], *(D + L - r[::-1]).tolist(), *(D + L + r).tolist()]; F['dist'] = (np.array(F['dist'], float) + L * e((f - out) / (on - out)) + L * e((f - back) / (home - back))).tolist()
    k = len(C['legs']); C['legs'] += [dict(d0=D, d1=D + L, mode='rail', trip=k), dict(d0=D + L, d1=D + 2 * L, mode='rail', trip=k + 1)]; next(p for p in C['places'] if p['name'] == 'Riga')['visits'].append(D + 2 * L)
    C['places'].append(dict(name='Warsaw', xy=W[0].tolist(), visits=[D + L], key=True, small=False, imp=len(C['places']), x=W[0][0], y=W[0][1]))
    to = [dict(G[0]), dict(fa=6066, fb=6126, pts=B[::-1].tolist())]; cp = lambda: [dict(g, pts=list(g['pts'])) for g in to]
    v = C['others'][0]; v['segs'] = v['segs'][1:]; v['f0'] = v['segs'][0]['fa'] - 70; v['at'] = v['segs'][0]['pts'][0]      # (his ride up from Yekaterinoslav in October 1927 is not in the film: a dot moving without a word was not understood; he is first seen in Leningrad, as the caption comes that he follows to Riga; notes 27, 221)
    C['others'] = [C['others'][0], dict(o, segs=cp(), f1=6140), dict(o, segs=cp(), f0=6140, f1=6780, nodot=True), dict(o, segs=[dict(G[3])], f0=6780, at=G[3]['pts'][0])]
    d = np.array(F['date'], float); K = [(6018, d[6018]), (6066, ms('1928-11-08')), (6126, ms('1928-11-10')), (out, ms('1928-11-25T13:00')), (on, ms('1928-11-26T09:00')), (6232, ms('1928-11-27T01:00')), (6560, ms('1928-11-27T20:00')), (back, ms('1928-11-28T10:00')), (home, ms('1928-11-29T14:00')), (6712, ms('1928-12-20')), (6814, d[6814])]
    m = (f > 6018) & (f < 6814); d[m] = np.interp(f[m], *zip(*K)); F['date'] = d.astype(np.int64).tolist(); F['heve'] = [h for h in F.get('heve') or [] if h[1] <= 6018 or h[0] >= 6814]
def splice(C, a, b, cam, date, dist=None):
    """the clip's frames a to b (raw) give way to new ones; everything after moves along"""
    F = C['frames']; m = len(date); n = len(F['date']); up = m - (b - a); c = [(list(x) + [0])[:4] for x in F['cam']]; d = list(F['dist'])
    F['cam'] = c[:a] + np.asarray(cam, float).tolist() + c[b:]; F['date'] = list(F['date'])[:a] + np.asarray(date).astype(np.int64).tolist() + list(F['date'])[b:]; F['dist'] = d[:a] + ([d[a]] * m if dist is None else [float(v) for v in dist]) + d[b:]
    to = lambda f: f if f <= a else f + up if f >= b else a
    for q in C['captions']: q['f0'], q['f1'] = (q['f0'] + up, q['f1'] + up) if q['f0'] > a else (q['f0'], to(q['f1']))      # (one that begins inside the cut comes after it)
    for o in C.get('others') or []:
        for q in [o, *o['segs']]:
            for k in ('f0', 'f1', 'fa', 'fb', 'l1'):
                if k in q and q[k] < 1e8: q[k] = to(q[k])
    if F.get('heve'): F['heve'] = [[to(x), to(y)] for x, y in F['heve'] if to(y) > to(x)]
def seen_from(C, lo, la, scale):
    """the clip's own camera for a place and a scale (px a km), north up"""
    import json, math, atlas as at; from pyproj import Transformer; F = {q['name']: q for q in json.load(open(at.D + '/../jw/design/frames.json'))}[C['canvas']]; T = Transformer.from_crs('EPSG:4326', F['proj'], always_xy=True); x0, y0 = T.transform(*F['center']); x, y = T.transform(lo, la); x1, y1 = T.transform(lo, la + .1)
    return [(x - x0) / 1000 * F['k'] + F.get('W', 1920) / 2, F.get('H', 1080) / 2 - (y - y0) / 1000 * F['k'], scale / F['k'], -math.atan2(x1 - x, y1 - y)]
def move(A, B, n):
    """from one camera to another in n frames, gently at both ends, the place under the zoom's still point"""
    t = np.linspace(0, 1, n + 2)[1:-1]; t = t ** 3 * (t * (6 * t - 15) + 10); A, B = np.array(A, float), np.array(B, float); z = np.exp(np.log(A[2]) + np.log(B[2] / A[2]) * t); u = t if abs(np.log(B[2] / A[2])) < .05 else (1 / z - 1 / A[2]) / (1 / B[2] - 1 / A[2])
    return np.stack([A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, z, A[3] + (B[3] - A[3]) * u], 1)
def clock(K, n):
    """a date for each of n frames through [(frame, day), ...], its pace changing softly"""
    from scipy.ndimage import gaussian_filter1d as g; x = np.interp(np.arange(-90, n + 90), [k for k, _ in K], [np.datetime64(d, 'ms').astype(np.int64) for _, d in K]); return g(x, 22)[90:-90]
import os as _os, json; PACE = json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'civil_pace.json')))
def war(C, clip):
    """the Civil War from afar (the owner, note 22): the camera pulls back from Rostov, the fronts pass over it (civil.py), and it comes back for the histalkus; and the end of the war at the start of the Frierdiker Rebbe's years"""
    cam = lambda f: (list(C['frames']['cam'][f]) + [0])[:4]; out, back = 200, 200; W = seen_from(C, 33.6, 51.0, .80)
    if clip == 'rashab':
        a, b = 5136, 5300; n = PACE['rashab'][-1][0] + 41; K = [(0, '1916-08-01'), (out - 20, '1917-11-05'), (out + 60, '1918-01-20'), (out + 100, '1918-02-17'), (out + 330, '1918-05-10'), (out + 600, '1918-11-08'), (out + 850, '1919-02-12'), (out + 990, '1919-05-18'), (out + 1290, '1919-10-14'), (out + 1540, '1920-01-10'), (out + n, '1920-02-25'), (out + n + back - 40, '1920-03-19'), (out + n + back, '1920-03-20T12:00')]
        K = K[:2] + [(out + 10 + k, d) for k, d in PACE['rashab']] + K[-3:]      # (more time where more land changes hands: warflow.py pace)
        T = [('1917-10-12', 'Civil war breaks out in Russia between the communists, known as the Red Army, and their opponents, known as the White Army', 7.3), ('1918-05-06', 'The German army briefly occupies Rostov'), ('1918-11-26', 'The Germans leave Rostov, and the White Army takes over'), ('1920-01-08', 'The Red Army takes Rostov')]; Z = move(W, cam(b), back)
    else:
        a, b = 800, 1080; n = PACE['frierdiker_rebbe'][-1][0] + 91; back = 170; K = [(0, '1920-03-27'), (out, '1920-04-20'), (out + 90, '1920-05-10'), (out + 330, '1920-08-14'), (out + 800, '1920-10-20'), (out + 890, '1920-11-16'), (out + n, '1921-03-24'), (out + n + back, C['frames']['date'][b])]
        K = K[:1] + [(out + k, d) for k, d in PACE['frierdiker_rebbe']] + K[-2:]
        K = [(k, d if isinstance(d, str) else str(np.datetime64(int(d), 'ms'))) for k, d in K]; T = [(out + 825, 'The Red Army wins, and Russia is now under communist rule')]; Z = move(W, cam(b), back)
    m = out + n + back; date = clock(K, m); date = np.maximum.accumulate(np.clip(date, C['frames']['date'][a], C['frames']['date'][b])); splice(C, a, b, np.vstack([move(cam(a), W, out), np.repeat([W], n, 0), Z]), date)
    for t, x, *z in T: f = a + (t if isinstance(t, int) else int(np.searchsorted(date, np.datetime64(t, 'ms').astype(np.int64)))); C['captions'].append(dict(text=x, f0=f, f1=f + 60 * (z[0] if z else len(x.split()) / 2.6 + 1.8)))
    C['captions'].sort(key=lambda q: q['f0'])
WPS, REST = 2.6, 1.8                                                     # a caption is up no longer than its words at an easy reading pace and a moment more; and no less than at a brisk one (LEAST)
LEAST = lambda t: 60 * max(2.6, len(t.split()) / 3.1 + 1)
def find(clip, t): return next((v for (c, b), v in EDIT.items() if c == clip and t.startswith(b)), {})
def sinai(C):
    """Alexandria to Yerushalayim and back in one view, with nothing of the Sinai close up: the camera comes near only as he gets to Yerushalayim, and draws back as he leaves (note 233)"""
    F = C['frames']; L = C['legs']; W = seen_from(C, 32.35, 31.35, 2.1); cam = lambda f: (list(F['cam'][f]) + [0])[:4]; ms = lambda f: float(F['date'][f])
    def ride(n, d0, d1): u = np.linspace(0, 1, n); e = 34 / n; v = np.minimum(1, np.minimum(u, 1 - u) / e); v = np.cumsum(v * v * (3 - 2 * v)); return d0 + (d1 - d0) * v / v[-1]
    # (the way back first: what comes before it does not move)
    a, b, z = 4548, 5161, 5560; n = 500; F['cam'][b:z] = move(W, cam(z), z - b).tolist(); i = next(q for q in C['captions'] if q['text'].startswith('He leaves Eretz Yisroel')); f0, f1 = i['f0'], i['f1']
    splice(C, a, b, np.vstack([move(cam(a), W, 200), np.repeat([W], n - 200, 0)]), np.linspace(ms(a), ms(b), n), ride(n, L[25]['d0'], L[27]['d1'])); i['f0'], i['f1'] = f0 + 40, f1 + 40
    a, b, z = 1221, 2080, 1000; n = 440; m = 170; F['cam'][z:a] = move(cam(z), W, a - z).tolist(); q = next(q for q in C['captions'] if q['text'].startswith('He arrives in Eretz Yisroel')); L_ = q['f1'] - q['f0']; end = L[7]['d1']; arr = 1933
    splice(C, a, b, np.vstack([np.repeat([W], n - 60, 0), move(W, cam(b), m + 60)]), np.r_[np.linspace(ms(a), ms(arr), n), np.linspace(ms(arr), ms(b), m)], np.r_[ride(n, L[5]['d0'], end), [end] * m]); q['f0'] = a + n + 6; q['f1'] = q['f0'] + L_
ONE_VIEW = {'frierdiker_rebbe': [(6590, 6925, 7030)]}      # (raw frames where the camera went near and out again for nothing: after the Frierdiker Rebbe's ride to Riga, October 1927, Leningrad and Riga are both in view already, and the Rebbe's ride five days later is seen in the same view; the nearing took eight names out and brought them back)
def one_view(C, a, b, c):
    """the camera stands from a to b, and takes up what is different in its next move, by c"""
    F = C['frames']; q = np.array([(list(x) + [0])[:4] for x in F['cam'][a:c]], float); u = np.linspace(0, 1, c - b); u = 1 - u * u * (3 - 2 * u); d = q[0] - q[b - a]; q[b - a:] += u[:, None] * d; q[:b - a] = q[0]; F['cam'][a:c] = q.tolist()
def first(C, clip, fps=60):
    """before anything else: a trip out of the data (its legs, its stretch of the path, its time)"""
    if clip == 'frierdiker_rebbe': wedding(C)
    if clip in ('rashab', 'frierdiker_rebbe'): war(C, clip)
    if clip == 'rr1930': sinai(C)
    for q in ONE_VIEW.get(clip, ()): one_view(C, *q)
    if clip not in CUT: return
    i, j, sec = CUT[clip]; L = C['legs']; d0, d1 = L[i]['d0'], L[j]['d1']; w = d1 - d0; F = C['frames']; dist = np.array(F['dist'], float); a, b = int(np.searchsorted(dist, d0 - .05)), int(np.searchsorted(dist, d1 + .05, 'right')); n = max(2, int(sec * fps))
    b = max(b, a + 1); cam = np.array([(list(c) + [0])[:4] for c in F['cam']], float); a = max(a, 1); e = min(b + 40, len(dist) - 1); s = max(0, a - 40)       # (the camera from where it was a little before to where it is a little after, in one move)
    m = n + (a - s) + (e - b); t = np.linspace(0, 1, m + 2)[1:-1]; t = t ** 3 * (t * (6 * t - 15) + 10); mid = cam[s] + (cam[e] - cam[s]) * t[:, None]; mid[:, 2] = np.exp(np.log(cam[s, 2]) + np.log(cam[e, 2] / cam[s, 2]) * t)
    P, pd = np.array(C['path'], float), np.array(C['pathd'], float); k = (pd <= d0 + 1e-6) | (pd >= d1 - 1e-6); C['path'] = P[k].tolist(); C['pathd'] = np.where(pd[k] >= d1 - 1e-6, pd[k] - w, pd[k]).tolist()
    date = np.array(F['date'], float); F['cam'] = np.vstack([cam[:s], mid, cam[e:]]).tolist(); da = date[s]; db = date[e]; F['date'] = np.r_[date[:s], np.linspace(da, db, m + 2)[1:-1], date[e:]].astype(np.int64).tolist()
    dd = np.interp(np.arange(m), [0, max(1, a - s), m - (e - b) - 1, m - 1], [dist[s], d0, d0, dist[e] - w]); F['dist'] = np.r_[dist[:s], np.minimum.accumulate(dd[::-1])[::-1], dist[e:] - w].tolist(); cut = (e - s) - m
    to = lambda f: f if f <= s else f - cut if f >= e else s + (f - s) * m / (e - s)
    for q in C['captions']: q['f0'], q['f1'] = to(q['f0']), to(q['f1'])
    for o in C.get('others') or []:
        for q in [o, *o['segs']]:
            for k_ in ('f0', 'f1', 'fa', 'fb', 'l1'):
                if k_ in q and q[k_] < 1e8: q[k_] = int(round(to(q[k_])))
    if F.get('heve'): F['heve'] = [[int(to(x)), int(to(y))] for x, y in F['heve'] if to(y) > to(x)]
    C['legs'] = L[:i] + [{**g, 'd0': g['d0'] - w, 'd1': g['d1'] - w} for g in L[j + 1:]]; C['leg_was'] = list(range(i)) + list(range(j + 1, len(L)))
    for p in C.get('places') or []: p['visits'] = [v if v <= d0 + .01 else v - w for v in p['visits'] if v <= d0 + .01 or v >= d1 - .01]
    C['places'] = [p for p in C.get('places') or [] if p['visits']]
def before(s, n):
    """the words, and how much of each old frame's time stays (1 = all)"""
    w = np.ones(n); K = []; cut = []
    for q in s.C['captions']:
        e = find(s.clip, q['text'])
        if 'out' in e: a, b = int(q['f0']), int(min(q['f1'], n)); w[a:b] = min(1, e['out'] * 60 / max(1, b - a)); continue
        q['ed'] = e
        if 'text' in e: q['text'] = e['text']
        K.append(q)
    s.C['captions'] = K; return w
def after(s):
    """when each comes and goes, on the film's own time"""
    n = len(s.date); at_ = None
    def when(at, f0):
        if at[0] == 'by':
            import prep_common as pc; t = np.array(pc.ll2(at[1], at[2], s.area), float).ravel(); f = np.arange(int(max(0, f0 - 300)), int(min(n, f0 + 1800))); r = np.array([np.hypot(*(s.at_d(d)[0] - t)) for d in s.dist[f]]); return int(f[np.nonzero(r < r.min() + 4)[0][0]])
        p = next(p for p in s.C['places'] if p['name'] == at[0]); v = [int(np.searchsorted(s.dist, d - .5)) for d in p['visits']]; v = sorted(x for x in v if x > f0 - 600); return v[at[1]] + (at[2] if len(at) > 2 else 0)
    K = []
    for q in s.C['captions']:
        e = q.pop('ed', {})
        if 'split' in e: K.append(dict(text=e['split'][0], f0=when(e['split'][1], q['f0']) + 6, f1=q['f1'], _s=1)); q['f1'] = min(q['f1'], K[-1]['f0'])
        if 'then' in e: a = int(np.searchsorted(s.date, np.datetime64(e['then'][1], 'ms').astype(np.int64))); K.append(dict(text=e['then'][0], f0=a, f1=a + 60 * (len(e['then'][0].split()) / WPS + REST), _s=1)); q['f1'] = min(q['f1'], a)      # (a caption more, from a day on)
        if 'shift' in e: q['f0'] += 60 * e['shift']; q['f1'] += 60 * e['shift']
        if 'at' in e: L = q['f1'] - q['f0']; q['f0'] = when(e['at'], q['f0']) + 6; q['f1'] = q['f0'] + max(L, 60 * (len(q['text'].split()) / WPS + REST))
        q['_h'] = e.get('hold') or 'histalkus' in q['text'] or 'nistalek' in q['text']; K.append(q)
    K.sort(key=lambda q: q['f0'])
    for i, q in enumerate(K):
        need = 60 * max(2.6, len(q['text'].split()) / WPS + REST); nx = K[i + 1]['f0'] if i + 1 < len(K) else n + 200
        if not q.pop('_h', 0) and q['f1'] - q['f0'] > need + 40: q['f1'] = q['f0'] + need                                                # (no longer than it takes to read)
        if q['f1'] - q['f0'] < LEAST(q['text']): q['f1'] = min(q['f0'] + LEAST(q['text']), nx)
        q['f1'] = min(q['f1'], nx); q.pop('_s', 0)
    s.C['captions'] = K
