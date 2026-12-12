# A journey as a clip, worked out frame by frame for journey.html: the route along rails, roads or shipping lanes,
# when he is where (from the dated legs), one smooth clock (monotone cubic through dated keyframes), the camera, the captions.
# python3 -I journey.py us1930      (reads journeys/us1930.py's JOURNEY, writes out/<name>_clip.json)
import json, sys, os, math, datetime, importlib.util, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyproj import Transformer
from shapely.geometry import LineString
from roads import Net, hav, HUBS
FPS, SW, SH = 60, 1920, 1080
D = lambda s: datetime.datetime.fromisoformat(s)

def load(name):
    spec = importlib.util.spec_from_file_location(name, f'journeys/{name}.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.JOURNEY

def build(J):
    S = {s['name']: s for s in json.load(open('frames.json'))}[J['canvas']]; W, H = S['W'], S['H']
    T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
    I = Transformer.from_crs(S['proj'], 'EPSG:4326', always_xy=True)
    def lonlat(x, y): return I.transform((x - W / 2) / k + xc, yc - (y - H / 2) / k)
    def px(lon, lat): x, y = T.transform(lon, lat); return [W / 2 + (x - xc) * k, H / 2 - (y - yc) * k]
    P = J['places']; HUBS[:] = [tuple(v) for v in P.values()]
    nets = {m: Net(files, box=J['box']) for m, files in J['networks'].items()}
    # ---- the route
    path, legs, LXY = [], [], []
    def chaikin(xy, n):
        for _ in range(n):
            a = np.array(xy); q = [a[0]]
            for u, v in zip(a[:-1], a[1:]): q += [0.75 * u + 0.25 * v, 0.25 * u + 0.75 * v]
            q.append(a[-1]); xy = [list(c) for c in q]
        return xy
    for L in J['legs']:
        seq = [L['a'], *L.get('via', []), L['b']]
        pts = []
        if L['mode'] in nets and not L.get('lane'):
            for a, b in zip(seq, seq[1:]):
                A, B = (P[a] if isinstance(a, str) else a), (P[b] if isinstance(b, str) else b)
                r, da, db = nets[L['mode']].route(tuple(A), tuple(B))
                if r is None: raise SystemExit(f'no {L["mode"]} between {a} and {b}')
                pts += r if not pts else r[1:]
        else:                                           # a lane drawn through given points (sea, or a road the data lacks)
            pts = [list(P[q]) if isinstance(q, str) else list(q) for q in seq]
        xy = [px(*p) for p in pts]
        if L.get('bow') and len(xy) == 2:                # a short hop by car: a gentle curve, not a jagged road line
            (ax, ay), (bx, by_) = xy; mx, my = (ax + bx) / 2, (ay + by_) / 2; dx, dy = bx - ax, by_ - ay
            cx_, cy_ = mx - dy * L['bow'], my + dx * L['bow']
            xy = [[(1 - u) ** 2 * ax + 2 * (1 - u) * u * cx_ + u * u * bx, (1 - u) ** 2 * ay + 2 * (1 - u) * u * cy_ + u * u * by_] for u in np.linspace(0, 1, 40)]
        if L.get('back_of'):                             # home the way he came: the same road, not a second line beside it
            xy = [list(q) for i in reversed(L['back_of']) for q in reversed(LXY[i])]
        ls = LineString(xy).simplify(J.get('simplify', 0.6)); xy = [list(c) for c in ls.coords]
        if L['mode'] != 'sea' and not L.get('bow') and not L.get('back_of'): xy = chaikin(xy, J.get('smooth', 0))
        LXY.append([list(q) for q in xy])
        if L['mode'] == 'sea' and len(xy) > 2:            # ships turn in curves
            for _ in range(3):
                a = np.array(xy); q = [a[0]]
                for u, v in zip(a[:-1], a[1:]): q += [0.75 * u + 0.25 * v, 0.25 * u + 0.75 * v]
                q.append(a[-1]); xy = [list(c) for c in q]
        d0 = 0.0 if not path else path[-1][2]
        if path and math.hypot(xy[0][0] - path[-1][0], xy[0][1] - path[-1][1]) < 1e-6: xy = xy[1:]
        for x, y in xy:
            d = (path[-1][2] + math.hypot(x - path[-1][0], y - path[-1][1])) if path else 0.0
            path.append([x, y, d])
        legs.append({'d0': d0, 'd1': path[-1][2], 'mode': L['mode'], 'dep': L['dep'], 'arr': L['arr'], 'a': L['a'], 'b': L['b'],
                     'box': [min(p[0] for p in xy), min(p[1] for p in xy), max(p[0] for p in xy), max(p[1] for p in xy)],
                     'km': sum(hav(p, q) for p, q in zip(pts, pts[1:]))})
    # ---- the clock: animation seconds for each leg and each stay, holds at the moments the captions tell
    kf = [(0.0, D(J['start']))]; t = 0.0
    holds = {D(h[0]): h[1] for h in J.get('holds', [])}
    def add(dt, date): nonlocal t; t += dt; kf.append((t, date))
    done = set()
    def hold_at(date):
        for hd, s in holds.items():
            if abs((hd - date).total_seconds()) < 1 and hd not in done: done.add(hd); add(s, date + datetime.timedelta(minutes=60))
    hold_at(D(J['start']))
    prev_arr = D(J['start'])
    for i, L in enumerate(legs):
        dep, arr = D(L['dep']), D(L['arr'])
        if dep > prev_arr:
            days = (dep - prev_arr).total_seconds() / 86400
            tot = J.get('stay', (0.3, 0.38))[0] + J.get('stay', (0.3, 0.38))[1] * math.log1p(days)
            # a pause for a moment in the middle of a stay (Tisha B'Av on Har HaZeisim): the stay's time split around it
            mids = sorted(hd for hd in holds if prev_arr < hd < dep and hd not in done)
            last = prev_arr
            for hd in mids:
                add(tot * (hd - last).total_seconds() / (dep - prev_arr).total_seconds(), hd); hold_at(hd); last = hd + datetime.timedelta(minutes=60)
            add(tot * max(0.0, (dep - last).total_seconds()) / (dep - prev_arr).total_seconds() if mids else tot, dep)
        hold_at(dep)
        if J.get('legdur'):                                 # time in proportion to the real length, never less than a floor
            c_, fl_, cap_ = J['legdur']; add(min(cap_, max(fl_, c_ * max(L['km'], 1) ** 0.3)), arr)
        else: add(J.get('leg', (0.75, 1.5))[0] + J.get('leg', (0.75, 1.5))[1] * (L['km'] / 1500) ** 0.6, arr)
        prev_arr = arr; hold_at(arr)
    add(J.get('tail', 2.5), prev_arr + datetime.timedelta(minutes=30))
    KT = np.array([a for a, b in kf]); KD = np.array([(b - D(J['start'])).total_seconds() for a, b in kf])
    # monotone cubic (Fritsch-Carlson), as in the 1812 clip
    n = len(KT); dl = np.diff(KD) / np.maximum(np.diff(KT), 1e-9)
    m = np.r_[dl[0], [0 if dl[i - 1] * dl[i] <= 0 else (dl[i - 1] + dl[i]) / 2 for i in range(1, n - 1)], dl[-1]]
    for i in range(n - 1):
        if dl[i] == 0: m[i] = m[i + 1] = 0; continue
        a_, b_ = m[i] / dl[i], m[i + 1] / dl[i]; h_ = a_ * a_ + b_ * b_
        if h_ > 9: tt = 3 / math.sqrt(h_); m[i], m[i + 1] = tt * a_ * dl[i], tt * b_ * dl[i]
    NF = int(math.ceil(KT[-1] * FPS)) + 1; ts = np.arange(NF) / FPS
    sec = np.empty(NF)
    for f, tq in enumerate(ts):
        i = min(max(int(np.searchsorted(KT, tq, side='right')) - 1, 0), n - 2); h_ = KT[i + 1] - KT[i]; u = (tq - KT[i]) / h_
        sec[f] = (2 * u**3 - 3 * u**2 + 1) * KD[i] + (u**3 - 2 * u**2 + u) * h_ * m[i] + (-2 * u**3 + 3 * u**2) * KD[i + 1] + (u**3 - u**2) * h_ * m[i + 1]
    dates = [D(J['start']) + datetime.timedelta(seconds=float(s)) for s in sec]
    # where he is: along each leg in proportion to its time
    def dist_at(dt):
        dd = 0.0
        for L in legs:
            dep, arr = D(L['dep']), D(L['arr'])
            if dt < dep: return dd
            if dt <= arr: u = (dt - dep).total_seconds() / max(1, (arr - dep).total_seconds()); u = u * u * (3 - 2 * u); return L['d0'] + (L['d1'] - L['d0']) * u
            dd = L['d1']
        return dd
    dist = [dist_at(x) for x in dates]
    # ---- camera: the leg under way fills the screen; during a stay it moves on to frame the next leg
    def box_cam(b):
        bw, bh = max(b[2] - b[0], 1), max(b[3] - b[1], 1); fw, fh = J.get('fit', (0.72, 0.62)); z = min(SW * fw / bw, SH * fh / bh)
        z = min(max(z, max(SW / W, SH / H)), J.get('zmax', 1.5)); return np.array([(b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + J.get('ydrop', 40) / z, math.log(z)])
    LB = [box_cam(J.get('box_override', {}).get(i, L['box'])) for i, L in enumerate(legs)]
    tgt = np.zeros((NF, 3))
    for f, dt in enumerate(dates):
        i = next((j for j, L in enumerate(legs) if dt <= D(L['arr'])), len(legs) - 1)
        L = legs[i]
        if dt >= D(L['dep']): tgt[f] = LB[i]
        else:
            pa = D(legs[i - 1]['arr']) if i else D(J['start']); dep = D(L['dep'])
            # progress through the stay by animation time, so the camera glides over the stay's own seconds
            f0 = int(np.searchsorted(sec, (pa - D(J['start'])).total_seconds())); f1 = int(np.searchsorted(sec, (dep - D(J['start'])).total_seconds()))
            u = (f - f0) / max(1, f1 - f0); u = u * u * (3 - 2 * u)
            tgt[f] = LB[i - 1] * (1 - u) + LB[i] * u if i else LB[0]
    # or: a few set views (boxes in lon/lat), each from a date on; the camera glides between them (calmer than leg by leg)
    if J.get('camera'):
        def view(b):
            xs, ys = zip(*[px(lo, la) for lo in (b[0], b[2]) for la in (b[1], b[3])] + [px((b[0] + b[2]) / 2, b[3])])
            return box_cam([min(xs), min(ys), max(xs), max(ys)])
        VS = [(D(d), view(J['views'][v])) for d, v in J['camera']]
        for f, dt in enumerate(dates):
            tgt[f] = next((c for d, c in reversed(VS) if dt >= d), VS[0][1])
    sig = J.get('cam_sigma', 0.7) * FPS; kk = np.arange(-int(3 * sig), int(3 * sig) + 1); w = np.exp(-kk**2 / (2 * sig * sig)); w /= w.sum()
    cam = np.stack([np.convolve(np.pad(tgt[:, c], (len(kk) // 2, len(kk) // 2), mode='edge'), w, mode='valid') for c in range(3)], 1)
    out_cam = []
    for cx, cy, lz in cam:
        r = 0.0
        if J.get('north_up'):                            # turn the map so north is up where the camera looks
            lo_, la_ = lonlat(cx, cy); a_ = px(lo_, la_); b_ = px(lo_, la_ + 0.05); r = -math.atan2(b_[0] - a_[0], -(b_[1] - a_[1]))
        cr, sr = abs(math.cos(r)), abs(math.sin(r))
        z = max(math.exp(lz), (SW * cr + SH * sr) / W, (SW * sr + SH * cr) / H); hx, hy = (SW / 2 * cr + SH / 2 * sr) / z, (SW / 2 * sr + SH / 2 * cr) / z
        out_cam.append([round(min(max(cx, hx), W - hx), 2), round(min(max(cy, hy), H - hy), 2), round(z, 5), round(r, 5)])
    # ---- captions: each from its date to the next one's (or its own end), faded over half a second
    caps = []
    for c in J['captions']:
        a = int(np.searchsorted(sec, (D(c['from']) - D(J['start'])).total_seconds())); b = int(np.searchsorted(sec, (D(c['to']) - D(J['start'])).total_seconds()))
        caps.append({'text': c['text'], 'f0': a, 'f1': b})
    # ---- places: every arrival and departure is a visit
    visits = []
    for L in legs:
        visits += [(L['a'], L['d0']), (L['b'], L['d1'])]
    places = {}
    for nm, d in visits:
        if nm not in P or nm in J.get('unlabelled', []) or nm in J.get('passed', []): continue
        q = places.setdefault(nm, {'name': J.get('labels', {}).get(nm, nm), 'xy': px(*P[nm]), 'visits': [], 'key': nm in J.get('key', P.keys()), 'major': nm in J.get('major', P.keys())})
        q['visits'].append(round(d, 1))
    # the dot sits on the route: the nearest route point to the place
    pa_ = np.array([[p[0], p[1]] for p in path])
    for q in places.values():
        j = int(np.argmin(((pa_ - q['xy']) ** 2).sum(1))); q['x'], q['y'] = [round(v, 1) for v in path[j][:2]]
        q['visits'] = sorted(set(q['visits']))
    # places he only passed through (a station on the way): a small mark when the line reaches it
    marks = []
    pa2 = np.array([[p[0], p[1]] for p in path]); pd2 = np.array([p[2] for p in path])
    for nm in J.get('passed', []) + J.get('passed_first', []):
        # the first leg that goes through it (a station passed on the way; for passed_first, before it is a stop of its own)
        q = px(*P[nm]); dd = ((pa2 - q) ** 2).sum(1)
        L0 = next((L_ for L_, Lj in zip(legs, J['legs']) if nm in Lj.get('via', []) or nm in (Lj['a'], Lj['b'])), None)
        if L0 is not None: dd = np.where((pd2 >= L0['d0'] - 1e-6) & (pd2 <= L0['d1'] + 1e-6), dd, np.inf)
        j = int(np.argmin(dd))
        if dd[j] ** 0.5 > 6: continue
        marks.append({'name': J.get('labels', {}).get(nm, nm), 'x': round(path[j][0], 2), 'y': round(path[j][1], 2), 'd': round(float(pd2[j]), 2)})
    detail = None
    if J.get('detail'):                                  # a sharper map of one region, same projection: main px = x0 + s * detail px
        Sd = {s_['name']: s_ for s_ in json.load(open('frames.json'))}[J['detail']]; xcd, ycd = T.transform(*Sd['center']); kd = Sd['k'] / 1000; sc = k / kd
        detail = {'canvas': J['detail'], 's': sc, 'x0': W / 2 + (xcd - xc) * k - Sd['W'] / 2 * sc, 'y0': H / 2 - (ycd - yc) * k - Sd['H'] / 2 * sc, 'z0': J.get('detail_zoom', (1.6, 3.2))}
    return {'canvas': J['canvas'], 'marks': marks, 'detail': detail, 'minor_zoom': J.get('minor_zoom', 0), 'title': J.get('title', ''), 'tint': J.get('tint', {}), 'stop_date': J.get('stop_date'),
            'path': [[round(p[0], 1), round(p[1], 1)] for p in path], 'pathd': [round(p[2], 1) for p in path],
            'legs': [{'d0': round(L['d0'], 1), 'd1': round(L['d1'], 1), 'mode': L['mode']} for L in legs],
            'places': list(places.values()), 'captions': caps,
            'frames': {'date': [int((x - datetime.datetime(1970, 1, 1)).total_seconds() * 1000) for x in dates], 'dist': [round(v, 2) for v in dist], 'cam': out_cam},
            'T': round(NF / FPS, 3), 'kf': [[round(a, 2), b.isoformat()] for a, b in kf]}

if __name__ == '__main__':
    J = load(sys.argv[1]); C = build(J)
    json.dump(C, open(f'out/{sys.argv[1]}_clip.json', 'w'), separators=(',', ':'), ensure_ascii=False)
    print(sys.argv[1], 'length', C['T'], 's', len(C['path']), 'route points', len(C['legs']), 'legs')
    for L, M in zip(J['legs'], C['legs']): print(f"  {L['a']} -> {L['b']} {L['mode']} {L['dep']} -> {L['arr']}  {round(M['d1'] - M['d0'])} px")
