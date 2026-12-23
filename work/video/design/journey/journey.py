# A journey as a clip, worked out frame by frame for journey.html: the route along rails, roads or shipping lanes,
# when he is where (from the dated legs), one smooth clock (monotone cubic through dated keyframes), the camera, the captions.
# python3 -I journey.py us1930      (reads journeys/us1930.py's JOURNEY, writes out/<name>_clip.json)
import json, sys, os, re, math, datetime, importlib.util, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pyproj import Transformer
from shapely.geometry import LineString
from roads import Net, hav, HUBS
from jewish_names import jewish
FPS, SW, SH = 60, 1920, 1080
D = lambda s: datetime.datetime.fromisoformat(s)

# A town is named on a map only from the time it became a place worth naming, on every map of the film: a town that mattered
# only later is left off before then, and one that comes to matter during a clip comes in at that moment. (Cities, and towns
# that mattered long before the first clip, need no entry.)
# The towns that mattered to Lubavitch chassidim, named on the Russian Empire maps (w1745, w1813) from when they came to matter
# (the owner, Dec 20: "you probably never did properly ... which cities were important to chassidim which period. Like nevel,
# poltava. Do proper research"; the offshoot courts left out: "did they matter to Lubavitch even???"). Chabadpedia's pages for
# each town, Dec 20. Each: (lon, lat, from). Named at rank 2, from zoom 0.7 (a map town of rank 3 is only named from 1.2,
# which kept Nevel, Dubrovna and Disna, on these maps all along, off every wide view).
CHABAD_TOWNS = {
    'Shklov': (30.287, 54.213, '1772-01-01'),      # the Alter Rebbe, sent by the Maggid with Reb Mendel Horodoker, before its misnagdim
    'Polotzk': (28.78, 55.48, '1772-01-01'),       # its rabbonim Reb Yona and Reb Nosson Horowitz, chassidim of the Alter Rebbe
    'Dokshitz': (27.767, 54.892, '1772-01-01'),    # chassidim of the Alter Rebbe there (Reb Zelig of Dokshitz, in Beis Rebbi)
    'Yanovitch': (30.69, 55.28, '1772-01-01'),     # its rav, the Alter Rebbe's brother the Maharil; Reuven the sofer
    'Disna': (28.21, 55.57, '1777-07-13'),         # a centre the Alter Rebbe opened; two of its chassidim signed the Takanos of Liozna (1790)
    #   (from 1777: its part of the map is on alter_rebbe's picture from then on, so a later start would come in on it)
    'Bychov': (30.245, 53.521, '1792-01-01'),      # chassidim from the start; the Alter Rebbe's messenger in 5552
    'Nevel': (29.92, 56.02, '1777-07-22'),         # the Alter Rebbe's Shabbos by Nevel on the way to Peterburg (1798); Tomchei Tmimim to 1939
    #   (from 1777, not 1798: its part of the map is on alter_rebbe's picture from then on; the owner, Dec 20: "It can start from alter Rebbe")
    'Dubrovna': (30.685, 54.575, '1801-01-01'),    # a Chassidic centre by Liadi; a branch of the Tzemach Tzedek's yeshiva from 1844
    'Zhlobin': (30.024, 52.893, '1807-01-01'),     # the great wedding of 5567; Reb Moshe Axelrod its rav; a Tomchei Tmimim branch
    'Kremenchug': (33.42, 49.07, '1812-09-01'),    # where the Alter Rebbe meant to settle; the Mitteler Rebbe's months there
    'Shchedrin': (29.554, 52.889, '1839-01-01'),   # the Tzemach Tzedek's farming settlement (5599); a Tomchei Tmimim branch from 1909
    'Rudnia': (31.093, 54.947, '1843-08-22'),      # a branch of the Tzemach Tzedek's yeshiva, 5604-05 (from the end of 5603: off the picture then)
    'Klimovitch': (31.959, 53.608, '1843-08-23'),  # a Chassidic town before the Maharash, more chassidim in his days; ten of the first
    #   talmidim of Tomchei Tmimim (from 1843: off tzemach_tzedek's picture then, on it from then on)
    'Horodishtch': (26.011, 53.325, '1901-01-01'), # a Tomchei Tmimim branch from 5661
    'Rakshik': (25.595, 55.959, '1906-01-01'),     # Reb Shmuel Levitin its rav, 5666-75, and a Tomchei Tmimim branch
    'Malachovka': (38.025, 55.648, '1927-07-01'),  # where the Frierdiker Rebbe stayed after Kostroma, summer 5687
}
CHABAD_MAPS = ('w1745', 'w1813')

TOWN_FROM = {
    # (the Chassidic towns of CHABAD_TOWNS below, each from when it came to matter to Lubavitch; none goes again before 1941,
    #  after the last of these pieces, so none goes on the picture: the owner, Dec 20, "you might as well also have it till 41")
    **{n_: d_ for n_, (lo_, la_, d_) in CHABAD_TOWNS.items()},
    # founded 18 Feb 1929 by about forty young settlers of Bnei Binyamin (Wikipedia; Encyclopaedia Judaica): in the summer of
    # 1929 a new moshava, not yet a town; left off the maps of that year
    'Netanya': '1930-01-01',
    # the Rebbe's birthplace (11 Nissan 5662) and his family's town from 1909 (his father Rav there): rashab goes to each for
    # its caption (the owner, Dec 16); named from just after the Tomchei Tmimim captions, while the camera is still on
    # Lubavitch, far from both (so they never come in on the picture), and not at all on the maps of the pieces before
    'Nikolaev': '1897-09-15', 'Yekaterinoslav': '1897-09-15',
}

# Towns on the 1929-30 maps only because he passed them once (the owner, Dec 14: Le Havre "should not always be marked as an
# important city just because he sailed from there once"; "Brindisi has the same problem"; Baden-Baden, Marienbad and
# Bremerhaven were put on for the same reason): named only while near the picture around his time there, and not at all in
# a clip he does not come to them in. On the other maps (Le Havre among France's cities in 1940) they are ordinary towns
TOWN_VISIT = {'Le Havre', 'Brindisi', 'Baden-Baden', 'Marienbad', 'Bremerhaven'}
VISIT_MAPS = {'m1929', 'm1929eu', 'w1929eu'}

def with_names(J, name):
    """The country names nameplan.py planned for the piece (journeys/names/NAME.json: [name, lon, lat, from, moves, until, style]),
    in place of the piece's own entries for those names, and the map's own names for them left off. The owner, Dec 19: "You
    really need a name label systemic overhaul": every country on the picture named, in the middle of its part on the picture,
    inside it, clear of the other names, the route and the date and caption, handed from spot to spot only off the picture"""
    f = f'journeys/names/{name}.json'
    if not os.path.exists(f): return J
    P = json.load(open(f)); key = lambda t: t.replace('\n', ' ').replace('– ', '–').strip()
    names = {key(q[0]) for q in P} | {key(q) for q in [n for q in P for n in (q[7] if len(q) > 7 else [])]}
    # (the piece's own entry for a planned name goes whatever its line break and hyphens: frierdiker_rebbe's CZECHOSLOVAKIA
    # stood beside the plan's CZECHO-\nSLOVAKIA, the one name twice over Czechoslovakia at 87-91 s, Dec 23)
    loose = lambda t: re.sub(r'[\s\-–]', '', t); ln = {loose(n) for n in names}
    own = [q for q in J.get('labels_add', []) if loose(q[0]) in ln]
    J = dict(J); J['labels_add'] = [q for q in J.get('labels_add', []) if loose(q[0]) not in ln] + [tuple(q[:7]) for q in P]
    J['labels_hide'] = list(J.get('labels_hide', [])) + sorted(names | {q[0] for q in P} | {q[0] for q in own})
    return J

def load(name):
    spec = importlib.util.spec_from_file_location(name, f'journeys/{name}.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.JOURNEY

# A border set's countries, by their names there, as named on the map: the ones the maps' own names leave out (the owner,
# Dec 14: "places like Latvia and Germany which are clearly in frame yet with no country... I'm sure there's other ones too":
# Belgium, the Netherlands, Luxembourg, Switzerland, Denmark, Sweden had no name at all). A polity with no entry here (an
# empire's colonies, the tiny states) gets none
NICE = {
    'Albania': 'ALBANIA', 'Czechoslovakia': 'CZECHOSLOVAKIA', 'Denmark': 'DENMARK', 'Estado Novo': 'PORTUGAL', 'Estonia': 'ESTONIA',
    'French Third Republic': 'FRANCE', 'Irish Free State': 'IRELAND', 'Kingdom of Belgium': 'BELGIUM', 'Kingdom of Bulgaria': 'BULGARIA',
    'Kingdom of Egypt': 'EGYPT', 'Kingdom of Hejaz and Nejd': 'HEJAZ AND NEJD', 'Kingdom of Hungary': 'HUNGARY', 'Kingdom of Iceland': 'ICELAND',
    'Kingdom of Italy': 'ITALY', 'Kingdom of Norway': 'NORWAY', 'Kingdom of Romania': 'ROMANIA', 'Kingdom of Spain': 'SPAIN', 'Kingdom of Sweden': 'SWEDEN',
    'Kingdom of Yugoslavia': 'YUGOSLAVIA', 'Luxembourg': 'LUXEMBOURG', 'Mexico': 'MEXICO', 'Netherlands': 'NETHERLANDS', 'Republic of Austria': 'AUSTRIA',
    'Republic of Cuba': 'CUBA', 'Republic of Finland': 'FINLAND', 'Republic of Latvia': 'LATVIA', 'Republic of Lithuania': 'LITHUANIA',
    'Republic of Turkey': 'TURKEY', 'Second Hellenic Republic': 'GREECE', 'Second Polish Republic': 'POLAND', 'Swiss Confederation': 'SWITZERLAND',
    'Union of Soviet Socialist Republics': 'SOVIET UNION', 'United Kingdom': 'UNITED KINGDOM', 'United States of America': 'UNITED STATES',
    'Weimar Republic': 'GERMANY', 'Pahlavi Dynasty': 'PERSIA', 'Emirate of Kuwait': 'KUWAIT',
    # (1908)
    'Austria-Hungary': 'AUSTRIA-HUNGARY', 'German Empire': 'GERMAN EMPIRE', 'Russian Empire': 'RUSSIAN EMPIRE', 'Ottoman Empire': 'OTTOMAN EMPIRE',
    'Kingdom of Serbia': 'SERBIA', 'Principality of Montenegro': 'MONTENEGRO', 'Kingdom of Montenegro': 'MONTENEGRO', 'Kingdom of Greece': 'GREECE', 'Kingdom of Portugal': 'PORTUGAL',
    'Qajar Dynasty': 'PERSIA'}

def stop_boxes(places, J):
    """His stops whose name's side the clip fixes ('sides'), each as (x, y, box): the name's box on the picture about its dot, as
    journey.html draws it (600 34 px type, a 7 px dot, SIDE's offsets), for country_spots to keep clear of"""
    r, sz, out = 7, 34, []
    SIDE = [(r + 9, sz * 0.36, 'l'), (-r - 9, sz * 0.36, 'r'), (r + 5, -r - 5, 'l'), (-r - 5, -r - 5, 'r'), (r + 5, r + sz * 0.78, 'l'),
            (-r - 5, r + sz * 0.78, 'r'), (0, -r - 9, 'c'), (0, r + sz * 0.8 + 4, 'c')]
    for q in places.values():
        k = (J.get('sides') or {}).get(q['name'])
        if k is None: continue
        for k in ([k] if isinstance(k, int) else [s_ for _, s_ in k if s_ >= 0]):     # (a side for each time: every one of them)
            dx, dy, al = SIDE[k]; w = len(q['name']) * 17.5
            x0 = dx if al == 'l' else dx - w if al == 'r' else dx - w / 2
            out.append((q['x'], q['y'], x0, dy - 0.72 * sz, x0 + w, dy + 0.22 * sz))
    return out

def region_moves(J, q, cam, caps, path, dist, places, towns, labels):
    """A region named over a dated outline ('labels_style': {name: 'pale'}: the Tchum HaMoshav) in the middle of the part of it
    on the picture, as a country is (the owner, Dec 15: "why is the tchum thingy in the side rather than the middle of the
    tchum"). One spot on the map will not do for a region the camera is inside of, view after view (in the Liozna views its
    middle is the middle of the picture, and a spot that suits one view stood under the caption or cut off in the next), so the
    name goes along with the camera: at each of its stops (half a second or more under 1.3 px a frame, as journey.html counts a
    name standing) it is at the spot nearest the middle of the part on the picture, wholly on it and clear of the date, the
    caption, the route as drawn and every name there, and it glides there (GLIDE frames, journey.html) as the camera comes in.
    It stays where it is if that is clear there and not far from the middle; where too little of it is on the picture (a
    twentieth), it stays where it was if that is clear, else goes to any clear spot inside the part on the picture, else just off
    the picture. journey.html leaves such a name off for the whole of its time near the picture if, at any frame of it, it meets
    another name placed before it (his stops' and the dated names'), or stands cut off or under the date or caption for half a
    second: and this name is near the picture nearly all the clip. So every frame is run through those rules (its glides too),
    each glide tried at other times and to other spots till it passes. Returns (x, y, moves: [[frame, x, y], ...]) in main-map
    px, or None if it never finds a spot"""
    from shapely.geometry import Polygon, box as sbox
    from shapely.ops import polylabel, unary_union
    from shapely.affinity import affine_transform
    from shapely import contains_xy
    GL = 48
    vers = [(f_, [Polygon(r[0], r[1:]).buffer(0) for r in v['p']]) for f_, v in q['_vers']]
    VU = [(f_, unary_union(ps)) for f_, ps in vers]
    def inT(X, Y, F):
        """whether the name's middle is inside the region at each frame (in map px)"""
        out = np.ones(len(F), bool)
        for i, (fv, g) in enumerate(VU):
            fn = VU[i + 1][0] if i + 1 < len(VU) else 10 ** 9; m = (F >= fv) & (F < fn)
            if m.any(): out[m] = contains_xy(g, X[m], Y[m])
        return out
    C2 = np.array([[c[0], c[1], c[2], c[3] if len(c) > 3 else 0.0] for c in cam], float); NF = len(C2); f0 = max(int(q['f0']), 0)
    CO, SI = C2[:, 2] * np.cos(C2[:, 3]), C2[:, 2] * np.sin(C2[:, 3])
    OX, OY = SW / 2 - (CO * C2[:, 0] - SI * C2[:, 1]), SH / 2 - (SI * C2[:, 0] + CO * C2[:, 1])
    scr = lambda x, y, f: (CO[f] * x - SI[f] * y + OX[f], SI[f] * x + CO[f] * y + OY[f])
    def mapxy(sx, sy, f):
        cx, cy, z, r = C2[f]; dx, dy = sx - SW / 2, sy - SH / 2; c_, s_ = math.cos(r), math.sin(r)
        return cx + (c_ * dx + s_ * dy) / z, cy + (-s_ * dx + c_ * dy) / z
    # (the camera's motion at the picture's edge each frame: under 1.3 px, standing)
    mv = np.r_[0, np.hypot(np.diff(C2[:, 0]), np.diff(C2[:, 1])) * C2[1:, 2] + np.abs(np.diff(C2[:, 2])) / C2[1:, 2] * SW / 2 + np.abs(np.diff(C2[:, 3])) * SW / 2]
    st = mv < 1.3; d_ = np.diff(np.r_[0, st.astype(np.int8), 0])
    hs = [(max(int(a), f0), int(b)) for a, b in zip(np.where(d_ == 1)[0], np.where(d_ == -1)[0]) if b - max(a, f0) >= 30]
    if not hs or hs[0][0] > f0: hs.insert(0, (f0, min(f0 + 60, hs[0][0] if hs else NF)))
    hw, hh = (len(q['name']) * 19 + 24) / 2, 17
    # the caption's box at each frame (as country_spots: 42 px lines of at most 1560 px, centred at the bottom, from 30 frames
    # before it comes to 30 after it goes)
    CP = np.full((NF, 3), np.nan)
    for c in caps:
        n_ = max(1, math.ceil(len(c['text']) * 20.5 / 1560)); wm = min(1560, len(c['text']) * 20.5 / n_)
        CP[max(0, c['f0'] - 30):min(NF, c['f1'] + 30)] = [SW / 2 - wm / 2 - 40, SH - 64 - (n_ - 1) * 56 - 62, SW / 2 + wm / 2 + 40]
    RP = np.array([[p_[0], p_[1], p_[2]] for p_ in path], float).reshape(-1, 3)   # (none, nesius: no journey of his own)
    RD = np.concatenate([np.linspace(RP[i], RP[i + 1], max(2, int(np.hypot(*(RP[i + 1, :2] - RP[i, :2])) / 0.5) + 1))[:-1] for i in range(len(RP) - 1)] + [RP[-1:]]) if len(RP) > 1 else RP
    # (names, as half-widths about their point, wider than they are to be safe: his stops' (34 px type, either side of the dot)
    #  and the dated names', which journey.html places before this one (a stop's name may stand above or below its dot as well:
    #  SIDE, 41 px off it; Horodok's under its dot met the name, Dec 15); and a town's 25 px type, either side of its dot, and the
    #  map's country names, kept clear where it stops)
    first_ = [(pl['x'], pl['y'], len(pl['name']) * 18 + 18, 44) for pl in places] + [(x, y, len(t.split('\n')[0]) * 12.5 + 10, 17 if '\n' not in t else 34) for x, y, t, k in labels if k == 'add']
    OB1 = np.array(first_, float).reshape(-1, 4)
    OB = np.array([(x, y, len(t) * 13 + 14, 17) for x, y, t in towns] + first_
                  + [(x, y, len(t.split('\n')[0]) * (13 if k == 'region' else 12.5) + 10, 17 if '\n' not in t else 34) for x, y, t, k in labels if k != 'add'], float).reshape(-1, 4)
    def meets(sx, sy, f, O):
        ox, oy = scr(O[:, 0], O[:, 1], f); return ((np.abs(ox - sx) < hw + O[:, 2] + 6) & (np.abs(oy - sy) < hh + O[:, 3] + 6)).any()
    def state(x, y, f, strict):
        sx, sy = scr(x, y, f)
        if sx + hw < -2 or sx - hw > SW + 2 or sy + hh < -2 or sy - hh > SH + 2: return 'off'
        if strict == 'meet': return 'bad' if meets(sx, sy, f, OB1) else 'ok'
        if sx - hw < 8 or sx + hw > SW - 8 or sy - hh < 8 or sy + hh > SH - 8: return 'bad'
        if sx - hw < 640 and sy - hh < 200: return 'bad'
        if not np.isnan(CP[f, 0]) and sx + hw > CP[f, 0] and sx - hw < CP[f, 2] and sy + hh > CP[f, 1]: return 'bad'
        if meets(sx, sy, f, OB if strict else OB1): return 'bad'
        if strict:
            dk = float(dist[min(f, NF - 1)]) if dist is not None else 1e18; rs = RD[RD[:, 2] <= dk]; rx, ry = scr(rs[:, 0], rs[:, 1], f)
            if ((np.abs(rx - sx) < hw + 6) & (np.abs(ry - sy) < hh + 6)).any(): return 'bad'
        return 'ok'
    def vis_parts(f):
        ps = next((ps for fv, ps in reversed(vers) if fv <= f), [])
        M = [CO[f], -SI[f], SI[f], CO[f], OX[f], OY[f]]; vs = [affine_transform(P0, M).intersection(sbox(0, 0, SW, SH)) for P0 in ps]
        return sorted([g for v in vs if not v.is_empty for g in getattr(v, 'geoms', [v]) if g.geom_type == 'Polygon'], key=lambda g: -g.area)
    def spots(fs, fm, big, o, rmax, n=6, fa=()):
        out = []
        for rad in range(0, rmax, 12):
            m = max(1, int(2 * math.pi * rad / 12))
            for k_ in range(m):
                t_ = 2 * math.pi * k_ / m; sx, sy = o[0] + rad * math.cos(t_), o[1] + rad * 0.6 * math.sin(t_)
                if any(math.hypot(sx - u[1][0], sy - u[1][1]) < 60 for u in out): continue
                bx = sbox(sx - hw, sy - hh, sx + hw, sy + hh)
                if big.intersection(bx).area < 0.9 * bx.area: continue
                x, y = mapxy(sx, sy, fm)
                if all(state(x, y, f, True) == 'ok' for f in fs) and all(state(x, y, f, 'meet') != 'bad' for f in fa):
                    out.append(((x, y), (sx, sy)))
                    if len(out) >= n: return out
        return out
    # (the name's place at each frame of a stretch, from where it is and its glides, as journey.html moves it)
    def track(p0, mvs, a, b):
        X, Y = np.full(b - a, p0[0]), np.full(b - a, p0[1]); F = np.arange(a, b)
        for fm_, x1, y1 in mvs:
            u = np.clip((F - fm_) / GL, 0, 1); u = u * u * (3 - 2 * u); X += (x1 - X) * u; Y += (y1 - Y) * u
        return X, Y
    def fails(p0, mvs, a, b):
        """the frames in [a, b) where journey.html would leave it off for the whole stretch: meeting a name placed before it, or
        over half a second standing cut off or under the date or caption"""
        if b <= a: return []
        X, Y = track(p0, mvs, a, b); F = np.arange(a, b); sx, sy = CO[F] * X - SI[F] * Y + OX[F], SI[F] * X + CO[F] * Y + OY[F]
        pic = (sx + hw > 0) & (sx - hw < SW) & (sy + hh > 0) & (sy - hh < SH); bad = []
        # (on the picture only over the region itself: gliding off below for the Peterburg view in 1800 it crossed Pskov, Dec 15)
        bad += list(a + np.where(pic & ~inT(X, Y, F))[0])
        # (gliding, it may pass over another name: journey.html glid)
        gl = np.r_[False, (np.diff(X) != 0) | (np.diff(Y) != 0)]
        bad += list(a + np.where(pic & ~gl & over(sx, sy, F, OB1))[0])
        stl = np.r_[False, np.abs(np.diff(sx)) + np.abs(np.diff(sy)) < 1.3]
        cp = CP[F]; cut = stl & pic & ((sx - hw < -2) | (sx + hw > SW + 2) | (sy - hh < -2) | (sy + hh > SH + 2) | ((sx - hw < 620) & (sy - hh < 190))
                                       | (~np.isnan(cp[:, 0]) & (sx + hw > np.nan_to_num(cp[:, 0], nan=1e9)) & (sx - hw < np.nan_to_num(cp[:, 2], nan=-1e9)) & (sy + hh > np.nan_to_num(cp[:, 1], nan=1e9))))
        k = 0
        while k < len(cut):
            if not cut[k]: k += 1; continue
            e = k
            while e < len(cut) and (cut[e] or (e + 1 < len(cut) and cut[e + 1]) or (e + 2 < len(cut) and cut[e + 2])): e += 1
            if e - k > 30: bad.append(a + k)
            k = e
        return sorted(bad)
    def offn(p0, mvs, a, b):
        """the cost of a glide over [a, b): each frame it is wholly off the picture (sliding off below zooming in to Liozna in
        1798, it came back in from the side a second later); three for each it is on it over the date or the caption (coming back
        to Liadi in 1801 it passed under the date), or over his stops' names; one for each over a town's (gliding in to Liozna
        it crossed Minsk's); and a frame for each 20 px its glides run on the picture (a long glide is a rush across it)"""
        if b <= a: return 0
        X, Y = track(p0, mvs, a, b); F = np.arange(a, b); sx, sy = CO[F] * X - SI[F] * Y + OX[F], SI[F] * X + CO[F] * Y + OY[F]
        pic = (sx + hw > 0) & (sx - hw < SW) & (sy + hh > 0) & (sy - hh < SH); cp = CP[F]
        dc = pic & (((sx - hw < 640) & (sy - hh < 200)) | (~np.isnan(cp[:, 0]) & (sx + hw > np.nan_to_num(cp[:, 0], nan=1e9))
                                                          & (sx - hw < np.nan_to_num(cp[:, 2], nan=-1e9)) & (sy + hh > np.nan_to_num(cp[:, 1], nan=1e9))))
        o1, oa = pic & over(sx, sy, F, OB1), pic & over(sx, sy, F, OB)
        # (the glide's own run on the picture: how far it moves on it beyond what the map moves it)
        dX, dY, F1 = np.diff(X), np.diff(Y), F[1:]
        run = (np.hypot(CO[F1] * dX - SI[F1] * dY, SI[F1] * dX + CO[F1] * dY) * (pic[1:] | pic[:-1])).sum()
        # (off between times on: three a frame, as it is a leaving and a coming back)
        on_ = np.where(pic)[0]; gap = (~pic[on_[0]:on_[-1] + 1]).sum() if len(on_) else 0
        return int((~pic).sum() + 2 * gap + 3 * dc.sum() + 3 * o1.sum() + (oa & ~o1).sum() + run / 20)
    def over(sx, sy, F, O):
        """at each frame, whether the name at (sx, sy) meets any of names O"""
        ox = CO[F][:, None] * O[:, 0] - SI[F][:, None] * O[:, 1] + OX[F][:, None]; oy = SI[F][:, None] * O[:, 0] + CO[F][:, None] * O[:, 1] + OY[F][:, None]
        return ((np.abs(ox - sx[:, None]) < hw + O[:, 2] + 6) & (np.abs(oy - sy[:, None]) < hh + O[:, 3] + 6)).any(1)
    def offs(fm, ref, n=12):
        """spots off the picture (80, 240 or 600 px past an edge) that are inside the region, the nearest to ref first (further
        in, it leaves the picture sooner as the camera pulls back, before the names close in on it: Peterburg, 1800)"""
        g = next((g for fv, g in reversed(VU) if fv <= fm), None); out = []
        if g is None: return out
        for dd in (80, 240, 600):
            for e in 'lrtb':
                for u in np.linspace(0.04, 0.96, 12):
                    sp = (-hw - dd, u * SH) if e == 'l' else (SW + hw + dd, u * SH) if e == 'r' else (u * SW, -hh - dd) if e == 't' else (u * SW, SH + hh + dd)
                    x, y = mapxy(*sp, fm)
                    if contains_xy(g, x, y): out.append((math.hypot(sp[0] - ref[0], sp[1] - ref[1]), (x, y), sp))
        return [(xy, sp) for d__, xy, sp in sorted(out)[:n]]
    pos = first = None; mvs, last = [], -10 ** 9
    # ('carry': a name the clip before left on the picture starts where it stood there)
    if q.get('_start'): pos = first = tuple(q['_start']); print(f"  {q['name']}: from 0.0s where the clip before left it", file=sys.stderr)
    for hi, (a, b) in enumerate(hs):
        fs = list(range(a, b, 6)) + [b - 1]; fm = (a + b) // 2; parts = vis_parts(fm); cands = []; why = ''
        pb = hs[hi - 1][1] if hi > 0 else f0
        # (staying is only for where it stays clear on the way here too: pulling back to Peterburg again in 1800, Vitebsk's
        #  name closed in on it where it stood for the Liozna view)
        clear_ = lambda: not [f_ for f_ in fails(pos, mvs, max(last, f0), b) if f_ >= pb - 30]
        inner = parts[0].intersection(sbox(40, 40, SW - 40, SH - 150)) if parts else None
        if parts and parts[0].area >= 0.05 * SW * SH and inner.area > 0:
            o = polylabel(max(getattr(inner, 'geoms', [inner]), key=lambda g: g.area), tolerance=1.0)
            # (where it is, if that is clear and not far from the middle, saves a glide)
            if pos is not None and all(state(pos[0], pos[1], f, True) == 'ok' for f in fs) and math.hypot(*(np.subtract(scr(*pos, fm), (o.x, o.y)))) < SW / 6 and clear_(): continue
            # (and clear of the names placed before it for a second after the camera moves on: pulling back from Liozna to
            #  Peterburg, Vitebsk's name closed in on it before any glide could take it away)
            fa = list(range(b, min(b + 60, NF), 2))
            cands = spots(fs, fm, parts[0], (o.x, o.y), 420, fa=fa) or spots(fs, fm, parts[0], (o.x, o.y), 420); why = 'middle'
        if not cands and pos is not None and all(state(pos[0], pos[1], f, False) in ('ok', 'off') for f in fs) and clear_(): continue
        if not cands:
            for g in parts:
                if g.area < 0.005 * SW * SH: break
                c_ = g.representative_point(); cands = spots(fs, fm, g, (c_.x, c_.y), 900)
                if cands: why = 'clear'; break
        if not cands:
            # (just off the picture, past the edge nearest to where it is (or to the middle of the picture))
            #  inside the region, so that it does not cross other land on its way there)
            sx, sy = scr(*pos, fm) if pos else (SW / 2, SH / 2)
            e = min((sx, 'l'), (SW - sx, 'r'), (sy, 't'), (SH - sy, 'b'))[1]
            sp = (-hw - 80 if e == 'l' else SW + hw + 80 if e == 'r' else sx, -hh - 80 if e == 't' else SH + hh + 80 if e == 'b' else sy)
            cands = offs(fm, (sx, sy)) or [(mapxy(*sp, fm), sp)]; why = 'off'
            # (and spots inside it near where it is as the camera moves off, that the camera's move takes off the picture: the
            #  shortest way off; pulling back to Peterburg in 1798 it rushed off across the picture as the camera started)
            #  (around where it is as the move starts, half way, and near its end: a short glide late in the move reaches further)
            if pos is not None:
                g_ = next((g for fv, g in reversed(VU) if fv <= fm), None)
                for fq in sorted({pb, (pb + a) // 2, max(pb, a - GL)}):
                    px_, py_ = scr(*pos, fq)
                    for rad in range(120, 721, 120):
                        for k_ in range(16):
                            sp_ = (px_ + rad * math.cos(k_ * math.pi / 8), py_ + rad * math.sin(k_ * math.pi / 8)); x_, y_ = mapxy(*sp_, fq)
                            if g_ is not None and contains_xy(g_, x_, y_) and all(state(x_, y_, f, True) == 'off' for f in fs):
                                cands.append(((x_, y_), scr(x_, y_, fm)))
        if pos is None:
            pos = first = cands[0][0]; print(f"  {q['name']}: from {a / FPS:.1f}s at {cands[0][1][0]:.0f},{cands[0][1][1]:.0f} on the picture ({why})", file=sys.stderr); continue
        # the glide: the first of the spots, at the first of the times (from a glide's length before the camera stops back to the
        # end of the stop before; then into this stop), that passes journey.html's rules from the glide to the next stop's end
        # (checked through the end of this stop: what follows is the next glide's to clear; and if no spot passes, just off the
        #  picture, past its nearest edge, as a last resort)
        b2 = b; done = False
        if why != 'off':
            # (past each edge, the nearest first: the nearest can be through the names the camera pulls back onto)
            sx, sy = scr(*pos, fm); of_ = offs(fm, (sx, sy))
            for d__, e in sorted([(sx, 'l'), (SW - sx, 'r'), (sy, 't'), (SH - sy, 'b')]):
                sp = (-hw - 80 if e == 'l' else SW + hw + 80 if e == 'r' else sx, -hh - 80 if e == 't' else SH + hh + 80 if e == 'b' else sy)
                of_ = of_ + [(mapxy(*sp, fm), sp)]
            cands = cands + of_
        # (any time from the end of the stop before (as the camera pulls back from it, names close in on each other) to a little
        #  into this one: first those that end as the camera stops, the latest first, so it moves with the camera; then later)
        T_ = {int(max(fg_, last + GL, f0 + 1)) for fg_ in range(pb - 30, a + 37, 6)}
        times = sorted([x for x in T_ if x + GL <= a], reverse=True) + sorted(x for x in T_ if x + GL > a)
        near_ = (0, None); best = None
        for tgt, sp in cands:
            ok_ = []
            for fg in times:
                # (what fails before the earliest of these times no glide here can mend: the final check reports it)
                bad_ = [f_ for f_ in fails(pos, mvs + [[fg, tgt[0], tgt[1]]], max(last, f0), b2) if f_ >= min(times)]
                if bad_ and bad_[0] > near_[0]: near_ = (bad_[0], (fg, sp))
                if not bad_: ok_.append(fg)
            if ok_:
                # (of the times that pass, the cheapest by offn; for a spot in the middle, the first spot that passes; for one off
                #  the picture, the cheapest of them all)
                cs = [offn(pos, mvs + [[t_, tgt[0], tgt[1]]], max(last, f0, pb - 30), b2) for t_ in ok_]; i_ = int(np.argmin(cs))
                if best is None or cs[i_] < best[0]: best = (cs[i_], ok_[i_], tgt, sp)
                if why != 'off': break
        if best:
            c_, fg, tgt, sp = best
            mvs.append([fg, round(float(tgt[0]), 1), round(float(tgt[1]), 1)]); last = fg; pos = tgt; done = True
            print(f"  {q['name']}: {a / FPS:.1f}-{b / FPS:.1f}s at {sp[0]:.0f},{sp[1]:.0f} on the picture ({why}), gliding from {fg / FPS:.2f}s (cost {c_})", file=sys.stderr)
        if not done: print(f"  {q['name']}: {a / FPS:.1f}-{b / FPS:.1f}s no glide passes (the best fails from {near_[0] / FPS:.2f}s: {near_[1]}); stays", file=sys.stderr)
    if first is None: return None
    bad = fails(first, mvs, f0, NF)
    if bad: print(f"  {q['name']}: WARNING journey.html would leave it off: {len(bad)} frames, at " + ', '.join(f'{f_ / FPS:.2f}' for f_ in bad[:12]) + 's', file=sys.stderr)
    return round(float(first[0]), 1), round(float(first[1]), 1), mvs

def country_middles(J, LAYERS, px, lonlat, path, cam, W, H, caps=(), obst=(), dist=None):
    """Each country's name in the middle of the country (the owner, Dec 14, on CANADA set by Toronto: "if you can't see it because
    it's in the middle of the country then so be it, so we won't see it for now"): the point of the country's land (the piece its
    map name stands on) furthest from its borders and coasts, on this map. Moved, if need be, the least it takes, staying inside
    the country, to keep the name off his route at the zoom the camera mostly shows it at (LITHUANIA, with the line to
    Königsberg through it). {name: [x, y] in main-map px, or None where the middle is off the map: left unnamed}. A map name
    that shares its piece of land with another's (MOROCCO and ALGERIA, both on French Africa) keeps its own spot."""
    if not J.get('country_middle', True): return {}, [], {}, {}, {}
    from shapely.geometry import Polygon, Point, box as sbox
    from shapely.ops import unary_union, polylabel
    from shapely.prepared import prep
    spec = {s['name']: s for s in json.load(open('frames.json'))}[J['canvas']]
    sets = json.load(open('../film/film.json'))['sets'] if os.path.exists('../film/film.json') else {}
    if spec['set'] in sets:
        lands = [(f['n'], unary_union([Polygon(r[0], r[1:]).buffer(0) for r in f['r']])) for f in sets[spec['set']]['f']]
    else:
        # (the work folder's film.json holds only the 1929 set: the others from the border maps they were made from, whole,
        #  not the map's own fills, which stop at its edge and would put the SOVIET UNION's middle on the map. C1908: the
        #  Cliopatria polities of 1908; S1939-09, S1940-06: the Stanford month map just before that month, 30 Aug 1939, 31 May 1940)
        S_ = spec['set']; T = json.load(open('../film/' + ('borders.topojson' if S_[0] == 'C' else 'ww2_borders.topojson')))
        sc, tr = T['transform']['scale'], T['transform']['translate']; arcs = []
        for a in T['arcs']:
            c = np.cumsum(np.asarray(a, float), axis=0); arcs.append(list(zip(c[:, 0] * sc[0] + tr[0], c[:, 1] * sc[1] + tr[1])))
        def ring(ix):
            out = []
            for i in ix: p_ = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p_ if not out else p_[1:]
            return out
        G = T['objects']['borders']['geometries']
        if S_[0] == 'C':
            y = int(S_[1:5]); keep = lambda p: p.get('Name') if p.get('Type') == 'POLITY' and p['FromYear'] <= y <= p['ToYear'] else None
        else:
            m = max(g['properties']['date'] for g in G if g['properties']['date'] < S_[1:] + '-01'); keep = lambda p: p['name'] if p['date'] == m else None
        by = {}
        for g in G:
            n = keep(g.get('properties', {}))
            if not n: continue
            for pg in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
                by.setdefault(n, []).append(Polygon(ring(pg[0]), [ring(r) for r in pg[1:]]).buffer(0))
        lands = [(n, unary_union(ps)) for n, ps in by.items()]
    piece = {}                                          # name -> (country, index of the piece of land)
    for cv in [J['canvas']] + [L['canvas'] for L in LAYERS]:
        if not os.path.exists(f'out/{cv}.json'): continue
        L = next((L for L in LAYERS if L['canvas'] == cv), None)
        for x, y, t, kind in json.load(open(f'out/{cv}.json')).get('labels', []):
            if kind != 'c' or t in piece or '\n' in t: continue
            mx, my = (x, y) if L is None else (L['x0'] + L['s'] * x, L['y0'] + L['s'] * y); lo, la = lonlat(mx, my); p = Point(lo, la)
            for n, g in lands:
                parts = list(getattr(g, 'geoms', [g]))
                j = next((i for i, q in enumerate(parts) if q.contains(p)), None)
                if j is not None: piece[t] = (n, j); break
    # (two map names on units of one empire, ERETZ YISROEL and TRANSJORDAN on 'British Africa|Palestine' and '|Transjordan',
    #  MOROCCO and ALGERIA on 'French Africa|...', share as they did when the 1929 set had them as one piece, Dec 14: each keeps
    #  its map spot, with no other spots)
    grp = lambda v: (v[0].split('|')[0], -1) if '|' in v[0] else v
    shared = {v for v in piece.values() if sum(grp(w) == grp(v) for w in piece.values()) > 1}
    R = np.array([[q[0], q[1]] for q in path], float).reshape(-1, 2); C_ = np.array([[c[0], c[1], c[2]] for c in cam], float)
    # (the route as points at most half a map pixel apart, so a long straight stretch of it, a sea lane, is not missed between two
    #  of its corners)
    if len(R) > 1: R = np.concatenate([np.linspace(R[i], R[i + 1], max(2, int(np.hypot(*(R[i + 1] - R[i])) / 0.5) + 1))[:-1] for i in range(len(R) - 1)] + [R[-1:]])
    # (and with how far along it each point is, for the route as drawn at each moment: up to where he is)
    RP = np.array([[q[0], q[1], q[2]] for q in path], float).reshape(-1, 3)   # (none, nesius: no journey of his own)
    RD = np.concatenate([np.linspace(RP[i], RP[i + 1], max(2, int(np.hypot(*(RP[i + 1, :2] - RP[i, :2])) / 0.5) + 1))[:-1] for i in range(len(RP) - 1)] + [RP[-1:]]) if len(RP) > 1 else RP
    DIST = None if dist is None else np.asarray(dist, float)
    out, areas = {}, {}
    for t, (n, j) in piece.items():
        if (n, j) in shared: continue
        g = dict(lands)[n]; q = list(getattr(g, 'geoms', [g]))[j]
        ring = lambda cs: [tuple(px(a, b)) for a, b in cs]
        poly = Polygon(ring(q.exterior.coords), [ring(i.coords) for i in q.interiors]).buffer(0).simplify(0.3)
        areas[t] = round(float(poly.area), 1)
        m = polylabel(poly, tolerance=0.5); mx, my = m.x, m.y
        if not (0 <= mx <= W and 0 <= my <= H): out[t] = None; continue
        # the zoom the camera mostly has with this spot on the picture (none: it is never on it, nothing to keep clear of)
        on = (np.abs(mx - C_[:, 0]) * C_[:, 2] < SW / 2) & (np.abs(my - C_[:, 1]) * C_[:, 2] < SH / 2)
        if on.any():
            # (kept clear of the route at the camera's further-out zooms with it on the picture, where the name covers the most
            #  map, if that can be done near enough the middle; else at the zoom it mostly has: CZECHOSLOVAKIA and AUSTRIA with the
            #  line through them as the clip opens, far out)
            for zt in (float(np.percentile(C_[on, 2], 10)), float(np.median(C_[on, 2]))):
                hw, hh = (len(t) * 26.5 + 20) / 2 / zt, 36 / 2 / zt
                hits = lambda cx, cy: bool(((np.abs(R[:, 0] - cx) < hw) & (np.abs(R[:, 1] - cy) < hh)).any())
                if not hits(mx, my): break
                # (never further than about a third of the country's size from its middle: kept clear at the camera's furthest-out
                #  zooms, AUSTRIA went to its far western tip; a name the line crosses for a moment is better than a name at the edge)
                pp = prep(poly); stp = hh / 2; n_ = int(3 * hw / stp); best = None; dm2 = (0.15 * math.sqrt(poly.area)) ** 2   # (a sixth, not a third: LITHUANIA sat low in its corner; the owner, Dec 14)
                cand = sorted(((i * stp) ** 2 + (k_ * stp) ** 2, mx + i * stp, my + k_ * stp) for i in range(-n_, n_ + 1) for k_ in range(-n_, n_ + 1)
                              if (i * stp) ** 2 + (k_ * stp) ** 2 <= dm2)
                for tier in (0, 1):
                    for _, cx, cy in cand:
                        if hits(cx, cy): continue
                        if (pp.contains(sbox(cx - hw, cy - hh, cx + hw, cy + hh)) if tier == 0 else pp.contains(Point(cx, cy))): best = (cx, cy); break
                    if best: break
                if best: mx, my = best; break
        out[t] = [round(float(mx), 1), round(float(my), 1)]
    print('  country names:', ', '.join(f'{t} {"off the map" if v is None else "%.2f,%.2f" % tuple(lonlat(*v))}' for t, v in out.items()), file=sys.stderr)
    more, alts, seen = country_spots(J, LAYERS, lands, piece, shared, out, px, R, cam, W, H, spec, caps, obst, RD, DIST)
    areas.update({m['name']: m['a'] for m in more})
    rn = J.get('rename') or {}; areas.update({rn[t]: a for t, a in list(areas.items()) if t in rn})
    return out, more, alts, seen, areas

# (the owner, Dec 14 (Canada set by Toronto): "if you can't see it because it's in the middle of the country then so be it")
NO_ALTS = {'CANADA'}

def country_spots(J, LAYERS, lands, piece, shared, out, px, R, cam, W, H, spec, caps=(), obst=(), RD=None, DIST=None):
    """Every country clearly on the picture named (the owner, Dec 14: "places like Latvia and Germany which are clearly in frame
    yet with no country"). (1) The countries the maps' own names leave out (NICE), each in its middle. (2) Other spots for a
    country's name, for where its middle is off the picture, or taken (LATVIA's by Riga): the camera every half second, and for
    each country with a good part of the picture (3%) clear of the edges, the date and the caption, the spot nearest the middle of
    that part where the name fits inside the country, off his route and his stops where it can be. journey.html tries the middle
    first, then these, the most used first, and never shows a name twice on the picture at once. Returns (more: [{name, x, y}],
    alts: {name: [[x, y], ...]}, seen: {name: [frames it is clearly on the picture with room for its name]}, for checking)"""
    from shapely.geometry import Polygon, Point, box as sbox
    from shapely.ops import polylabel
    from shapely.prepared import prep
    from shapely.affinity import affine_transform
    if not J.get('country_alts', spec['set'][0] == 'C'): return [], {}, {}
    rn, hide = J.get('rename') or {}, set(J.get('labels_hide', [])) | NO_ALTS
    texts = set()
    for cv in [J['canvas']] + [L['canvas'] for L in LAYERS]:
        if os.path.exists(f'out/{cv}.json'): texts |= {l[2] for l in json.load(open(f'out/{cv}.json')).get('labels', [])}
    texts |= set(piece)
    named = {}
    for t, v in piece.items(): named.setdefault(v[0], []).append(t)
    def mpoly(q):
        rg = lambda cs: [tuple(px(a, b)) for a, b in cs]
        return Polygon(rg(q.exterior.coords), [rg(i.coords) for i in q.interiors]).buffer(0).simplify(0.5)
    more, jobs = [], []
    for n, g in lands:
        parts = sorted(getattr(g, 'geoms', [g]), key=lambda q: -q.area)
        if n in named:
            if len(named[n]) != 1: continue
            t = named[n][0]
            if piece[t] in shared or '\n' in t: continue
            main = out.get(t)
        elif n in NICE and NICE[n] not in texts:
            t = NICE[n]; P0 = mpoly(parts[0]); m = polylabel(P0, tolerance=0.5)
            main = [round(m.x, 1), round(m.y, 1)] if 0 <= m.x <= W and 0 <= m.y <= H else None
            # (in its middle only if the name, at the closer zooms the camera has there, is mostly inside the country: LUXEMBOURG
            #  stood over Lorraine, many times the country's size)
            if main:
                C2 = np.array([[c[0], c[1], c[2]] for c in cam], float); on_ = (np.abs(main[0] - C2[:, 0]) * C2[:, 2] < SW / 2) & (np.abs(main[1] - C2[:, 1]) * C2[:, 2] < SH / 2)
                zt = float(np.percentile(C2[on_, 2], 75)) if on_.any() else 1.0; hw, hh = (len(t) * 26.5 + 20) / 2 / zt, 18 / zt
                bx_ = sbox(main[0] - hw, main[1] - hh, main[0] + hw, main[1] + hh)
                if P0.intersection(bx_).area < 0.6 * bx_.area: main = None      # (most of the name inside: BELGIUM yes, LUXEMBOURG no)
            if main and t not in hide: more.append({'name': t, 'x': main[0], 'y': main[1], 'a': round(float(P0.area), 1)})
        else: continue
        T_ = rn.get(t, t)
        if T_ in hide: continue
        jobs.append((T_, [mpoly(q) for q in parts if q.area >= 0.05 * parts[0].area], main))
    ST_ = [[px(*J['places'][s]) for s in {x for L in J['legs'] for x in (L['a'], L['b'])} if isinstance(s, str) and s in J['places']]]
    STP = np.array(ST_[0], float).reshape(-1, 2)
    safe = sbox(40, 40, SW - 40, SH - 150).difference(sbox(0, 0, 600, 190)); AS = SW * SH
    # and a spot is no use for a time the name is near the picture (within 300 px of it) if, anywhere in that time, the camera holds
    # still (half a second or more) with the name standing cut off by the edge of the picture, or under the date: journey.html
    # never shows a name so, and shows a name for the whole of such a time or not at all. UNITED STATES: every spot near the
    # middle as he stays in Boston stood half out at the left edge as he lands in New York; so each spot is also tried moved a
    # little (up to an eighth of the picture each way, still inside the country's part on the picture there), and so is the middle
    # at each of its other moments, and the best one kept
    C2 = np.array([[c[0], c[1], c[2], c[3] if len(c) > 3 else 0.0] for c in cam], float)
    CC, SS = C2[:, 2] * np.cos(C2[:, 3]), C2[:, 2] * np.sin(C2[:, 3])
    # (the caption's text, as journey.html capLayout sets it: 42 px lines of at most 1560 px, centred at the bottom; its width
    #  from the letters' usual width)
    CP = np.tile(np.array([[SW, SH, 0.0]]), (len(cam), 1))
    for c in caps:
        n_ = max(1, math.ceil(len(c['text']) * 20.5 / 1560)); wm = min(1560, len(c['text']) * 20.5 / n_)
        CP[max(0, c['f0'] - 30):min(len(cam), c['f1'] + 30)] = [SW / 2 - wm / 2 - 30, SH - 64 - (n_ - 1) * 56 - 52, SW / 2 + wm / 2 + 30]
    def usable(q, t, full=False):
        hw, hh = (len(t) * 26.5 + 20) / 2, 18
        sx = CC * (q[0] - C2[:, 0]) - SS * (q[1] - C2[:, 1]) + SW / 2; sy = SS * (q[0] - C2[:, 0]) + CC * (q[1] - C2[:, 1]) + SH / 2
        st = np.r_[False, np.abs(np.diff(sx)) + np.abs(np.diff(sy)) < 1.3]
        vis = (sx + hw > 2) & (sx - hw < SW - 2) & (sy + hh > 2) & (sy - hh < SH - 2)
        bad = st & vis & ((sx - hw < -2) | (sx + hw > SW + 2) | (sy - hh < -2) | (sy + hh > SH + 2) | ((sx - hw < 420) & (sy - hh < 172))
                          | ((sx - hw < CP[:, 2]) & (sx + hw > CP[:, 0]) & (sy + hh > CP[:, 1])))
        # (and his stops' names whose side the clip fixes, wherever both are on the picture: a name that meets one at any moment
        #  is lost for that whole time. EGYPT's spots over northern Sinai, right of Alexandria's name as the camera closes in)
        hit = np.zeros(len(sx), bool)
        for ox, oy, b0, b1, b2, b3 in obst:
            qx = CC * (ox - C2[:, 0]) - SS * (oy - C2[:, 1]) + SW / 2; qy = SS * (ox - C2[:, 0]) + CC * (oy - C2[:, 1]) + SH / 2
            on_ = (qx + b2 > -40) & (qx + b0 < SW + 40) & (qy + b3 > -40) & (qy + b1 < SH + 40)
            hit |= vis & on_ & (sx - hw < qx + b2 + 7) & (sx + hw > qx + b0 - 7) & (sy - hh < qy + b3 + 7) & (sy + hh > qy + b1 - 7)
        # (and the route as drawn by then through the name, on the picture: half a second of that in all and the spot is no use
        #  for that time, as for his stops' names (the owner, Dec 14). GERMANY with the line from Bremerhaven to Berlin through it
        #  all the way home, UNITED STATES with the line from Pittsburgh to Philadelphia through it. A point of the route is in
        #  the name's box at any zoom below hw/|dx| and hh/|dy|: so, as he goes on, the highest such zoom of the route drawn so far)
        cross = np.zeros(len(sx), bool)
        if DIST is not None and len(DIST) == len(sx):
            ox, oy = RD[:, 0] - q[0], RD[:, 1] - q[1]; zl = C2[:, 2].min()
            nb = (np.abs(ox) * zl < hw) & (np.abs(oy) * zl < hh)
            if nb.any():
                Zp = np.minimum(hw / np.maximum(np.abs(ox[nb]), 1e-9), hh / np.maximum(np.abs(oy[nb]), 1e-9)); dp = RD[nb, 2]; o_ = np.argsort(dp, kind='stable')
                dps, Zc = dp[o_], np.maximum.accumulate(Zp[o_]); k = np.searchsorted(dps, DIST, side='right') - 1
                cross = vis & (k >= 0) & (C2[:, 2] < Zc[np.maximum(k, 0)])
        near = (sx + hw > -300) & (sx - hw < SW + 300) & (sy + hh > -300) & (sy - hh < SH + 300)
        def runs(m): d = np.diff(np.r_[0, m.astype(np.int8), 0]); return np.where(d == 1)[0], np.where(d == -1)[0]
        bs, be = runs(bad); lg = bs[(be - bs) > 30]; ok = np.zeros(len(sx), bool); rr = list(zip(*runs(near)))
        for a_, b_ in rr:
            if not ((lg >= a_) & (lg < b_)).any() and not hit[a_:b_].any() and cross[a_:b_].sum() <= 30: ok[a_:b_] = True
        return (ok, vis, rr) if full else ok
    # (a country's own middle as well: where it is no use, the other spots are looked for even while it is on the picture: ITALY's
    #  middle under the caption as the camera stops over the Alps, and no other spot for it)
    main_ok = {T_: usable(main, T_) for T_, polys, main in jobs if main}
    alts, seen, mids = {}, {}, {}
    for f in range(0, len(cam), 30):
        cx, cy, z = cam[f][0], cam[f][1], cam[f][2]; r = cam[f][3] if len(cam[f]) > 3 else 0.0; c_, s_ = math.cos(r), math.sin(r)
        M = [z * c_, -z * s_, z * s_, z * c_]; M += [SW / 2 - (M[0] * cx + M[1] * cy), SH / 2 - (M[2] * cx + M[3] * cy)]
        h_ = (SW + SH) / 2 / z; vb = sbox(cx - h_, cy - h_, cx + h_, cy + h_)
        scr = lambda A: np.stack([M[0] * A[:, 0] + M[1] * A[:, 1] + M[4], M[2] * A[:, 0] + M[3] * A[:, 1] + M[5]], 1) if len(A) else A
        Rs = R[(np.abs(R[:, 0] - cx) < h_) & (np.abs(R[:, 1] - cy) < h_)]; Rs = scr(Rs); Ss = scr(STP)
        for T_, polys, main in jobs:
            hw, hh = (len(T_) * 26.5 + 20) / 2, 18
            mon = bool(main) and safe.contains(Point(M[0] * main[0] + M[1] * main[1] + M[4], M[2] * main[0] + M[3] * main[1] + M[5]))
            for P0 in polys:
                if not P0.intersects(vb): continue
                vis = affine_transform(P0.intersection(vb), M).intersection(safe)
                if vis.is_empty or vis.area < 0.06 * AS: continue
                big = max(getattr(vis, 'geoms', [vis]), key=lambda q: q.area)
                if big.geom_type != 'Polygon' or big.area < 0.06 * AS: continue
                # the middle of the part on the picture, as it is: not pushed aside off his route or his stops (the owner, Dec 14:
                # LATVIA pushed away from Riga to the country's eastern edge, UNITED STATES off to one side: "how are these off
                # center"); only if the name is (nearly) all inside that part there
                o = polylabel(big, tolerance=1.0); bx_ = sbox(o.x - hw, o.y - hh, o.x + hw, o.y + hh)
                if big.intersection(bx_).area < 0.85 * bx_.area: continue
                best = (o.x, o.y)
                seen.setdefault(T_, []).append(f); mids.setdefault(T_, {})[f] = (o.x, o.y, M)
                if mon and main_ok[T_][f]: continue     # (its middle is on the picture, and of use: the middle is used)
                dx, dy = best[0] - SW / 2, best[1] - SH / 2; mx, my = cx + (c_ * dx + s_ * dy) / z, cy + (-s_ * dx + c_ * dy) / z
                if main and main_ok[T_][f] and math.hypot(mx - main[0], my - main[1]) * z < hw: continue
                L_ = alts.setdefault(T_, [])
                q = next((q for q in L_ if math.hypot(mx - q[0], my - q[1]) * z < hw), None)
                if q: q[2] += 1; q[4].append((mx, my, (cx, cy, z, c_, s_, big)))
                else: L_.append([mx, my, 1, (cx, cy, z, c_, s_, big), [(mx, my, (cx, cy, z, c_, s_, big))]])
    # which spots, and in what order (journey.html tries them in this order, shows a country's name at one spot at a time, and
    # shows it at a spot for the whole of a time the spot is near the picture or not at all): one by one, the spot that adds the
    # most of the time the country is clearly on the picture with its name there whole and clear of the edges, the date and the
    # caption (a moment near that moment's middle, within a quarter of the picture's width, in full, one further off at half),
    # counting only its times near the picture in which no spot already taken is on the picture with it. Not the order of how
    # often each was the middle: UNITED STATES's most usual spot, the middle as the camera crosses the Midwest, was on the
    # picture for only half the tour, and kept the name off the spots on it nearly all of it
    def gains(q, t):
        hw, hh = (len(t) * 26.5 + 20) / 2, 18
        ok, vis, rr = usable(q, t, True); w = {}
        for f, (ox, oy, M) in mids.get(t, {}).items():
            if not ok[f]: continue
            sx, sy = M[0] * q[0] + M[1] * q[1] + M[4], M[2] * q[0] + M[3] * q[1] + M[5]
            if safe.contains(sbox(sx - hw, sy - hh, sx + hw, sy + hh)): w[f] = 1 if math.hypot(sx - ox, sy - oy) < SW / 4 else 0.5
        return [(a_, b_, vis[a_:b_], {f: x for f, x in w.items() if a_ <= f < b_}) for a_, b_ in rr if ok[a_]]
    mains = {T_: main for T_, polys, main in jobs if main}
    out_ = {}
    for t, L_ in alts.items():
        hw, hh = (len(t) * 26.5 + 20) / 2, 18; cands = []
        for q in sorted(L_, key=lambda q: -q[2])[:8]:
            mine = []
            def tryq(mx_, my_, fr, ddx, ddy):
                cx, cy, z, c_, s_, big = fr
                sx, sy = c_ * z * (mx_ - cx) - s_ * z * (my_ - cy) + SW / 2 + ddx * SW / 16, s_ * z * (mx_ - cx) + c_ * z * (my_ - cy) + SH / 2 + ddy * SH / 16
                bx_ = sbox(sx - hw, sy - hh, sx + hw, sy + hh)
                if (ddx or ddy) and big.intersection(bx_).area < 0.85 * bx_.area: return
                dx, dy = sx - SW / 2, sy - SH / 2; v = [cx + (c_ * dx + s_ * dy) / z, cy + (-s_ * dx + c_ * dy) / z, q[2]]
                g = gains(v, t); mine.append((sum(sum(d.values()) for *_, d in g), v, g))
            # (the spot itself, the middles of its other moments, and the best of those moved a little: up to an eighth of the
            #  picture each way, still inside the country's part on the picture there)
            for mx_, my_, fr in q[4][::max(1, len(q[4]) // 6)]: tryq(mx_, my_, fr, 0, 0)
            for tot, v, g in sorted(mine, key=lambda m: -m[0])[:2]:
                fr = next(fr for mx_, my_, fr in q[4] if abs(mx_ - v[0]) < 1e-6 and abs(my_ - v[1]) < 1e-6)
                for ddx in (-2, -1, 0, 1, 2):
                    for ddy in (-2, -1, 0, 1, 2):
                        if ddx or ddy: tryq(v[0], v[1], fr, ddx, ddy)
            cands += sorted(mine, key=lambda m: -m[0])[:4]
        O = np.zeros(len(cam), bool); cov = set(); picked = []
        if t in mains:
            for a_, b_, vs, d in gains(mains[t], t): O[a_:b_] |= vs; cov |= set(d)
        while len(picked) < 6:
            best = None
            for k_, (tot, v, g) in enumerate(cands):
                if k_ in picked or tot <= (best[0] if best else 0): continue
                n = sum(sum(x for f, x in d.items() if f not in cov) for a_, b_, vs, d in g if not (vs & O[a_:b_]).any())
                if n > (best[0] if best else 0): best = (n, k_)
            if not best: break
            picked.append(best[1])
            for a_, b_, vs, d in [r_ for r_ in cands[best[1]][2] if not (r_[2] & O[r_[0]:r_[1]]).any()]: O[a_:b_] |= vs; cov |= set(d)
        out_[t] = [[round(float(cands[k_][1][0]), 1), round(float(cands[k_][1][1]), 1)] for k_ in picked]
    alts = {t: v for t, v in out_.items() if v}
    print('  more country names:', ', '.join(q['name'] for q in more), '| other spots:', ', '.join(f'{t} {len(v)}' for t, v in alts.items()), file=sys.stderr)
    return more, alts, seen

def after_sunset(t, lon, lat, tz=None):
    """Whether local time t (a naive datetime, the clip's clock) is past that day's sunset at lon, lat (NOAA's formulas;
    the zone is round(lon / 15) hours from UTC unless tz gives it)."""
    zone = round(lon / 15) if tz is None else tz
    n = t.timetuple().tm_yday; g = 2 * math.pi / 365 * (n - 1)
    eqt = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    dec = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
           - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    la = math.radians(lat); c = math.cos(math.radians(90.833)) / (math.cos(la) * math.cos(dec)) - math.tan(la) * math.tan(dec)
    ha = math.degrees(math.acos(max(-1.0, min(1.0, c))))
    set_utc = 720 - 4 * (lon - ha) - eqt                                 # minutes after midnight UTC
    local = t.hour * 60 + t.minute + t.second / 60
    return local - zone * 60 >= set_utc

def canvas_offset(a_, b_):
    """where map b_'s pixel (0, 0) falls on map a_, for two maps of one projection and scale (w1915 on w1813)"""
    S = {s['name']: s for s in json.load(open('frames.json'))}; a, b = S[a_], S[b_]
    if a['proj'] != b['proj'] or a['k'] != b['k']: sys.exit(f'{b_} is not drawn as {a_} is')
    T = Transformer.from_crs('EPSG:4326', a['proj'], always_xy=True); xa, ya = T.transform(*a['center']); xb, yb = T.transform(*b['center']); k = a['k'] / 1000
    return [round(a['W'] / 2 + (xb - xa) * k - b['W'] / 2, 2), round(a['H'] / 2 - (yb - ya) * k - b['H'] / 2, 2)]

def fills_from(J):
    """'fills_add': {'canvas': map, 'names': [fill, ...]}: areas of another map of the same projection, drawn on this one (rashab: the
    land the Germans and Austrians hold in 1915, from the w1915 map, on w1813, for the 'occupied' zones of zones1915)"""
    fa = J.get('fills_add')
    if not fa: return None
    ox, oy = canvas_offset(J['canvas'], fa['canvas']); F = json.load(open(f"out/{fa['canvas']}.json"))
    fills = [{'n': f['n'], 'p': [[[[round(x + ox, 1), round(y + oy, 1)] for x, y in r] for r in poly] for poly in f['p']]} for f in F['fills'] if f['n'] in fa['names']]
    # ('clip_to': (holders, date): each area only on the land those held on this map that day: the land the Germans and Austrians
    #  took in 1915 was Russia's, and the w1915 map's borders run a little off this map's, so its areas spilled into Austria's own
    #  Galicia (the owner, Dec 19, "what appears to be occupied territory INSIDE of Austrian borders"))
    if fa.get('clip_to'):
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        # (or {area: (holders, date)}, each area on its own holders' land: 'Held by Russia', the corner of Austria's Galicia Russia
        #  still holds in 1915, only on Austria's land, as the German and Austrian areas only on Russia's)
        CT = fa['clip_to'] if isinstance(fa['clip_to'], dict) else {f['n']: fa['clip_to'] for f in fills}
        day = max(v[1] for v in CT.values()); CV = json.load(open(f"out/{J['canvas']}.json"))
        P_ = lambda P: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in P if len(r[0]) >= 3])
        G = {}
        for fl in CV['fills']: G[fl['n']] = unary_union([G.get(fl['n'], Polygon()), P_(fl['p'])])
        for e in sorted([e for e in CV.get('events', []) if e['d'] <= day], key=lambda e: e['d']):
            q = P_(e['p'])
            for n in G: G[n] = G[n].difference(q)
            G[e['to']] = G.get(e['to'], Polygon()).union(q)
        out = []
        for f in fills:
            if f['n'] not in CT: out.append(f); continue
            land = unary_union([G[n] for n in CT[f['n']][0] if n in G]).buffer(1.0)
            g = P_(f['p']).intersection(land)
            ps = [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and q.area > 2]
            out.append({'n': f['n'], 'p': [[[[round(x, 1), round(y, 1)] for x, y in q.exterior.coords]] + [[[round(x, 1), round(y, 1)] for x, y in i.coords] for i in q.interiors] for q in ps]})
        fills = out
    # (and its lines, 'lines': the October 1915 front and the line between the German and Austrian zones)
    return {'fills': fills,
            'lines': {k_: [[[round(x + ox, 1), round(y + oy, 1)] for x, y in l] for l in F.get(k_) or []] for k_ in fa.get('lines', [])}}

def own_from(J):
    """'own': [(date, from, to, name, until)]: a piece of the map's own (a dated change, by its day and the holders it went from and to)
    drawn as an area of its own in that holder's colour family, named 'name' in 'tint', from the change until 'until' (or for
    good): the Kingdom of Poland (Congress Poland), the Duchy of Warsaw's land that went to Russia on 9 June 1815, the Tsar its
    king but its own kingdom with its own laws, outside the T'chum (the owner, Dec 16: "If it's the Kingdom of Poland, then why
    the fuck does it look like it's the same country?"; "It's fine to be Russia's color, just a bit of a different shade").
    Its new border is the stretch of the piece's edge far (> 60 px) from every line of the map's border version of that day:
    the line with the holder (Russia); the stretches where the piece's edge only runs a little off the drawn lines with
    Prussia, Austria and Krakow (its source differs from theirs by up to 26 px) and its two slivers are left out. The area
    drawn is the face those lines and the new border close, so its colour ends on the lines as drawn."""
    from shapely.geometry import LineString, Point, Polygon
    from shapely.ops import unary_union, polygonize, nearest_points
    out = []
    if not J.get('own'): return out
    CV = json.load(open(f"out/{J['canvas']}.json"))
    for d, fr, to, name, until in J['own']:
        E = [e for e in CV.get('events', []) if e['d'] == d and e['from'] == fr and e['to'] == to]
        assert E, (d, fr, to)
        BL = [LineString(l) for v in CV.get('bver', []) if v['d'] == d for l in v['b'] if len(l) > 1]
        B = unary_union(BL)
        runs = []
        for e in E:
            for poly in e['p']:
                for r in poly[:1]:                  # (its outer edge: the holes in it are slivers of its source)
                    cur = []
                    for i in range(len(r) - 1):
                        a_, b_ = Point(r[i]), Point(r[i + 1])
                        if B.distance(a_) < 2 and B.distance(b_) < 2 and B.distance(LineString([r[i], r[i + 1]]).interpolate(0.5, normalized=True)) < 2:
                            if len(cur) > 1: runs.append(cur)
                            cur = []; continue
                        if not cur: cur = [list(r[i])]
                        cur.append(list(r[i + 1]))
                    if len(cur) > 1: runs.append(cur)
        runs = [q for q in runs if LineString(q).length > 60 and max(B.distance(Point(p_)) for p_ in q) > 60]
        ch = True                                   # (runs split where the ring starts, joined again)
        while ch:
            ch = False
            for a_ in runs:
                for b_ in runs:
                    if a_ is not b_ and np.hypot(a_[-1][0] - b_[0][0], a_[-1][1] - b_[0][1]) < 0.01:
                        a_ += b_[1:]; runs.remove(b_); ch = True; break
                if ch: break
        lines = []
        for q in runs:                              # (each end on the drawn line it meets, and a hair past it, so the faces close)
            for k_, k2 in ((0, 1), (-1, -2)):
                if B.distance(Point(q[k_])) < 60:
                    sp = nearest_points(B, Point(q[k_]))[0]; q[k_] = [sp.x, sp.y]
            ext = [list(q[0]), *q, list(q[-1])]
            for k_, k2 in ((0, 1), (-1, -2)):
                dx, dy = q[k_][0] - q[k2][0], q[k_][1] - q[k2][1]; n_ = math.hypot(dx, dy) or 1
                ext[k_] = [q[k_][0] + 2 * dx / n_, q[k_][1] + 2 * dy / n_]
            lines.append(ext)
        piece = unary_union([Polygon(poly[0]) for e in E for poly in e['p'] if len(poly[0]) > 3]).buffer(0)
        faces = list(polygonize(unary_union(BL + [LineString(q) for q in lines])))
        K = unary_union([f for f in faces if f.intersection(piece).area > 0.5 * f.area])
        print(f"own {name}: area {K.area:.0f} against the piece's {piece.area:.0f}, border {sum(LineString(q).length for q in runs):.0f} px")
        assert abs(K.area / piece.area - 1) < 0.1, 'the face does not match the piece'
        polys = [K] if K.geom_type == 'Polygon' else list(K.geoms)
        out.append({'d': d, 'from': fr, 'to': to, 'as': name, 'until': until,
                    'p': [[[[round(x, 1), round(y, 1)] for x, y in g.exterior.coords]] for g in polys],
                    'b': [[[round(x, 1), round(y, 1)] for x, y in q] for q in runs]})
    return out

def over_of(path, legs, JL, i):
    """the earlier leg of leg i's trip that leg i goes back along, point for point (a there and back: Liozna to Mohilev and home
    the same way), or None"""
    t = JL[i].get('trip', i)
    pts = lambda L: np.array([p[:2] for p in path if L['d0'] - 1e-6 <= p[2] <= L['d1'] + 1e-6])
    a = pts(legs[i])
    if len(a) < 2: return None
    for j in range(i - 1, -1, -1):
        if JL[j].get('trip', j) != t or JL[j].get('col') != JL[i].get('col') or legs[j]['mode'] != legs[i]['mode']: continue
        b = pts(legs[j])
        if len(b) < 2 or abs((legs[j]['d1'] - legs[j]['d0']) - (legs[i]['d1'] - legs[i]['d0'])) > 2: continue
        if np.hypot(*(a[0] - b[-1])) > 1.5 or np.hypot(*(a[-1] - b[0])) > 1.5: continue
        if max(np.min(np.hypot(*(b - q).T)) for q in a) <= 1.5: return j
    return None

def carry_from(J, px):
    """'carry': {'clip': NAME, 'trip': TRIP, 'hold': s, 'fade': s}: the clip before this one in the film ends with the line of
    its last trip and its man's dot still drawn. This clip opens on that same picture, so its first frame takes them over
    (from out/NAME_clip.json, moved onto this canvas through degrees) and lets them go after 'hold', over 'fade' seconds, as a
    trip's line goes in a clip with 'route_fade' (the film is one film: alter_rebbe into mit, the owner)"""
    cr = J.get('carry')
    if not cr: return None
    P = json.load(open(f"out/{cr['clip']}_clip.json"))
    S0 = {s['name']: s for s in json.load(open('frames.json'))}[P['canvas']]
    T0 = Transformer.from_crs(S0['proj'], 'EPSG:4326', always_xy=True); F0 = Transformer.from_crs('EPSG:4326', S0['proj'], always_xy=True)
    xc0, yc0 = F0.transform(*S0['center']); k0 = S0['k'] / 1000
    mv = lambda x, y: px(*T0.transform((x - S0['W'] / 2) / k0 + xc0, yc0 - (y - S0['H'] / 2) / k0))
    D, segs = P['pathd'], []
    for L in P['legs']:
        # (none if that clip lets its last trip's line go too, 'fade_last': tzemach_tzedek ends with no line on the map)
        # ('trip' may be a list: paris ends with its flight's line and its ship's line both on the picture, and nesius took over
        #  only the ship's, the flight's going in the join's blend)
        if str(L['trip']) not in [str(t_) for t_ in (cr.get('trip') if isinstance(cr.get('trip'), list) else [cr.get('trip')])] or P.get('fade_last'): continue
        pts = [mv(*p) for p, d in zip(P['path'], D) if L['d0'] - 1e-6 <= d <= L['d1'] + 1e-6]
        # (with the leg's way of going: a sea or air leg stays dashed, as it is on that clip's last picture; 6c's ship into New
        #  York came over solid into 6d)
        if len(pts) > 1: segs.append({'pts': [[round(a, 1), round(b, 1)] for a, b in pts], 'col': L.get('col'), 'mode': L.get('mode')})
    # (his dot where that clip leaves it, in the colour it is drawn in there: a leg's own colour only while under way along it, as
    #  journey.html draws it; alter_rebbe's grey dot is red again once at Haditch, and mitteler_rebbe opened with it grey, Dec 15)
    de = P['frames']['dist'][-1]
    if not D: end = [round(v, 1) for v in mv(*P['home'])]   # (that clip had no journey of his, nesius: his dot where he lives)
    else:
        k = min(max(1, int(np.searchsorted(D, de))), len(D) - 1)
        u = 0.0 if D[k] <= D[k - 1] else min(1.0, max(0.0, (de - D[k - 1]) / (D[k] - D[k - 1])))
        end = [round(v, 1) for v in mv(*[(1 - u) * a + u * b for a, b in zip(P['path'][k - 1][:2], P['path'][k][:2])])] if len(D) > 1 else [round(v, 1) for v in mv(*P['path'][0][:2])]
    cl = next((L for L in P['legs'] if de > L['d0'] + 1e-6 and de <= L['d1'] + 1e-6), None)
    a = J['legs'][0]['a'] if J['legs'] else J['hq'][0][1]   # (a clip with no journey of his own, nesius: where he lives)
    # (and where that clip's camera ended, so this one's first frame is its last picture; and where its region names stood then,
    #  each at the end of its last glide, so they start from there)
    c0 = P['frames']['cam'][-1]; cam = mv(c0[0], c0[1]) + [math.log(c0[2])]
    # (that clip on another map, of another projection or scale: rr1930, in Mercator, after frierdiker_rebbe on w1813. The zoom
    #  that gives the same kilometres to the pixel of the picture where the camera looks; both are turned north up there)
    if P['canvas'] != J['canvas']:
        p0_, p1_ = mv(c0[0], c0[1]), mv(c0[0] + 10, c0[1]); cam = list(p0_) + [math.log(c0[2] * 10 / math.hypot(p1_[0] - p0_[0], p1_[1] - p0_[1]))]
    spots = {}
    for q in P.get('labels_add', []):
        x_, y_ = q['x'], q['y']
        for m_ in q.get('moves', []): x_, y_ = m_[1], m_[2]
        spots[q['name']] = [round(v, 1) for v in mv(x_, y_)]
    # (the names on its last picture, from lastnames.js: on this clip's first frame only these are named)
    nf = f"out/{cr['clip']}_lastnames.json"
    if not os.path.exists(nf): sys.exit(f'carry: {nf} missing (CLIP={cr["clip"]} node lastnames.js)')
    return {'segs': segs, 'dot': end, 'dot_col': cl.get('col') if cl else None, 'hold': cr.get('hold', 0.5), 'fade': cr.get('fade', 1.0), 'pivot': cr.get('pivot', False), 'first': J.get('labels', {}).get(a, a),
            'cam': cam, 'spots': spots, 'names': json.load(open(nf)),
            # (names that come onto the map with the join itself, 'add': a country that is formed on the day the clip starts (GERMANY,
            #  3 Oct 1990): drawn from the first frame, so they come in in the join's blend as the old name there goes)
            'add': cr.get('add', []),
            # (and the side each of those names stood on there, from the same run of lastnames.js: kept at the join)
            # (but not for a name this clip sets apart ('carry_sides_drop'): New York in world, whose name left of its dot stood cut
            #  off at the left edge of the Atlantic view ("w York"), and over the United States in the whole world's: it changes
            #  side in the join's blend instead, Dec 23)
            'sides': {k_: v_ for k_, v_ in json.load(open(sf_)).items() if k_ not in J.get('carry_sides_drop', [])} if os.path.exists(sf_ := f"out/{cr['clip']}_lastsides.json") else None}

# the sizes of the names (the owner, Dec 15: "Big needs to be for towns that were actually important to chabad at the time"; and
# "maybe smth between regular and bold for example Lubavitch where the alter Rebbe was sent as a child ... or maybe Peterburg also
# or Liozna post 1801"). Four sizes:
#   capital  the Chabad capital of the time ('hq': [(from, name)], each until the next), biggest
#   bold     a town that matters to Chabad at the time (the Maggid's Mezritch while he leads from it; a Rebbe's ohel)
#   mid      a town with a real place in the story, though no centre of Chabad then: where a Rebbe grew up or learned, was held,
#            a capital before or after its time (Lubavitch before 1813, Peterburg, Liozna after 1801), the same weight as bold, smaller
#   regular  every other town, his stops on the way and where he only passed ('small', and the map's own towns)
# 'tiers': {name: tier, or [(from, tier), ...]} for his stops ('bold' if not given, 'regular' through 'small'); a stop's size
# moves smoothly between capital, bold and mid on its dates (journey.html), as the capital changes hands
TIERK = {'bold': 1.0, 'mid': 0.82, 'capital': 1.3}
def push_data(J):
    """the clip's 'push' (the owner, Dec 15: the partitions not an instant change but "a push into it. And then the annexation",
    and "an immediate annexation so there's no occupation"): each change on these days is drawn as its new holder's colour
    sweeping in from the border it had with the piece, the border line moving with it, and no occupation look. For each piece
    of land changing hands that day: 'edge', the stretch of its outline along its new holder's land before the change (lines,
    map px), which the colour grows out from, and 'r', how far it has to grow to cover the piece. A piece touching nothing of
    its new holder grows from the nearest point of it. 'mode': 'after' sweeps over the PUSH_S seconds from the day,
    'before' over those before it (ending on the day); 'n' frames"""
    if not J.get('push'): return None
    from shapely.geometry import Polygon, MultiLineString
    import shapely; from shapely.ops import unary_union, linemerge, nearest_points
    CV = json.load(open(f"out/{J['canvas']}.json")); EV = CV.get('events') or []
    poly = lambda P_: unary_union([Polygon(r[0], r[1:]).buffer(0) for r in P_ if len(r[0]) >= 3])
    G = {}
    for fl in CV['fills']: G[fl['n']] = unary_union([G.get(fl['n'], Polygon()), poly(fl['p'])])
    days = {d: m for d, m in J['push']}; n = int(round(J.get('push_s', 1.5) * FPS)); out = []
    for i, e in enumerate(EV):
        P = poly(e['p']); A = G.get(e['to'], Polygon())
        if e['d'] in days and not P.is_empty:
            ls = []
            for q in getattr(P, 'geoms', [P]):      # (each part of the piece from its own stretch, or nearest point)
                ed = q.boundary.intersection(A.buffer(1.5))
                lq = [g for g in getattr(ed, 'geoms', [ed]) if g.geom_type in ('LineString', 'LinearRing') and g.length > 0.5]
                if lq:
                    m_ = linemerge(MultiLineString([list(g.coords) for g in lq]))
                    lq = [g.simplify(0.3) for g in getattr(m_, 'geoms', [m_])]
                else:
                    a_, b_ = nearest_points(q, A); lq = [LineString([(a_.x, a_.y), (a_.x + 0.1, a_.y)])]
                ls += lq
            E = MultiLineString([list(g.coords) for g in ls])
            r = shapely.hausdorff_distance(P.boundary, E, densify=0.05) * 1.02 + 2
            out.append({'i': i, 'd': e['d'], 'mode': days[e['d']], 'n': n, 'r': round(r, 1),
                        'edge': [[[round(x, 1), round(y, 1)] for x, y in g.coords] for g in ls]})
            print(f"  push {e['d']} {e['from']} -> {e['to']}: edge {sum(g.length for g in ls):.0f} px in {len(ls)} lines, reach {r:.0f} px", file=sys.stderr)
        for k_ in G: G[k_] = G[k_].difference(P)
        G[e['to']] = unary_union([G.get(e['to'], Polygon()), P])
    return out


def tier_sched(J, stops):
    """name -> [[iso, k], ...]: each stop's size against a plain stop's (1.0) from each date on, the first from before the clip"""
    hq = sorted(J.get('hq', [])); tiers = {n: t for n, t in J.get('tiers', {}).items() if n in stops and t != 'chabad'}   # (a stop keeps a stop's size)
    def base(n, d):
        t = tiers.get(n, 'bold')
        if isinstance(t, str): return TIERK[t]
        k = TIERK[t[0][1]]
        for d_, t_ in t:
            if d_ <= d: k = TIERK[t_]
        return k
    def cap(n, d): return max([(d_, n_) for d_, n_ in hq if d_ <= d], default=(None, None))[1] == n
    out = {}
    for n in set(n_ for _, n_ in hq if n_ in stops) | set(tiers):
        ds = sorted(set([d_ for d_, _ in hq] + ([d_ for d_, _ in tiers[n]] if isinstance(tiers.get(n), list) else [])))
        sch = [['1000-01-01T00:00', base(n, '0000')]]
        for d in ds:
            k = TIERK['capital'] if cap(n, d) else base(n, d)
            if k != sch[-1][1]: sch.append([d, k])
        if len(sch) > 1 or sch[0][1] != 1.0: out[n] = sch
    return out or None

PALETTE = ['#b9d2ac', '#c9d7ec', '#d3e0ef', '#d6e4d0', '#d8e8d0', '#d9d2e4', '#dccbe8', '#dfe6d4', '#e2d4ea', '#e2dcea', '#e4e4d2',
           '#e6d8c4', '#e6dbe2', '#e6dcef', '#e9e2c4', '#ead8d8', '#ecd6d6', '#ece4d4', '#efd9cf', '#efe0b4', '#efe4d0', '#f0d6c0',
           '#f0dcc4', '#f0e0cc', '#f0e2c4', '#f0e6d2', '#f1d0c2']
def auto_tint(J, canvases):
    """Every country on the map in a colour, and no two that touch in the same one (the owner, Dec 19: "some like France aren't
    even fucking shaded even if the name doesn't have to be there. Countries next to each other like the low countries also
    throughout this video wrongly share colors"). The clip's own colours stay where they work; a country with none, or with its
    neighbour's, gets one of the palette's that none of its neighbours has. A colony keeps its empire's colour (tintOf), and the
    same land under two names (a country and the state before it) is no pair of neighbours: it keeps one colour across eras.
    Returns the clip's 'tint' with what is added or changed."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    T = dict(J.get('tint', {}))
    if J.get('auto_tint') is False: return T
    keep = set(J.get('tint_keep', []))
    # ('tint_same': {country: [names]}: the old map's pieces that are one country by the clip's years, in its colour and no pair
    #  of neighbours: the German states in Germany's from 1871, the Italian ones in Italy's)
    grp = {}
    for k_, ms_ in (J.get('tint_same') or {}).items():
        grp[k_] = k_
        for m_ in ms_: grp[m_] = k_
        if T.get(k_):
            for m_ in ms_: T[m_] = T[k_]
    keep |= set(grp)
    def tint(n):
        if n in T: return T[n]
        if n and '|' in n: return tint(n.split('|')[0])
        return None
    root = lambda n: n.split('|')[0]
    added, changed = [], []
    for cv in canvases:
        if not os.path.exists(f'out/{cv}.json'): continue
        CV = json.load(open(f'out/{cv}.json')); sh = {}
        for f in CV.get('fills', []) or []:
            if f.get('n'): sh.setdefault(f['n'], []).extend(f['p'])
        for e in CV.get('events', []) or []:
            if e.get('to'): sh.setdefault(e['to'], []).extend(e['p'])
        G = {}
        for n, P in sh.items():
            ps = []
            for poly in P:
                try:
                    q = Polygon(poly[0], poly[1:]).buffer(0)
                    if q.area > 1: ps.append(q)
                except Exception: pass
            if ps: G[n] = unary_union(ps).simplify(1.0)
        names = sorted(G, key=lambda n: -G[n].area)
        nb = {n: set() for n in names}
        for i, a in enumerate(names):
            ga = G[a].buffer(2.5)
            for b in names[i + 1:]:
                if root(a) == root(b) or (a in grp and grp.get(b) == grp[a]) or not ga.intersects(G[b]): continue
                ov = G[a].intersection(G[b]).area
                if ov > 0.2 * min(G[a].area, G[b].area): continue        # (the same land under two names: one country across eras)
                nb[a].add(b); nb[b].add(a)
        use = {}
        for n in names:
            c = tint(n)
            if c: use[c] = use.get(c, 0) + 1
        for n in names:                                            # (biggest first: the small one gives way)
            c = tint(n); taken = {tint(m) for m in nb[n] if tint(m)}
            if '|' in n and tint(root(n)): continue               # (a colony: its empire's colour)
            if c and (c not in taken or n in keep): continue
            free = [p for p in PALETTE if p not in taken] or PALETTE
            c2 = min(free, key=lambda p: (use.get(p, 0), PALETTE.index(p)))
            (changed if c else added).append(f'{n} {c or "-"}->{c2}'); T[n] = c2; use[c2] = use.get(c2, 0) + 1
    if added or changed: print(f'  colours: {len(added)} added, {len(changed)} changed (neighbours alike): ' + '; '.join(changed[:12]), file=sys.stderr)
    return T

def dots_of(J, px, fidx, NF):
    D = json.load(open(J['dots']))['dots']; out = []
    for lo, la, d, sure in D:
        f = fidx(d + 'T12:00')
        if f >= NF: continue
        x, y = px(lo, la); out.append([round(float(x), 1), round(float(y), 1), int(f)])
    out.sort(key=lambda q: q[2]); print(f'  dots: {len(out)}, {sum(q[2] == 0 for q in out)} there from the start', file=sys.stderr)
    return out

def build(J):
    S = {s['name']: s for s in json.load(open('frames.json'))}[J['canvas']]; W, H = S['W'], S['H']
    # (the height the camera may use: the map's own, or less for a piece made before the map grew (extend_south.py: w1813 400 px
    #  taller for Nikolaev, Dec 16; mitteler_rebbe, tzemach_tzedek and maharash keep the old 2656 so they stay as rendered))
    HC = J.get('clamp_h', H)
    T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
    I = Transformer.from_crs(S['proj'], 'EPSG:4326', always_xy=True)
    def lonlat(x, y): return I.transform((x - W / 2) / k + xc, yc - (y - H / 2) / k)
    def px(lon, lat): x, y = T.transform(lon, lat); return [W / 2 + (x - xc) * k, H / 2 - (y - yc) * k]
    # (roads join at his stops, and at the towns he only passes ('hubs': [(lon, lat)]): the 1820s atlas's roads stop some km out of
    # a town, so a town that is not a hub joins nothing; tzemach_tzedek's way to Peterburg by Vitebsk, not a stop, went from the
    # stand-in road's end in Vitebsk back through Lubavitch and round by Orsha to reach the road north)
    P = J['places']; HUBS[:] = [tuple(v) for v in P.values()] + [tuple(h) for h in J.get('hubs', [])]
    nets = {m: Net(files, box=J['box'], **J.get('net_opts', {}).get(m, {})) for m, files in J['networks'].items()}   # 'net_opts': roads.py Net's ends_km, true_ends per network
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
        # ('stay': no journey, his dot at one place the whole clip: the Rebbe Maharash, who in his years as Rebbe makes no journey
        #  the film shows; a leg of no length, so the clock, the camera and the join work as for any clip)
        if L['mode'] == 'stay':
            xy = [px(*P[L['a']])]; LXY.append(xy); d0 = 0.0 if not path else path[-1][2]
            if not path: path.append([xy[0][0], xy[0][1], 0.0])
            legs.append({'d0': d0, 'd1': path[-1][2], 'mode': 'stay', 'dep': L['dep'], 'arr': L['arr'], 'a': L['a'], 'b': L['b'], 'paced': False,
                         'ride': None, 'ease': False, 'box': [xy[0][0], xy[0][1], xy[0][0], xy[0][1]], 'km': 0.0})
            continue
        if L['mode'] in nets and not L.get('lane'):
            for a, b in zip(seq, seq[1:]):
                A, B = (P[a] if isinstance(a, str) else a), (P[b] if isinstance(b, str) else b)
                r, da, db = nets[L['mode']].route(tuple(A), tuple(B))
                # 'road_max' (mit): where the old atlas has no road between two towns, or only a long way round (over road_max
                # times the straight distance: it has no road out of Lubavitch to Vitebsk, so that trip went round by Orsha),
                # a plain line, as for a road not known
                # (the old atlas's roads stop at a town's edge, often some km out, and the network joins each such end to the
                # town's centre with a straight line; that line goes to the point on the road that makes the shortest way, not to
                # wherever the atlas line stops: the 1801 ride ran into Vitebsk and 10 km out west, through its name, to where the
                # road on to Liadi happens to begin, then back)
                if r is not None:
                    def _tidy(r):
                        k = 1
                        while k < len(r) - 1 and hav(r[0], r[k]) < 0.05: k += 1
                        if hav(r[0], r[k]) < 2.0: return r
                        cum = np.r_[0.0, np.cumsum([hav(p, q) for p, q in zip(r, r[1:])])]
                        best = min(((hav(r[0], r[j]) + cum[-1] - cum[j], j) for j in range(k, len(r)) if cum[j] < 30 and hav(r[0], r[j]) < 15), default=(0, k))[1]
                        return [r[0]] + r[best:]
                    r0 = sum(hav(p, q) for p, q in zip(r, r[1:])); r = _tidy(r); r = _tidy(r[::-1])[::-1]
                    r1 = sum(hav(p, q) for p, q in zip(r, r[1:]))
                    if r1 < r0 - 3: print(f'  town link {a} -> {b}: {r0 - r1:.0f} km shorter')
                if r is not None and os.environ.get('ROADDBG'): print(f'  road {a} -> {b}: {sum(hav(p, q) for p, q in zip(r, r[1:])) / max(hav(A, B), 1e-9):.2f} x straight')
                if J.get('road_max') and (r is None or sum(hav(p, q) for p, q in zip(r, r[1:])) > J['road_max'] * hav(A, B)):
                    print(f'  plain line {a} -> {b} ({"no road" if r is None else "the road is a long way round"})'); r = [list(A), list(B)]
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
                     'paced': L.get('paced', False), 'ride': L.get('ride'), 'ease': L.get('ease', False),   # (it was dropped here, so a 'paced' leg still stopped the clock: Dec 13)
                     'box': [min(p[0] for p in xy), min(p[1] for p in xy), max(p[0] for p in xy), max(p[1] for p in xy)],
                     'km': sum(hav(p, q) for p, q in zip(pts, pts[1:]))})
    # ---- the clock
    holds = {D(h[0]): h[1] for h in J.get('holds', [])}
    def mono(kf):                                       # monotone cubic (Fritsch-Carlson) through the keyframes, as in the 1812 clip
        KT = np.array([a for a, b in kf]); KD = np.array([(b - D(J['start'])).total_seconds() for a, b in kf])
        if J.get('clock_smooth'):
            # (the war clips) the clock's speed, not its dates, made smooth: straight lines between the keyframes, then the speed
            # (days per second) averaged over a window of clock_smooth seconds (a raised cosine). The cubic overshoots where the
            # speed changes: after a pause it ran 30% fast for half a second, and before a speed-up it slowed to a third first,
            # so a front surged and stalled (the owner, Dec 13: "a lot of those stupid jumps"). Averaging never overshoots: the
            # speed always lies between the speeds either side. The dates at the keyframes move by an hour or two at most.
            KT = np.maximum.accumulate(KT + np.arange(len(KT)) * 1e-9); NF = int(math.ceil(KT[-1] * FPS)) + 1; ts = np.arange(NF) / FPS
            sub = 8; tf = np.arange(NF * sub) / (FPS * sub); df = np.interp(tf, KT, KD); rate = np.diff(df, prepend=df[0])
            n_ = max(3, int(J['clock_smooth'] * FPS * sub) | 1); ker = 0.5 - 0.5 * np.cos(2 * np.pi * (np.arange(n_) + 0.5) / n_); ker /= ker.sum()
            rs = np.convolve(np.pad(rate, n_ // 2, mode='edge'), ker, 'valid')[:len(rate)]
            sm = df[0] + np.cumsum(rs) - rs[0]
            return NF, ts, sm[::sub][:NF]
        n = len(KT); dl = np.diff(KD) / np.maximum(np.diff(KT), 1e-9)
        m = np.r_[dl[0], [0 if dl[i - 1] * dl[i] <= 0 else (dl[i - 1] + dl[i]) / 2 for i in range(1, n - 1)], dl[-1]]
        for i in range(n - 1):
            if dl[i] == 0: m[i] = m[i + 1] = 0; continue
            a_, b_ = m[i] / dl[i], m[i + 1] / dl[i]; h_ = a_ * a_ + b_ * b_
            if h_ > 9: tt = 3 / math.sqrt(h_); m[i], m[i + 1] = tt * a_ * dl[i], tt * b_ * dl[i]
        NF = int(math.ceil(KT[-1] * FPS)) + 1; ts = np.arange(NF) / FPS; sec = np.empty(NF)
        for f, tq in enumerate(ts):
            i = min(max(int(np.searchsorted(KT, tq, side='right')) - 1, 0), n - 2); h_ = KT[i + 1] - KT[i]; u = (tq - KT[i]) / h_
            sec[f] = (2 * u**3 - 3 * u**2 + 1) * KD[i] + (u**3 - 2 * u**2 + u) * h_ * m[i] + (-2 * u**3 + 3 * u**2) * KD[i + 1] + (u**3 - u**2) * h_ * m[i + 1]
        return NF, ts, sec
    def stay_time(days, through=False):
        a_, b_ = J.get('through_stay', (0.1, 0.08)) if through else J.get('stay', (0.3, 0.38)); return a_ + b_ * math.log1p(days)

    def clock_old():                                    # leg times from the real length (the America clip)
        kf = [(0.0, D(J['start']))]; t = 0.0; done = set()
        def add(dt, date): nonlocal t; t += dt; kf.append((t, date))
        def hold_at(date):
            for hd, s in holds.items():
                if abs((hd - date).total_seconds()) < 1 and hd not in done: done.add(hd); add(s, date + datetime.timedelta(minutes=60))
        hold_at(D(J['start'])); prev_arr = D(J['start'])
        for i, L in enumerate(legs):
            dep, arr = D(L['dep']), D(L['arr'])
            if dep > prev_arr:
                tot = stay_time((dep - prev_arr).total_seconds() / 86400)
                mids = sorted(hd for hd in holds if prev_arr < hd < dep and hd not in done); last = prev_arr
                for hd in mids:
                    add(tot * (hd - last).total_seconds() / (dep - prev_arr).total_seconds(), hd); hold_at(hd); last = hd + datetime.timedelta(minutes=60)
                add(tot * max(0.0, (dep - last).total_seconds()) / (dep - prev_arr).total_seconds() if mids else tot, dep)
            hold_at(dep)
            if J.get('legdur'): c_, fl_, cap_ = J['legdur']; add(min(cap_, max(fl_, c_ * max(L['km'], 1) ** 0.3)), arr)
            else: add(J.get('leg', (0.75, 1.5))[0] + J.get('leg', (0.75, 1.5))[1] * (L['km'] / 1500) ** 0.6, arr)
            prev_arr = arr; hold_at(arr)
        # (half an hour on from the last arrival, or from where a hold there left the clock: a hold moves it on an hour, and the
        # end set back to half an hour after the arrival ran the clock backwards for the last seconds: pa1947, Dec 14 check)
        add(J.get('tail', 2.5), max(prev_arr, kf[-1][1]) + datetime.timedelta(minutes=30))
        NF, ts, sec = mono(kf); dates = [D(J['start']) + datetime.timedelta(seconds=float(s)) for s in sec]
        def dist_at(dt):
            dd = 0.0
            for L in legs:
                dep, arr = D(L['dep']), D(L['arr'])
                if dt < dep: return dd
                if dt <= arr: u = (dt - dep).total_seconds() / max(1, (arr - dep).total_seconds()); u = u * u * (3 - 2 * u); return L['d0'] + (L['d1'] - L['d0']) * u
                dd = L['d1']
            return dd
        return kf, NF, sec, dates, [dist_at(x) for x in dates]

    # the head moves at one steady speed ON SCREEN (J['speed'] px/s), easing in and out only where he really stops; places in
    # J['through'] he goes straight through (no stop, no slowing). zs(d): the zoom when the head was at d (from the last pass).
    through = set(J.get('through', []))
    runs = []
    for i in range(len(legs)):
        if legs[i]['mode'] == 'stay': continue              # (no trip: the clock only runs through the spans and holds)
        if i and legs[i]['a'] in through and runs: runs[-1].append(i)
        else: runs.append([i])
    pd_ = np.array([p[2] for p in path])
    KS = np.array([float(Lj.get('stretch', 1.0)) for Lj in J['legs']]); LD0 = np.array([L['d0'] for L in legs])
    def kstretch(d): return KS[np.clip(np.searchsorted(LD0, d, side='right') - 1, 0, len(legs) - 1)]
    def flow(cam):                                      # how fast the map itself slides on screen (px/s), at a grid of screen points
        cam = np.array(cam); G = np.array([[x, y] for x in (200, 960, 1720) for y in (150, 540, 930)], float) - [SW / 2, SH / 2]
        out = np.zeros(len(cam))
        for f in range(1, len(cam)):
            (ax, ay, az, ar), (bx, by, bz, br) = cam[f - 1], cam[f]
            c, s_ = math.cos(-ar), math.sin(-ar); w = np.stack([c * G[:, 0] - s_ * G[:, 1], s_ * G[:, 0] + c * G[:, 1]], 1) / az + [ax, ay]
            v = (w - [bx, by]) * bz; c, s_ = math.cos(br), math.sin(br); sc = np.stack([c * v[:, 0] - s_ * v[:, 1], s_ * v[:, 0] + c * v[:, 1]], 1)
            out[f] = np.hypot(*(sc - G).T).max() * FPS
        return np.convolve(out, np.ones(9) / 9, 'same')
    def clock_screen(zs):
        V, R0, FL = J['speed'], J.get('ramp', 0.6), J.get('run_floor', 1.5)
        kf = [(0.0, D(J['start']))]; t = 0.0; done = set(); motion = []
        def add(dt, date): nonlocal t; t += dt; kf.append((t, date))
        def hold_at(date):
            for hd, s in holds.items():
                if abs((hd - date).total_seconds()) < 1 and hd not in done: done.add(hd); add(s, date + datetime.timedelta(minutes=60))
        hold_at(D(J['start'])); prev_arr = D(J['start'])
        # a leg given its own seconds on screen inside a longer trip ('secs': the ocean crossings, which at the plain pace took 20
        # to 30 s; the owner, Dec 14: "way too long", "I literally had to skip ahead"): its stretch set so that, at the trip's
        # one speed, it takes that long, whatever the zoom over it; the rest of the trip as before
        for i_, Lj in enumerate(J['legs']):
            if Lj.get('secs'):
                dd = pd_[(pd_ >= legs[i_]['d0'] - 1e-6) & (pd_ <= legs[i_]['d1'] + 1e-6)]; zz = zs(dd)
                KS[i_] = V * float(Lj['secs']) / max(1e-6, float(np.sum(np.diff(dd) * (zz[1:] + zz[:-1]) / 2)))
        SP = [(D(a_), D(b_), sec_) for a_, b_, sec_ in J.get('spans', [])]
        def stay(a, b):
            # a stay, cut at its pauses ('holds' inside it) and at stretches of the story shown at a set pace ('spans': from, to,
            # seconds, e.g. the weeks of an invasion); the rest of the stay is quick (stay_time of its remaining days)
            cuts = {a, b} | {h for h in holds if a < h < b and h not in done}
            for s0, s1, _ in SP:
                for c_ in (s0, s1):
                    if a < c_ < b: cuts.add(c_)
            cuts = sorted(cuts); span = lambda p, q: next((x for x in SP if x[0] <= p and q <= x[1]), None)
            plain = sum((q - p).total_seconds() for p, q in zip(cuts, cuts[1:]) if not span(p, q)) / 86400
            tp = stay_time(plain) if plain > 0 else 0
            for p, q in zip(cuts, cuts[1:]):
                sp = span(p, q); last = kf[-1][1]
                if q <= last: continue
                if sp: add(sp[2] * (q - max(p, last)).total_seconds() / (sp[1] - sp[0]).total_seconds(), q)
                else: add(max(0.05, tp * (q - max(p, last)).total_seconds() / 86400 / plain), q)
                if q != b: hold_at(q)
        for run in runs:
            L0, L1 = legs[run[0]], legs[run[-1]]; dep = D(L0['dep'])
            if dep > prev_arr: stay(prev_arr, dep)
            hold_at(dep)
            # screen length of the run: the canvas length weighted by the zoom at each point
            sel = (pd_ >= L0['d0'] - 1e-6) & (pd_ <= L1['d1'] + 1e-6); ds = pd_[sel]
            zz = zs(ds) * kstretch(ds); sig = np.r_[0, np.cumsum(np.diff(ds) * (zz[1:] + zz[:-1]) / 2)]; Ls = sig[-1]
            T = max(FL, Ls / V + R0)
            # a leg marked 'paced' inside a span ('spans') takes the span's own pace, so the clock (and a front) never stops for it
            # (the leg may cross from one piece of a span to the next: each piece's own pace for its part of the leg)
            arr_ = D(L1['arr']); ov = [(x, (min(arr_, x[1]) - max(dep, x[0])).total_seconds()) for x in SP] if L0.get('paced') else []
            ov = [(x, o) for x, o in ov if o > 0]
            if ov and sum(o for x, o in ov) >= (arr_ - dep).total_seconds() - 1:
                T = sum(x[2] * o / (x[1] - x[0]).total_seconds() for x, o in ov)
            # a leg given its own time on screen ('ride': seconds): long enough to watch him go, and the clock only slows for it,
            # never stops (fr1940: at the span's pace the ride to Vichy was gone in a fifth of a second: the owner, Dec 13)
            if L0.get('ride'): T = float(L0['ride'])
            r = min(R0, T / 2) if not L0.get('ride') or L0.get('ease') else min(0.15, T / 4)   # (a 'ride' at an even pace, so the clock under it is even; with 'ease', easing in and out like any other trip)
            tau = np.linspace(0, T, max(2, int(T * FPS * 4))); vel = np.minimum(1, np.minimum(tau / r, (T - tau) / r)); vel = vel * vel * (3 - 2 * vel)
            pos = np.r_[0, np.cumsum((vel[1:] + vel[:-1]) / 2 * np.diff(tau))]; pos = pos / pos[-1] * Ls      # screen arc-length done by tau
            t0 = t; motion.append((t0, T, tau, pos, sig, ds))
            # the dates: dep at the start, each junction's arrival and next departure around the moment the head passes it
            kf.append((t0 + 1e-3, dep)) if kf[-1][0] < t0 else None
            for j0, j1 in zip(run, run[1:]):
                tj = t0 + float(np.interp(np.interp(legs[j0]['d1'], ds, sig), pos, tau)); dl_ = min(0.2, (tj - kf[-1][0]) * 0.4)
                kf.append((tj - dl_, D(legs[j0]['arr']))); kf.append((tj + dl_, D(legs[j1]['dep'])))
            # the date follows him: keyframes every 0.4 s by where he is (each leg's hours spread evenly over its length), so
            # the date does not race ahead at the start of a trip after a stay and then crawl
            jt = [kf_[0] for kf_ in kf if kf_[0] > t0]
            for tq in np.arange(t0 + 0.4, t0 + T - 0.3, 0.4):
                if any(abs(tq - x) < 0.3 for x in jt): continue
                dq = float(np.interp(np.interp(tq - t0, tau, pos), sig, ds)); Lq = next((legs[j] for j in run if legs[j]['d0'] - 1e-6 <= dq <= legs[j]['d1'] + 1e-6), legs[run[-1]])
                uq = (dq - Lq['d0']) / max(1e-6, Lq['d1'] - Lq['d0']); kf.append((float(tq), D(Lq['dep']) + (D(Lq['arr']) - D(Lq['dep'])) * uq))
            kf.sort(key=lambda e: e[0])
            for i_ in range(1, len(kf)):                # never backwards
                if kf[i_][1] < kf[i_ - 1][1]: kf[i_] = (kf[i_][0], kf[i_ - 1][1])
            t = t0 + T; kf.append((t, D(L1['arr']))); prev_arr = D(L1['arr']); hold_at(prev_arr)
        # ('end': the clip goes on past his last arrival to that date, as a stay, with its holds and spans: the Mitteler Rebbe's
        #  weeks in Niezhin to Tes Kislev, with no journey after it)
        if J.get('end') and D(J['end']) > prev_arr: stay(prev_arr, D(J['end'])); hold_at(D(J['end'])); prev_arr = D(J['end'])
        # (half an hour on from the last arrival, or from where a hold there left the clock: a hold moves it on an hour, and the
        # end set back to half an hour after the arrival ran the clock backwards for the last seconds: pa1947, Dec 14 check)
        add(J.get('tail', 2.5), max(prev_arr, kf[-1][1]) + datetime.timedelta(minutes=30))
        NF, ts, sec = mono(kf); dates = [D(J['start']) + datetime.timedelta(seconds=float(s)) for s in sec]
        dist = np.empty(NF); cur = legs[0]['d0'] if legs else 0.0; mi = 0
        for f, tq in enumerate(ts):
            while mi < len(motion) and tq > motion[mi][0] + motion[mi][1]: cur = motion[mi][5][-1]; mi += 1
            if mi < len(motion) and tq >= motion[mi][0]:
                t0, T, tau, pos, sig, ds = motion[mi]; dist[f] = np.interp(np.interp(tq - t0, tau, pos), sig, ds)
            else: dist[f] = cur
        return kf, NF, sec, dates, list(dist)

    # ---- camera: a few set views (boxes in lon/lat), each from a date on, glided between; or, without views, leg by leg
    # sharper maps of parts of the main map (same projection): main px = x0 + s * layer px; each fades in over its zoom range
    LAYERS = []
    for name, z0 in J.get('layers', [(J['detail'], J.get('detail_zoom', (1.6, 3.2)))] if J.get('detail') else []):
        Sd = {s_['name']: s_ for s_ in json.load(open('frames.json'))}[name]; xcd, ycd = T.transform(*Sd['center']); kd = Sd['k'] / 1000; sc = k / kd
        x0 = W / 2 + (xcd - xc) * k - Sd['W'] / 2 * sc; y0 = H / 2 - (ycd - yc) * k - Sd['H'] / 2 * sc
        LAYERS.append({'canvas': name, 's': sc, 'x0': x0, 'y0': y0, 'z0': list(z0), 'ext': [x0, y0, x0 + Sd['W'] * sc, y0 + Sd['H'] * sc], 'kz': Sd['k'] / S['k']})
        # a map reprojected from another (main1929/warp_canvas.py) is not a rectangle: its own outline, out/NAME_feather.png
        # (alpha, a quarter of its size, full only 8% of the width in from the edge), says where it really covers
        if os.path.exists(f'out/{name}_feather.png'):
            from PIL import Image
            LAYERS[-1]['fea'] = np.asarray(Image.open(f'out/{name}_feather.png'))[:, :, 3] / 255.0
    # ('dry': [(layer, margin in its px, (lon0, lat0, lon1, lat1))]: a road along a shore that the map's coarse outline of the
    #  water puts in the lake (Natural Earth's Kinneret, 23 points, and its generalized road beside it, Tzfas to Teveria: the
    #  owner, Dec 18, "I'm pretty sure there's no roads in lakes"): the route's points in that box, on journeys by land, each
    #  moved to the nearest spot that far from the water on that layer's map)
    for cv, mg, bx in J.get('dry', []):
        from PIL import Image
        from scipy import ndimage
        L = next(L_ for L_ in LAYERS if L_['canvas'] == cv)
        (ax, ay), (bx_, by_) = px(bx[0], bx[3]), px(bx[2], bx[1])
        c0, r0 = max(0, int((ax - L['x0']) / L['s']) - 4 * mg), max(0, int((ay - L['y0']) / L['s']) - 4 * mg)
        c1, r1 = int((bx_ - L['x0']) / L['s']) + 4 * mg, int((by_ - L['y0']) / L['s']) + 4 * mg
        wet = np.asarray(Image.open(f'out/{cv}_water.png'))[r0:r1, c0:c1] > 128
        near = ndimage.distance_transform_edt(~wet) < mg
        _, (iy, ix) = ndimage.distance_transform_edt(near, return_indices=True)
        sea = [(Lg['d0'], Lg['d1']) for Lg in legs if Lg['mode'] in ('ship', 'sea', 'air')]
        n_ = 0
        for p in path:
            if not (ax <= p[0] <= bx_ and ay <= p[1] <= by_) or any(a_ <= p[2] <= b_ for a_, b_ in sea): continue
            i, j = int(round((p[1] - L['y0']) / L['s'])) - r0, int(round((p[0] - L['x0']) / L['s'])) - c0
            if near[i, j]: p[0], p[1] = L['x0'] + L['s'] * (c0 + ix[i, j]), L['y0'] + L['s'] * (r0 + iy[i, j]); n_ += 1
        print(f'dry {cv}: {n_} route points moved out of the water')
    def zcap(x, y):                                     # never closer than the sharpest map under the camera can show crisply
        z = J.get('sharp', 99)
        for L in LAYERS:
            e = L['ext']; mx, my = (e[2] - e[0]) * 0.12, (e[3] - e[1]) * 0.12
            if 'fea' in L:                              # well inside its outline: the full part, and 4% of the width further in
                A = L['fea']; h, w = A.shape; u, v = (x - e[0]) / (e[2] - e[0]) * w, (y - e[1]) / (e[3] - e[1]) * h; d = 0.04 * w
                ok = all(0 <= u + du < w and 0 <= v + dv < h and A[int(v + dv), int(u + du)] >= 0.99 for du, dv in ((0, 0), (-d, 0), (d, 0), (0, -d), (0, d), (-d, -d), (d, -d), (-d, d), (d, d)))
            else: ok = e[0] + mx < x < e[2] - mx and e[1] + my < y < e[3] - my
            if ok: z = max(z, L['kz'] * J.get('sharp', 99))
        return z
    def box_cam(b):
        bw, bh = max(b[2] - b[0], 1), max(b[3] - b[1], 1); fw, fh = J.get('fit', (0.72, 0.62)); z = min(SW * fw / bw, SH * fh / bh)
        z = min(max(z, max(SW / W, SH / HC)), J.get('zmax', 1.5), zcap((b[0] + b[2]) / 2, (b[1] + b[3]) / 2))
        return np.array([(b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + J.get('ydrop', 40) / z, math.log(z)])
    LB = [box_cam(J.get('box_override', {}).get(i, L['box'])) for i, L in enumerate(legs)]
    def trans_dur(a, b):                                # seconds a move from view a to view b needs (smoothstep), to stay under cam_speed
        G = np.array([[x, y] for x in (-760, 0, 760) for y in (-390, 0, 390)], float); us = np.linspace(0, 1, 401)
        c = a[None, :] + us[:, None] * (b - a)[None, :]; z = np.exp(c[:, 2]); F = np.zeros(len(us))
        for i in range(1, len(us)):
            w = c[i - 1, :2] + G / z[i - 1]; F[i] = np.hypot(*((w - c[i, :2]) * z[i] - G).T).max() / (us[i] - us[i - 1])
        s_ = np.linspace(0, 1, 401); uu = s_ * s_ * (3 - 2 * s_); sp = 6 * s_ * (1 - s_)
        return max(J.get('cam_min', 2.2), float((np.interp(uu, us, F) * sp).max()) / J['cam_speed'])
    def camera(NF, sec, dates, dist=None):
        tgt = np.zeros((NF, 3))
        for f, dt in (enumerate(dates) if legs else ()):   # (no journey of his own, nesius: the views alone)
            i = next((j for j, L in enumerate(legs) if dt <= D(L['arr'])), len(legs) - 1)
            L = legs[i]
            if dt >= D(L['dep']): tgt[f] = LB[i]
            else:
                pa = D(legs[i - 1]['arr']) if i else D(J['start']); dep = D(L['dep'])
                f0 = int(np.searchsorted(sec, (pa - D(J['start'])).total_seconds())); f1 = int(np.searchsorted(sec, (dep - D(J['start'])).total_seconds()))
                u = (f - f0) / max(1, f1 - f0); u = u * u * (3 - 2 * u)
                tgt[f] = LB[i - 1] * (1 - u) + LB[i] * u if i else LB[0]
        if J.get('camera'):
            def view(b):
                xs, ys = zip(*[px(lo, la) for lo in (b[0], b[2]) for la in (b[1], b[3])] + [px((b[0] + b[2]) / 2, b[3])])
                cx, cy, lz = box_cam([min(xs), min(ys), max(xs), max(ys)]); r = 0.0
                # (a view may give its zoom outright, as a fifth number: out over open sea, where only the main map is under the
                #  camera and its sharpness cap would hold the camera far out, though there is only water to see (rr1930's
                #  'midatl': the camera closes in mid-ocean, so New York comes onto the picture at the edge, already named))
                if len(b) > 4: lz = math.log(min(b[4], J.get('zmax', 1.5)))
                # kept to what the map can show (as the final camera is below), so a move never starts pinned at the map's edge
                # and then rushes to catch up
                if J.get('north_up'): lo_, la_ = lonlat(cx, cy); a_ = px(lo_, la_); b_ = px(lo_, la_ + 0.05); r = -math.atan2(b_[0] - a_[0], -(b_[1] - a_[1]))
                cr, sr = abs(math.cos(r)), abs(math.sin(r)); z = max(math.exp(lz), (SW * cr + SH * sr) / W, (SW * sr + SH * cr) / HC)
                hx, hy = (SW / 2 * cr + SH / 2 * sr) / z, (SW / 2 * sr + SH / 2 * cr) / z
                return np.array([min(max(cx, hx), W - hx), min(max(cy, hy), HC - hy), math.log(z)])
            VS = [(D(e[0]), view(J['views'][e[1]])) for e in J['camera']]; LEAD = [e[2] if len(e) > 2 else 0.5 for e in J['camera']]
            # (a fourth number lets one move go faster than cam_speed, by that much: a zoom over open sea or desert, where nothing
            #  but the land itself slides by; the legs under way are then held to that move's own limit (camera.lim). rr1930:
            #  into Eretz Yisroel over Egypt and the Sinai, which at the plain limit took 15 s each way (the owner, Dec 14:
            #  "horrendous", "a quick thing from place to place"))
            SPF = [e[3] if len(e) > 3 else 1.0 for e in J['camera']]; camera.lim = np.full(NF, float(J.get('cam_speed') or 0))
            if J.get('cam_speed'):                       # each move between views takes as long as it needs to stay under cam_speed
                ts = np.arange(NF) / FPS; tgt = np.tile(VS[0][1], (NF, 1)).astype(float); pad = int(0.6 * FPS)
                for k in range(1, len(VS)):
                    a, b = VS[k - 1][1], VS[k][1]; tk = ts[min(NF - 1, int(np.searchsorted(sec, (VS[k][0] - D(J['start'])).total_seconds())))]
                    Dk = trans_dur(a, b) / SPF[k]; u = np.clip((ts - tk) / Dk + LEAD[k], 0, 1); tgt += np.outer(u * u * (3 - 2 * u), b - a)
                    if SPF[k] != 1.0:
                        on_ = np.flatnonzero((u > 0) & (u < 1))
                        if len(on_): i0, i1 = max(0, on_[0] - pad), min(NF, on_[-1] + pad + 1); camera.lim[i0:i1] = np.maximum(camera.lim[i0:i1], J['cam_speed'] * SPF[k])
                    if os.environ.get('CAMDBG'): print(f'    view {J["camera"][k][1]:8s} at {tk:6.2f} s, move {Dk:4.1f} s, zoom {math.exp(a[2]):6.2f} -> {math.exp(b[2]):6.2f}', file=sys.stderr)
            else:
                for f, dt in enumerate(dates): tgt[f] = next((c for d, c in reversed(VS) if dt >= d), VS[0][1])
        sig = (J.get('cam_sigma2', 0.3) if J.get('cam_speed') else J.get('cam_sigma', 0.7)) * FPS; kk = np.arange(-int(3 * sig), int(3 * sig) + 1); w = np.exp(-kk**2 / (2 * sig * sig)); w /= w.sum()
        cam = np.stack([np.convolve(np.pad(tgt[:, c], (len(kk) // 2, len(kk) // 2), mode='edge'), w, mode='valid') for c in range(3)], 1)
        # where he is (the moving dot) always well inside the picture: clear of the edges, the date at the top and the caption at
        # the bottom. Where the views alone would leave him near an edge or out of it (the ship running ahead of the camera into
        # New York harbor; out of the picture on the way to New York in pl1939: the owner, Dec 14), the camera is moved over,
        # smoothly, by as much as it takes ('safe': the box he must stay in, as fractions of the picture)
        if dist is not None and len(path):
            PXY = np.array([[p[0], p[1]] for p in path], float); hxy = np.stack([np.interp(dist, pd_, PXY[:, 0]), np.interp(dist, pd_, PXY[:, 1])], 1)
            sx0, sy0, sx1, sy1 = J.get('safe', (0.16, 0.19, 0.84, 0.79)); bx0, bx1, by0, by1 = (sx0 - 0.5) * SW, (sx1 - 0.5) * SW, (sy0 - 0.5) * SH, (sy1 - 0.5) * SH
            # ('safe_at': [(from, to, box)], another box between two dates: mit's home view, where the box's bottom at 0.79 had
            #  the camera dip some 90 px for each trip to Bobruisk or Rogatchov, just under it, and Homel's name, just under the
            #  picture, came up into it as the camera slowly set off)
            if J.get('safe_at'):
                bx0, bx1, by0, by1 = (np.full(NF, v_) for v_ in (bx0, bx1, by0, by1))
                for d0_, d1_, sb_ in J['safe_at']:
                    m_ = np.array([D(d0_) <= dt <= D(d1_) for dt in dates])
                    bx0[m_], by0[m_], bx1[m_], by1[m_] = (sb_[0] - 0.5) * SW, (sb_[1] - 0.5) * SH, (sb_[2] - 0.5) * SW, (sb_[3] - 0.5) * SH
            ks = int(0.6 * FPS); kw = np.exp(-np.arange(-3 * ks, 3 * ks + 1)**2 / (2 * ks * ks)); kw /= kw.sum()
            cr_ = J.get('carry'); u_ = np.clip((np.arange(NF) / FPS - cr_.get('hold', 0.5)) / cr_.get('fade', 1.0), 0, 1) if cr_ else np.ones(NF); wsafe = u_ * u_ * (3 - 2 * u_)
            # ('keep_in': a stop's dot kept inside a box of the picture between two dates, where the camera would otherwise stand
            #  with its name half out at the edge, which would leave the stop unnamed when he gets there: Washington at the left
            #  edge as he lands in New York in rr1930)
            KI = []
            for nm_, d0_, d1_, bx_ in J.get('keep_in', []):
                m_ = np.array([D(d0_) <= dt <= D(d1_) for dt in dates]); q_ = px(*P[nm_]); KI.append((m_, q_, bx_))
            for _ in range(12):
                cx, cy, lz = cam[:, 0], cam[:, 1], cam[:, 2]; r = np.zeros(NF)
                if J.get('north_up'):
                    lo_, la_ = lonlat(cx, cy); a_ = np.array(px(lo_, la_)); b_ = np.array(px(lo_, np.asarray(la_) + 0.05)); r = -np.arctan2(b_[0] - a_[0], -(b_[1] - a_[1]))
                cr, sr = np.abs(np.cos(r)), np.abs(np.sin(r)); z = np.maximum(np.exp(lz), np.maximum((SW * cr + SH * sr) / W, (SW * sr + SH * cr) / HC))
                c_, s_ = np.cos(r), np.sin(r); dx, dy = hxy[:, 0] - cx, hxy[:, 1] - cy; x = z * (c_ * dx - s_ * dy); y = z * (s_ * dx + c_ * dy)
                ex = np.where(x < bx0, bx0 - x, np.where(x > bx1, bx1 - x, 0.0)); ey = np.where(y < by0, by0 - y, np.where(y > by1, by1 - y, 0.0))
                for m_, q_, bx_ in KI:
                    qx = z * (c_ * (q_[0] - cx) - s_ * (q_[1] - cy)); qy = z * (s_ * (q_[0] - cx) + c_ * (q_[1] - cy))
                    a0, a1, b0, b1 = (bx_[0] - 0.5) * SW, (bx_[2] - 0.5) * SW, (bx_[1] - 0.5) * SH, (bx_[3] - 0.5) * SH
                    ex = ex + m_ * np.where(qx < a0, a0 - qx, np.where(qx > a1, a1 - qx, 0.0)); ey = ey + m_ * np.where(qy < b0, b0 - qy, np.where(qy > b1, b1 - qy, 0.0))
                worst = float(max(np.abs(ex).max(), np.abs(ey).max())); fix = np.stack([-(c_ * ex + s_ * ey) / z, -(-s_ * ex + c_ * ey) / z], 1)
                if worst < 2: break
                # (with 'carry', not on the first frames, while his dot is still coming in: the camera stands where the clip
                #  before it left it, so the cut between them does not show)
                for c in range(2): cam[:, c] += 1.3 * np.convolve(np.pad(fix[:, c], (3 * ks, 3 * ks), mode='edge'), kw, mode='valid') * wsafe
        # ('carry': the first frame is the last picture of the clip before, its camera exactly, and this clip's own camera takes
        #  over from it as that clip's line goes)
        if CARRY:
            u_ = np.clip((np.arange(NF) / FPS - CARRY['hold']) / (CARRY['fade'] + 0.6), 0, 1); u_ = (u_ * u_ * (3 - 2 * u_))[:, None]
            c0_ = np.array(CARRY['cam']); bl = c0_[None, :] * (1 - u_) + cam * u_
            # ('pivot': the camera pulls out about the one point of the picture that stays put between the two views, so the map
            #  only spreads from it, and nothing pans across the picture while it is still close in: rr1930, from frierdiker_rebbe's
            #  Riga out to the Baltic. Its centre: from where it has to be at each zoom of the way)
            if CARRY.get('pivot'):
                Z0, Z1, Zu = math.exp(c0_[2]), np.exp(cam[:, 2]), np.exp(bl[:, 2]); ok_ = np.abs(Z0 - Z1) > 1e-3 * Z0
                for c in range(2):
                    Pc = (Z0 * c0_[c] - Z1 * cam[:, c]) / np.where(ok_, Z0 - Z1, 1.0); bl[:, c] = np.where(ok_, Pc - Z0 * (Pc - c0_[c]) / Zu, bl[:, c])
            cam = bl
        out_cam = []
        for cx, cy, lz in cam:
            r = 0.0
            if J.get('north_up'):                            # turn the map so north is up where the camera looks
                lo_, la_ = lonlat(cx, cy); a_ = px(lo_, la_); b_ = px(lo_, la_ + 0.05); r = -math.atan2(b_[0] - a_[0], -(b_[1] - a_[1]))
            cr, sr = abs(math.cos(r)), abs(math.sin(r))
            z = max(math.exp(lz), (SW * cr + SH * sr) / W, (SW * sr + SH * cr) / HC); hx, hy = (SW / 2 * cr + SH / 2 * sr) / z, (SW / 2 * sr + SH / 2 * cr) / z
            out_cam.append([round(min(max(cx, hx), W - hx), 2), round(min(max(cy, hy), HC - hy), 2), round(z, 5), round(r, 5)])
        return out_cam

    CARRY = carry_from(J, px)
    if J.get('speed'):                                  # timing and camera depend on each other: a few passes settle them
        zs = lambda d: np.full(len(d), J.get('z_guess', 3.0))
        for it in range(J.get('passes', 6)):
            kf, NF, sec, dates, dist = clock_screen(zs); out_cam = camera(NF, sec, dates, np.array(dist))
            dA = np.array(dist); zA = np.array([c[2] for c in out_cam]); mv = np.r_[False, np.diff(dA) > 1e-9]
            o = np.argsort(dA[mv], kind='stable'); dk, zk = dA[mv][o], zA[mv][o]
            if len(dk): zs = (lambda dk, zk: (lambda d: np.interp(d, dk, zk)))(dk, zk)   # (no trip at all, 'stay': the guess stands)
            # the camera too: where the map slides faster than cam_speed px/s, the legs under way then get more time
            if J.get('cam_speed') and legs:            # (no journey of his own, nesius: no trip's time to stretch)
                fl = flow(out_cam); li = np.clip(np.searchsorted(LD0, dA, side='right') - 1, 0, len(legs) - 1)
                # (not the camera taking over from the clip before's last picture, 'carry': no trip's time changes that. rr1930's pull
                #  out from Riga had made the first trip 4 times slower; the earlier joins were all under cam_speed)
                if CARRY: fl[:int((CARRY['hold'] + CARRY['fade'] + 0.6) * FPS) + 1] = 0
                nxt = np.r_[[li[-1]] * 0, li].astype(int)
                for f in range(NF):                     # while he stays, the camera is on its way to the next trip
                    if not mv[f] and f + 1 < NF: li[f] = min(len(legs) - 1, li[f] + (1 if dA[f] >= legs[li[f]]['d1'] - 1e-6 else 0))
                lim = getattr(camera, 'lim', None); lim = lim if lim is not None and len(lim) == NF else np.full(NF, float(J['cam_speed']))
                for i in range(len(legs)):
                    pk = (fl / lim)[li == i].max() if (li == i).any() else 0
                    if pk > 1.03 and not J['legs'][i].get('secs'): KS[i] = min(4.0, KS[i] * pk ** 0.6)
            print(f'  pass {it}: {NF / FPS:.1f} s, map up to {flow(out_cam).max():.0f} px/s', file=sys.stderr)
    else:
        kf, NF, sec, dates, dist = clock_old(); out_cam = camera(NF, sec, dates, np.array(dist))
    # ---- captions: each from its date to the next one's (or its own end), faded over half a second
    caps = []
    for c in J['captions']:
        a = int(np.searchsorted(sec, (D(c['from']) - D(J['start'])).total_seconds())); b = int(np.searchsorted(sec, (D(c['to']) - D(J['start'])).total_seconds()))
        # ('cap_read': (words a second, seconds more, fewest seconds): up no longer than it takes to read, though the journey it
        #  tells of goes on: the owner, Dec 18, of the caption up the whole way from Lod to New York, "Why does it stay on screen
        #  so freaking damn long?")
        if J.get('cap_read'):
            wps, pad, lo = J['cap_read']; b = min(b, a + int(round(60 * max(lo, len(c['text'].split()) / wps + pad))))
        caps.append({'text': c['text'], 'f0': a, 'f1': b})
    # ---- places: every arrival and departure is a visit
    visits = []
    for L in legs:
        visits += [(L['a'], L['d0']), (L['b'], L['d1'])]
    places = {}
    for nm, d in visits:
        if nm not in P or nm in J.get('unlabelled', []) or nm in J.get('passed', []) or nm in through: continue
        imp = J.get('importance', []); q = places.setdefault(nm, {'name': J.get('labels', {}).get(nm, nm), 'xy': px(*P[nm]), 'visits': [], 'key': nm in J.get('key', P.keys()), 'small': nm in J.get('small', []), 'imp': imp.index(nm) if nm in imp else len(imp)})
        q['visits'].append(round(d, 1))
    # ('named': a stop of the clip before's last picture he does not come to here, named from the start, at its own spot, until
    #  the camera leaves it: tzemach_tzedek's Haditch, bold as mitteler_rebbe ends; without it its name and dot went at the join)
    for nm in J.get('named', []):
        imp = J.get('importance', []); places[nm] = {'name': J.get('labels', {}).get(nm, nm), 'xy': px(*P[nm]), 'visits': [0.0], 'own': True,
                                                     'key': nm in J.get('key', P.keys()), 'small': nm in J.get('small', []), 'imp': imp.index(nm) if nm in imp else len(imp)}
    # the dot sits on the route: the nearest route point to the place
    pa_ = np.array([[p[0], p[1]] for p in path])
    for q in places.values():
        if q.get('own'): q['x'], q['y'] = [round(float(v), 1) for v in q['xy']]; continue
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
        # (a station in 'unlabelled' keeps its dot, without its name: Be’er Yaakov in rr1930)
        marks.append({'name': J.get('labels', {}).get(nm, nm), 'x': round(path[j][0], 2), 'y': round(path[j][1], 2), 'd': round(float(pd2[j]), 2),
                      **({'noname': 1} if nm in J.get('unlabelled', []) else {})})
    # towns named only from a date (TOWN_FROM): -1 for after the clip, else the frame it comes in at (0 = from the start)
    town_from = {n: (-1 if D(d) > dates[-1] else int(np.searchsorted(np.array(dates, dtype='datetime64[ms]'), np.datetime64(D(d)))))
                 for n, d in TOWN_FROM.items() if D(d) > dates[0]}
    # (TOWN_VISIT: his times there, as route distances: the legs that start or end there, or go by it on their way)
    town_visit = {}
    if ({J['canvas']} | {L['canvas'] for L in LAYERS}) & VISIT_MAPS:
        for n in sorted(TOWN_VISIT):
            ds = [d for nm, d in visits if nm == n]
            if n in P:
                dd = ((pa2 - px(*P[n])) ** 2).sum(1)
                for L_, Lj in zip(legs, J['legs']):
                    if n not in Lj.get('via', []): continue
                    m_ = np.where((pd2 >= L_['d0'] - 1e-6) & (pd2 <= L_['d1'] + 1e-6), dd, np.inf); j = int(np.argmin(m_))
                    if m_[j] ** 0.5 <= 6: ds.append(float(pd2[j]))
            town_visit[n] = sorted({round(float(d), 1) for d in ds})
    # ('town_at': {town: [date, ...]}: a map town named only for the stretches the camera has it near the picture at those
    # moments, as his place on the route then: alter_rebbe's Anipoli for the Maggid's histalkus and Slavita for the Tanya, off the map
    # in the other wide views of those years, where they would crowd Mezritch and each other)
    for n, ds_ in J.get('town_at', {}).items():
        fi_ = [min(max(int(np.searchsorted(np.array(dates, dtype='datetime64[ms]'), np.datetime64(D(d)))), 0), len(dist) - 1) for d in ds_]
        town_visit[n] = sorted(set(town_visit.get(n, [])) | {round(float(dist[f_]), 2) for f_ in fi_})
    # ('towns_hide': a map town left off in this clip: Chicoutimi, up the Saguenay, at the left edge as fr1940's ship nears America)
    town_from.update({n: -1 for n in J.get('towns_hide', [])})
    # names that come onto the map at a date, drawn as a country's name ('labels_add': (name, lon, lat, date); Vichy France)
    # (a fifth item moves it later: [(date, lon, lat), ...], each a glide from where it was; Nazi-occupied Poland into the
    # General Government when the west is annexed)
    fidx = lambda d: int(np.searchsorted(np.array(dates, dtype='datetime64[ms]'), np.datetime64(D(d))))
    # (a sixth item ends it, the name going at that date as a map's own name does with 'labels_until': Poland-Lithuania, 1795)
    labels_add = [{'name': q[0], 'x': round(float(px(q[1], q[2])[0]), 1), 'y': round(float(px(q[1], q[2])[1]), 1), 'f0': fidx(q[3]),
                   # (a glide's own length in frames, when nameplan2.py gives one: a longer move takes longer, Dec 23)
                   'moves': [[fidx(m_[0]), round(float(px(m_[1], m_[2])[0]), 1), round(float(px(m_[1], m_[2])[1]), 1)] + ([int(m_[3])] if len(m_) > 3 else [])
                             for m_ in (q[4] if len(q) > 4 else [])],
                   **({'f1': fidx(q[5])} if len(q) > 5 and q[5] else {}),
                   # (a seventh item: its own type size and spacing, and the zoom it is named from (world_borders.py: each name the
                   #  size that fits inside its country))
                   **({k_: q[6][k_] for k_ in ('size', 'ls', 'zmin') if k_ in q[6]} if len(q) > 6 and q[6] else {}),
                   # ('show': the stretches nameplan2.py checked it for, the only ones it may be named in)
                   **({'wins': q[6]['showf']} if len(q) > 6 and q[6] and q[6].get('showf') and q[6].get('nf') == len(dates) else
                      {'wins': [[fidx(a_), fidx(b_)] for a_, b_ in q[6]['show']]} if len(q) > 6 and q[6] and q[6].get('show') else {})}
                  for q in J.get('labels_add', [])]
    # (a region named over a dated outline goes along with the camera, in the middle of the part on the picture: region_moves)
    # ('pale_fixed': the name stays at its one spot, in the middle of the region, and goes with the map: the owner, Dec 15:
    # "what the fuck is going on with the tchum label bouncing around... It should be one place and stay there")
    if J.get('pale') and not J.get('pale_fixed'):
        PV_ = json.load(open(J['pale'])); CV_ = json.load(open(f"out/{J['canvas']}.json"))
        for q in labels_add:
            if (J.get('labels_style') or {}).get(q['name']) != 'pale': continue
            q['_vers'] = [(fidx(v['d']), v) for v in PV_]
            if CARRY and q['name'] in CARRY['spots'] and q['f0'] == 0: q['_start'] = CARRY['spots'][q['name']]
            r_ = region_moves(J, q, out_cam, caps, path, dist, list(places.values()), [(t[0], t[1], t[2]) for t in CV_.get('towns', [])],
                              [l for l in CV_.get('labels', []) if l[2] not in (J.get('labels_hide') or [])] + [[o['x'], o['y'], o['name'], 'add'] for o in labels_add if o is not q])
            del q['_vers']; q.pop('_start', None)
            if r_: q['x'], q['y'], q['moves'] = r_
    # a country's name put at a place of the itinerary's choosing ('label_xy': {name: (lon, lat)}; Nazi Germany in the France
    # clip, where the sharper map's own spot is at the far west of the country)
    (label_xy, countries_more, country_alts, country_seen, country_area), labels_hide = country_middles(J, LAYERS, px, lonlat, path, out_cam, W, H, caps, stop_boxes(places, J), dist), list(J.get('labels_hide', []))
    json.dump({'seen': country_seen, 'alts': country_alts, 'more': countries_more}, open(f'out/{J["name"] if "name" in J else sys.argv[1]}_countries.json', 'w'))   # (for checking)
    for n_, v_ in list(label_xy.items()):
        if v_ is None:
            del label_xy[n_]
            if n_ not in J.get('label_xy', {}): labels_hide.append(n_)     # (a name the itinerary places itself keeps that spot)
    label_xy.update({n: [round(float(px(lo, la)[0]), 1), round(float(px(lo, la)[1]), 1)] for n, (lo, la) in J.get('label_xy', {}).items()})
    # a map's own name that goes at a date ('labels_until': {name: date}; Poland once Warsaw has fallen), as the frame it fades out at
    labels_until = {(J.get('rename') or {}).get(n, n): int(np.searchsorted(np.array(dates, dtype='datetime64[ms]'), np.datetime64(D(d))))
                    for n, d in J.get('labels_until', {}).items()}
    # (a name going on a day the clip draws as a push (its 'push') fades out during the push, gone as the last of the land is
    # taken, not a second after it (the page fades a name out over the 60 frames from its end frame); the owner, Dec 15:
    # "What's Poland Lithuania doing here after it's gone")
    if J.get('push'):
        n_p = int(round(J.get('push_s', 1.5) * FPS))
        pend = {d: fidx(d) + (n_p if m == 'after' else 0) for d, m in J['push']}
        for n, d in J.get('labels_until', {}).items():
            if d[:10] in pend: labels_until[(J.get('rename') or {}).get(n, n)] = pend[d[:10]] - 60
        for q, q_ in zip(labels_add, J.get('labels_add', [])):
            if len(q_) > 5 and q_[5] and q_[5][:10] in pend: q['f1'] = pend[q_[5][:10]] - 60
    # 'name_zone': (lon0, lat0, lon1, lat1, factor): names inside the box are drawn that much smaller (journey.html)
    # (or a list of such boxes, each with its own factor: rr1930, Eretz Yisroel and America)
    def _zone(nz): cs = [px(a, b) for a in (nz[0], nz[2]) for b in (nz[1], nz[3])]; return [round(min(c[0] for c in cs), 1), round(min(c[1] for c in cs), 1), round(max(c[0] for c in cs), 1), round(max(c[1] for c in cs), 1), nz[4]]
    nz = J.get('name_zone')
    if nz: nz = [_zone(q) for q in nz] if isinstance(nz[0], (list, tuple)) else _zone(nz)
    # 'name_scale': [(lon0, lat0, lon1, lat1, zref, factor), ...]: his stops inside a box are drawn 'factor' times the usual size
    # with the camera at zoom zref or closer, and smaller with the map as it pulls back (zoom/zref), so from far away they are small,
    # not their full size over a tiny country, and they never have to come in on the picture as the camera closes in (journey.html)
    def _box(q): cs = [px(a_, b_) for a_ in (q[0], q[2]) for b_ in (q[1], q[3])]; return [round(min(c[0] for c in cs), 1), round(min(c[1] for c in cs), 1), round(max(c[0] for c in cs), 1), round(max(c[1] for c in cs), 1)] + list(q[4:])
    nsc = [_box(q) for q in J.get('name_scale', [])]
    zones = dict(J['zones']) if J.get('zones') else None
    if zones and os.path.exists(f"out/{zones['bin']}.json"):
        zj = json.load(open(f"out/{zones['bin']}.json")); zones['day0'] = zj['day0']   # the zone data's own first day
        if zj.get('off'): zones['off'] = zj['off']                                     # where its grid starts on its map
        # (zones made on another map of the same projection, 'canvas': zones1915, on w1915, in rashab on w1813)
        if zones.get('canvas') and zones['canvas'] != J['canvas']:
            o_ = canvas_offset(J['canvas'], zones['canvas']); zones['off'] = [o_[0] + (zones.get('off') or [0, 0])[0], o_[1] + (zones.get('off') or [0, 0])[1]]
    # ('show': [(date, s), (date, s)]: the war comes onto the map from the first date, over s seconds, and goes from the second, in a
    #  clip that runs on before and after it (rashab: 1882-1920, the 1915 front only for 1915, each time where the camera is not
    #  looking at it); the page gets the frames)
    if zones and zones.get('show'): zones['show'] = [[fidx(d_), round(s_ * FPS)] for d_, s_ in zones['show']]
    # town names as Yidden say them: maps built before a spelling was added to jewish_names.py get it here, by name (not the
    # American maps, where a name like Petersburg is a different town); 'rename' in the itinerary adds or overrides
    rename = {}
    for cv in [J['canvas']] + [L['canvas'] for L in LAYERS]:
        if 'us' in cv or 'ny' in cv or not os.path.exists(f'out/{cv}.json'): continue
        for t in json.load(open(f'out/{cv}.json')).get('towns', []):
            if jewish(t[2]) != t[2]: rename[t[2]] = jewish(t[2])
    rename.update({'Goteborg': 'Göteborg'}); rename.update(J.get('rename', {}))
    # 'heb_sunset': the Hebrew date turns at sunset where his dot is, not at midnight (the Chicago clip leaves New York on
    # Motzei Shabbos, which is already the 7th of Shevat), as the frame spans after sunset ([f0, f1), journey.html shows the
    # next Hebrew day there); the clip's clock is local time, taken as its standard zone (round(lon / 15) hours, or 'tz': hours)
    heve = []
    if J.get('heb_sunset'):
        PX, PD = np.array([p_[:2] for p_ in path]), np.array([p_[2] for p_ in path]); f0_ = None
        hq_ = P[J['hq'][0][1]] if len(PD) < 2 else None     # (no journey of his own, nesius: where he lives)
        for f_, (x_, dv) in enumerate(zip(dates, dist)):
            if hq_: lo_, la_ = hq_
            else:
                i_ = int(np.clip(np.searchsorted(PD, dv), 1, len(PD) - 1)); u_ = float(np.clip((dv - PD[i_ - 1]) / max(PD[i_] - PD[i_ - 1], 1e-9), 0, 1))
                lo_, la_ = lonlat(*(PX[i_ - 1] + u_ * (PX[i_] - PX[i_ - 1])))
            ev = after_sunset(x_, lo_, la_, J.get('tz'))
            if ev and f0_ is None: f0_ = f_
            if not ev and f0_ is not None: heve.append([f0_, f_]); f0_ = None
        if f0_ is not None: heve.append([f0_, len(dates)])
    # ('others': someone else's journey, with his own dot and line (rashab: the Rebbe, from Nikolaev, where he is born, to
    #  Yekaterinoslav when his father becomes Rav there in 1909; the owner, Dec 16: "why don't you show physically the Rebbe moving
    #  from Nikolaev to Yekaterinoslav"). Each: {'places': {name: (lon, lat)}, 'legs': [dict(a, b, mode, via, dep, arr)], 'from':
    #  date, 'until': date}: his dot is at the first leg's start from 'from' and goes along each leg from dep to arr (easing in and
    #  out, on the clip's own clock), its line drawn behind it; dot and line go at 'until'. Both dates are for when that spot is
    #  off the picture: nothing of it comes or goes on screen)
    others = []
    for O in J.get('others', []):
        PO = {**P, **O.get('places', {})}; segs = []
        for L in O['legs']:
            seq = [L['a'], *L.get('via', []), L['b']]; pts = []
            for a, b in zip(seq, seq[1:]):
                A, B = [tuple(PO[q]) if isinstance(q, str) else tuple(q) for q in (a, b)]   # (a 'via' may be a point, nesius' bows)
                r = nets[L['mode']].route(A, B)[0] if L['mode'] in nets else None
                if r is None: r = [list(A), list(B)]
                pts += r if not pts else r[1:]
            # (no in-and-out spur: where the way goes to a town it only passes and comes back along the same track, as at the
            #  junction short of Dolinskaya, the loop is cut where it comes back within 4 km of itself)
            i = 0
            while i < len(pts) - 2:
                cum, j_cut = 0.0, None
                for j in range(i + 1, len(pts)):
                    cum += hav(pts[j - 1], pts[j])
                    if cum > 80: break
                    if cum > 6 and hav(pts[i], pts[j]) < 4.0: j_cut = j
                if j_cut: pts = pts[:i + 1] + pts[j_cut:]
                i += 1
            xy = [list(c) for c in LineString([px(*p) for p in pts]).simplify(J.get('simplify', 0.6)).coords]
            xy = chaikin(xy, J.get('smooth', 0))
            segs.append({'pts': [[round(x_, 1), round(y_, 1)] for x_, y_ in xy], 'fa': fidx(L['dep']), 'fb': fidx(L['arr'])})
            print(f"  others: {L['a']} -> {L['b']} {L['mode']} {sum(hav(p, q) for p, q in zip(pts, pts[1:])):.0f} km, "
                  f"{segs[-1]['fa'] / FPS:.2f}-{segs[-1]['fb'] / FPS:.2f}s")
        x0_, y0_ = px(*PO[O['legs'][0]['a']])
        others.append({'at': [round(x0_, 1), round(y0_, 1)], 'f0': fidx(O['from']), 'f1': fidx(O['until']) if O.get('until') else 10 ** 9,
                       'segs': segs, **({'col': O['col']} if O.get('col') else {}), **({'nodot': True} if O.get('nodot') else {}),
                       # ('fade': seconds the line takes to go from 'until', on the picture: the two shluchim's lines to Morocco,
                       #  which the owner, Dec 17, saw "stuck there" from 1952 to today)
                       **({'fade': int(round(O['fade'] * FPS))} if O.get('fade') else {}),
                       # ('grow': seconds his dot takes to grow in on its town at 'from', when that is inside the clip: the
                       #  shluchim's dots, nesius, the owner, Dec 19, dots instead of lines; before the clip, there from its start)
                       **({'grow': int(round(O['grow'] * FPS))} if O.get('grow') and fidx(O['from']) > 0 else {}),
                       # ('line_until': his line alone fades from that date, over 'line_fade' seconds, and his dot stays: a move,
                       #  as his own lines fade once he is there; the owner, Dec 18, the Rebbe and Rebbetzin moving to Berlin)
                       **({'l1': fidx(O['line_until']), 'lf': int(round(O.get('line_fade', 0.8) * FPS))} if O.get('line_until') else {})})
    return {'canvas': J['canvas'], 'zones': zones, 'fills_add': fills_from(J), 'own': own_from(J), 'others': others, 'towns_add': [[*[round(v_, 1) for v_ in px(lo_, la_)], n_, rk_] for n_, lo_, la_, rk_ in J.get('towns_add', [])], 'rename': rename, 'marks': marks, 'layers': [{k_: v for k_, v in L.items() if k_ in ('canvas', 's', 'x0', 'y0', 'z0')} for L in LAYERS], 'title': J.get('title', ''), 'tint': auto_tint(J, [J['canvas']] + [L['canvas'] for L in LAYERS]), 'tint_at': {n_: [[fidx(d_), c_] for d_, c_ in v_] for n_, v_ in J.get('tint_at', {}).items()}, 'stop_date': J.get('stop_date'), 'town_from': town_from, 'town_visit': town_visit, 'name_scale': nsc, 'labels_add': labels_add, 'labels_slide': J.get('labels_slide', []), 'labels_hide': labels_hide, 'zfar': J.get('zfar', 2.5), 'labels_tight': J.get('labels_tight', []), 'labels_small': J.get('labels_small', []), 'town_zoom_slack': J.get('town_zoom_slack'), 'label_xy': label_xy, 'countries_more': countries_more, 'country_alts': country_alts, 'country_area': country_area, 'labels_until': labels_until, 'year_until': J.get('year_until'), 'full_dates': J.get('full_dates'), 'name_zone': nz, 'name_full': J.get('name_full', []), 'sides': {n_: (v_ if isinstance(v_, int) else [[fidx(d_), s_] for d_, s_ in v_]) for n_, v_ in J.get('sides', {}).items()}, 'month_only': J.get('month_only'), 'borders_base': J.get('borders_base', []),
            'path': [[round(p[0], 1), round(p[1], 1)] for p in path], 'pathd': [round(p[2], 1) for p in path],
            # ('dots': the Chabad houses, each spot from the day its first center began (world_dots.py), growing in on its day;
            #  'states_style': [alpha, width] of the US state lines, stronger once shluchim go to every state)
            **({'dots': dots_of(J, px, fidx, len(dates))} if J.get('dots') else {}),
            **({'states_style': J['states_style']} if J.get('states_style') else {}),
            # ('town_win': {town: (from, to)}: a town named only between those dates, a clip with no journey of his own, where
            #  'town_at' (by the distance along his way) cannot tell one moment from another: the world piece)
            **({'town_win': {n_: [fidx(a_), fidx(b_)] for n_, (a_, b_) in J['town_win'].items()}} if J.get('town_win') else {}),
            # (no journey of his own, nesius: his dot stays where he lives)
            **({'home': [round(v, 1) for v in px(*P[J['hq'][0][1]])]} if not path and J.get('hq') else {}),
            # ('route_fade': [hold, fade] seconds: each trip's line goes away once he is there, in a clip of separate trips years apart
            #  (the Alter Rebbe's; the owner, Dec 15: "Why can't he just go to a place and then the line goes away?"), not in a tour,
            #  whose lines stay. A leg's 'trip' ties legs into one trip, whose line goes when the last of them is done)
            # ('cut_min': frames a name may stand cut off at an edge before the page leaves it off there, 30 if not given; mit 20,
            #  so a name the camera only just shows at the bottom as it slows (Homel in the home view) is caught with a margin
            #  under drawcheck.js's half second, which measures the drawn frames)
            'cut_min': J.get('cut_min'),
            # (each stop's size over time, from 'hq' and 'tiers' (tier_sched); 'tiers' for a town not his stop: its style, 'mid')
            # (the partitions' sweep: push_data)
            'push': push_data(J),
            'tierk': tier_sched(J, set(places)),
            # ('stops_any_zoom': his stops named at any zoom, not only from about as close as around his times there: Berlin, where
            #  the Rebbe lives 1928-33, in poland's wide view of 1932, Dec 23)
            'stops_any_zoom': J.get('stops_any_zoom', []),
            'town_tier': {n_: t_ for n_, t_ in J.get('tiers', {}).items() if n_ not in places and isinstance(t_, str) and t_ != 'bold'},
            'route_fade': J.get('route_fade'), 'fade_last': bool(J.get('fade_last')), 'carry': {k_: v_ for k_, v_ in CARRY.items() if k_ not in ('cam', 'spots')} if CARRY else None,
            # ('pale': the Pale of Settlement's outline, version by version (pale_dated.py), each coming in on its date like a
            # border change; 'labels_style': {name: 'pale'}, an added name drawn in the Pale's own warm italic)
            # ('pale_end': the day the T'chum ends, 'YYYY-MM-DD', its outline going as a border does: rashab, the Pale abolished in 1917)
            'pale': (json.load(open(J['pale'])) + ([{'d': J['pale_end'], 'p': []}] if J.get('pale_end') else [])) if J.get('pale') else None, 'labels_style': J.get('labels_style', {}),
            # ('over': the leg this one goes back along, an earlier leg of its trip; journey.html draws nothing more for it, the
            #  line already there, his dot going home along it. The owner, Dec 18: "when it's there and back situations like
            #  mohilev or minsk vikuach it should not fade till he's back same line")
            'legs': [{'d0': round(L['d0'], 1), 'd1': round(L['d1'], 1), 'mode': L['mode'], 'trip': Lj.get('trip', i), **({'col': Lj['col']} if Lj.get('col') else {}),
                      **({'over': over_of(path, legs, J['legs'], i)} if over_of(path, legs, J['legs'], i) is not None else {})} for i, (L, Lj) in enumerate(zip(legs, J['legs']))],
            'places': list(places.values()), 'captions': caps,
            'frames': {'date': [int((x - datetime.datetime(1970, 1, 1)).total_seconds() * 1000) for x in dates], 'dist': [round(v, 2) for v in dist], 'cam': out_cam, 'heve': heve},
            'T': round(NF / FPS, 3), 'kf': [[round(a, 2), b.isoformat()] for a, b in kf]}

if __name__ == '__main__':
    J = load(sys.argv[1])
    if J['canvas'] in CHABAD_MAPS:   # (CHABAD_TOWNS, at rank 2; a town already on the map is named from the wider zoom)
        J = dict(J); J['towns_add'] = list(J.get('towns_add', [])) + [(n_, lo_, la_, 2) for n_, (lo_, la_, d_) in CHABAD_TOWNS.items()]
        # (and a touch more prominent than a plain town: 'chabad' in town_tier, unless the piece gives it a tier of its own)
        J['tiers'] = {**{n_: 'chabad' for n_ in CHABAD_TOWNS}, **J.get('tiers', {})}
    C = build(with_names(J, sys.argv[1]))
    json.dump(C, open(f'out/{sys.argv[1]}_clip.json', 'w'), separators=(',', ':'), ensure_ascii=False)
    print(sys.argv[1], 'length', C['T'], 's', len(C['path']), 'route points', len(C['legs']), 'legs')
    for L, M in zip(J['legs'], C['legs']): print(f"  {L['a']} -> {L['b']} {L['mode']} {L['dep']} -> {L['arr']}  {round(M['d1'] - M['d0'])} px")
