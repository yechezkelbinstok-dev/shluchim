# A piece of the film on the new map: the camera, route, dates and captions of a journey clip (journey.py's JSON), everything drawn afresh a frame.
#   python3 film.py CLIP FRAME OUT.png [FRAME OUT.png ...]
import sys, os, re, json, math, pickle, datetime, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia, atlas as at, prep_common as pc, countries as co, borders as bo, cues
from pyproj import Transformer
J = at.D + '/../jw/design/'; INK, ROUTE = skia.Color(33, 29, 26), skia.Color(158, 44, 36); FD = J + 'fonts/plex/'
TF = {k: skia.Typeface.MakeFromFile(FD + v) for k, v in {'r': 'zYXGKVElMYYaJe8bpLHnCwDKr932-G7dytD-Dmu1swZSAXcomDVmadSD6llzAA.ttf', 'm': 'zYXGKVElMYYaJe8bpLHnCwDKr932-G7dytD-Dmu1swZSAXcomDVmadSD2FlzAA.ttf', 's': 'zYXGKVElMYYaJe8bpLHnCwDKr932-G7dytD-Dmu1swZSAXcomDVmadSDNF5zAA.ttf',
      'i': 'zYXEKVElMYYaJe8bpLHnCwDKhdTEG46kmUZQCX598fQbM4jw8V78x9OWIhqpQ6g9.ttf', 'h': 'BCa5qYENg9Kw1mpLpO0bGM5lfHAAZHhDXEV93n0_.ttf', 'hm': 'BCa5qYENg9Kw1mpLpO0bGM5lfHAAZHhDXEVR2X0_.ttf'}.items()}
_F = {}
def font(k, sz):
    q = (k, round(sz * 4))
    if q not in _F: f = skia.Font(TF[k], sz); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone); _F[q] = f
    return _F[q]
def runs(t, k, sz):                                                  # Latin and Hebrew runs (Hebrew turned round: no niqqud, so its letters stand alone)
    o = []; heb = lambda c: '\u0590' <= c <= '\u05ff'; i = 0
    while i < len(t):
        j = i; h = heb(t[i])
        while j < len(t) and (heb(t[j]) == h or (h and t[j] in ' ״׳' and any(map(heb, t[j:j + 2])))): j += 1
        o.append((t[i:j][::-1] if h else t[i:j], font(('h' if k in 'sh' else 'hm') if h else k, sz))); i = j
    return o
def width(t, k, sz, ls=0): return sum(f.measureText(s) + ls * len(s) for s, f in runs(t, k, sz)) - (ls if t else 0)
def text(c, t, x, y, k, sz, col=INK, a=1.0, ls=0, al='l', glow=0.92, blur=10):
    w = width(t, k, sz, ls); x -= w / 2 if al == 'c' else w if al == 'r' else 0; G = []
    for s, f in runs(t, k, sz):
        gl = f.textToGlyphs(s); wd = f.getWidths(gl); pos = []
        for v in wd: pos.append(skia.Point(x, y)); x += v + ls
        b = skia.TextBlobBuilder(); b.allocRunPos(f, gl, pos); G.append(b.make())
    h = skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(255 * glow * a), 244, 241, 233), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur * 0.42))
    for g in G: c.drawTextBlob(g, 0, 0, h); c.drawTextBlob(g, 0, 0, h)
    p = skia.Paint(AntiAlias=True, Color=skia.ColorSetA(col, int(skia.ColorGetA(col) * a)))
    for g in G: c.drawTextBlob(g, 0, 0, p)
_G = {}
def shape(t, k, sz, ls=0):
    """a name as one shape, its left end and its baseline at 0: drawn that way it goes along with the map evenly. (Letters set as type stand on whole pixels, up and down, and each on its own quarter pixel sideways: every name shook as the camera moved; notes 172, 178)"""
    q = (t, k, sz, ls)
    if q not in _G:
        p = skia.Path(); x = 0.
        for v, f in runs(t, k, sz):
            g = f.textToGlyphs(v)
            for i, w in zip(g, f.getWidths(g)):
                o = f.getPath(i)
                if o: p.addPath(o, x, 0)
                x += w + ls
        _G[q] = p
    return _G[q]
HILLS = ('SWITZERLAND', 'AUSTRIA', 'NORWAY', 'SLOVAKIA', 'CZECHOSLOVAKIA', 'ITALY', 'YUGOSLAVIA', 'GREECE', 'BULGARIA', 'ROMANIA', 'LEBANON', 'VICHY FRANCE')      # their names stand on mountains: the land under them is calmed
def name(c, t, x, y, k, sz, col=INK, a=1.0, ls=0, al='l', glow=0.92, blur=10, z=1., calm=0., halo=(244, 241, 233)):
    """text() for what moves with the map (z: grown or shrunk by so much, about its left end, middle or right end)"""
    w = width(t, k, sz, ls); p = shape(t, k, sz, ls); c.save(); c.translate(x, y); c.scale(z, z); c.translate(-w / 2 if al == 'c' else -w if al == 'r' else 0, 0)
    if calm: c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=sz * .95, StrokeJoin=skia.Paint.kRound_Join, Color=skia.ColorSetARGB(int(255 * calm * a), 232, 229, 219), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sz * .34)))
    h = skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(255 * glow * a), *halo), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur * 0.42)); c.drawPath(p, h); c.drawPath(p, h)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(col, int(skia.ColorGetA(col) * a)))); c.restore()
UNDER = {'NAZI-OCCUPIED\nPOLAND': 'Occupied Poland', 'NAZI-OCCUPIED\nFRANCE': 'Occupied France', 'DENMARK': 'Denmark', 'NORWAY': 'Norway', 'NETHERLANDS': 'Netherlands', 'BELGIUM': 'Belgium', 'LUXEMBOURG': 'Luxembourg'}   # lands under the Nazis: the ground is darker, so the ink of their names is too
_P = {}; CALM = float(os.environ.get('CALM', .75))
LOWER = {('Lubavitch', 0): 3.5, ('Shklov', 1): 3}      # (a name a little lower beside its dot, so that it does not press on the one above it: Liozna, in the far views)
def places(n, k, sz, need):
    """the eight places of a name round its dot (right, left, above, below, the four corners), each with its nearest letter `need` px from the dot's middle: the text's left end and its baseline, from the dot"""
    q = (n, k, sz, round(need, 2))
    if q not in _P:
        w = width(n, k, sz); m = 3; f = skia.Surface(int((w + 24) * m), int(sz * 1.9 * m)); c = f.getCanvas(); c.clear(0); c.scale(m, m); text(c, n, 12, sz * 1.3, k, sz, skia.ColorBLACK, 1, 0, 'l', 0); v = f.toarray()[..., 3] > 110; e = v.copy(); e[1:-1, 1:-1] &= ~(v[:-2, 1:-1] & v[2:, 1:-1] & v[1:-1, :-2] & v[1:-1, 2:]); y, x = np.nonzero(e); I = np.stack([(x + .5) / m - 12, (y + .5) / m - sz * 1.3], 1)
        t = np.arange(0, 60, .25); o = []; up = .7 * sz
        for g in (lambda t: (t, .34 * sz), lambda t: (-t - w, .34 * sz), lambda t: (-w / 2, -t), lambda t: (-w / 2, t), lambda t: (t, -t), lambda t: (t, t + up), lambda t: (-t - w, -t), lambda t: (-t - w, t + up)):
            near = lambda T: np.array([np.square(I + g(v)).sum(1).min() for v in T]) < need * need; b = np.nonzero(near(t[::6]))[0]; b = 6 * b[-1] if len(b) else 0; bad = np.nonzero(near(t[b:b + 7]))[0]; o.append(g(t[b + bad[-1] + 1] if len(bad) else 0.))
        _P[q] = o
    return _P[q]
def blend(a, b, t): return a if t <= 0 else b if t >= 1 else '#' + ''.join('%02x' % round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (1, 3, 5))
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))
# the Hebrew date, by the calendar's own arithmetic (as journey.html)
def _el(y): m = (235 * y - 234) // 19; p = 12084 + 13753 * m; d = 29 * m + p // 25920; return d + 1 if (3 * (d + 1)) % 7 < 3 else d
def _new(y): a, b, c = _el(y - 1), _el(y), _el(y + 1); return -1373427 + b + (2 if c - b == 356 else 1 if b - a == 382 else 0)
def heb(ms):
    fd = ms // 86400000 + 719163; y = int((fd + 1373427) / 365.25) + 1
    while _new(y) > fd: y -= 1
    while _new(y + 1) <= fd: y += 1
    n = _new(y + 1) - _new(y); d = fd - _new(y)
    for mo, l in [('תשרי', 30), ('מרחשון', 30 if n % 10 == 5 else 29), ('כסלו', 29 if n % 10 == 3 else 30), ('טבת', 29), ('שבט', 30), *([('אדר א׳', 30), ('אדר ב׳', 29)] if (7 * y + 1) % 19 < 7 else [('אדר', 29)]), ('ניסן', 30), ('אייר', 29), ('סיון', 30), ('תמוז', 29), ('אב', 30), ('אלול', 29)]:
        if d < l: return d + 1, mo, y
        d -= l
def gem(n):
    o = ''
    while n >= 400: o += 'ת'; n -= 400
    for v, c in ((300, 'ש'), (200, 'ר'), (100, 'ק')):
        if n >= v: o += c; n -= v
    if n in (15, 16): o += {15: 'טו', 16: 'טז'}[n]; n = 0
    for v, c in ((90, 'צ'), (80, 'פ'), (70, 'ע'), (60, 'ס'), (50, 'נ'), (40, 'מ'), (30, 'ל'), (20, 'כ'), (10, 'י'), (9, 'ט'), (8, 'ח'), (7, 'ז'), (6, 'ו'), (5, 'ה'), (4, 'ד'), (3, 'ג'), (2, 'ב'), (1, 'א')):
        while n >= v: o += c; n -= v
    return o[:-1] + '״' + o[-1] if len(o) > 1 else o + '׳'
MO = 'January February March April May June July August September October November December'.split()
# where the old film had a town's dot off the town (checked against geonames.org; Novgorod-Seversky was 80 km off, and Liadi lay over the border of 1772)
PLACE = {'Orel': (36.0785, 52.9651), 'Teveria': (35.541, 32.7885), 'Liadi': (31.1686, 54.6006), 'Novgorod-Seversky': (33.263, 52.007), 'Zaslav': (26.825, 50.12), 'Sergiev Posad': (38.139, 56.312), 'Bryansk': (34.33, 53.25), 'Kaluga': (36.27, 54.52), 'Krasne': (31.43, 54.566),
         'Mozyr': (29.245, 52.045), 'Pinsk': (26.09, 52.115), 'Slutzk': (27.55, 53.022), 'Riazan': (39.72, 54.63), 'Velizh': (31.187, 55.606)}
THROUGH = {'mitteler_rebbe': {7: (8, 31.89, 51.05), 1: (8, 31.89, 51.05)}}   # Homel - Haditch and Haditch - Shklov go through Niezhin itself
PASS = {'poland': [(9, -50, 58)]}                                      # Bergen (the owner, note 71)
# a flight by way of the places where the plane came down for fuel: a moment at each (leg: places; the owner, note 91)
FLY = {'paris': {0: [('Gander', -54.57, 48.94), ('Shannon', -8.92, 52.70)]}}
POLITICAL = {'paris': (2950, 3390)}                                    # Part 2's end: on the ship to New York the land goes over to the political map of Part 3 (world.py), under the same view (the owner, notes 92 and 96)
FRONTS = {'alter_rebbe': ['1812'], 'rashab': ['1915'], 'poland': ['1939'], 'france': ['1940']}
OPEN = {'france': ('1940-03-20', '1940-05-01')}                        # the picture alone crosses the ocean, from him to the Rebbe: nothing to look at there, so quicker
# (the camera, note 293. HOLD: clip, [(from, to, frame)]: it stands from the one to the other as the view at that frame stands, where it used to go in for a second or two and out again. SKIP: views, by their first frame in room.json, at which it does not stop on its way)
HOLD = {'alter_rebbe': [(3743, 5918, 3961), (6885, 7930, 7685), (8553, 9934, 9503), (14866, 15026, 11503), (15446, 16686, 16326)], 'tzemach_tzedek': [(2012, 3445, 2505), (3914, 5189, 4514)], 'rashab': [(4215, 9447, 8013)], 'frierdiker_rebbe': [(4804, 6757, 5005)]}
STRAIGHT = {'alter_rebbe': [14605, 15325, 17017], 'tzemach_tzedek': [3710]}      # (the rides to and from Peterburg)
LEAST = {'tzemach_tzedek': [(1562, 1.9, 1415, 1795)]}      # (Lubavitch to Peterburg 1843: no farther out than this, so that RUSSIAN EMPIRE has gone out at the bottom before it comes in at the top)
REST = {'alter_rebbe': [400]}                 # (the Alter Rebbe is born: the camera sets out for Liozna as the caption comes, and comes to rest there long and softly; notes 295, 297)
TRIP = {'alter_rebbe': [(12148, 12088, 12223, 1.22, 0, -140)]}      # (to Peterburg, 1798)
REGION = {'alter_rebbe': [(0, 99999, 'WHITE RUSSIA', 29.81, 54.83, 139, 18, .42, -.2), (0, 99999, 'VOLIN', 25.45, 50.47, 63, 17), (0, 99999, 'PODOLYE', 26.9, 48.93, 94, 17), (0, 99999, 'UKRAINE', 29.8, 49.8, 98, 18), (0, 18500, 'LITTLE RUSSIA', 32.9, 50.6, 148, 18, .42), (18500, 99999, 'LITTLE RUSSIA', 32.7, 50.07, 148, 18, .42), (0, 10340, 'LITTLE POLAND', 20.48, 50.78, 153, 18, .42), (10340, 99999, 'LITTLE POLAND', 20.85, 50.75, 153, 18, .42)], 'mitteler_rebbe': [(0, 99999, 'WHITE RUSSIA', 29.81, 54.83, 139, 18, .42, -.2), (0, 99999, 'VOLIN', 25.45, 50.47, 63, 17), (0, 99999, 'PODOLYE', 26.9, 48.93, 94, 17), (0, 99999, 'UKRAINE', 29.8, 49.8, 98, 18), (0, 99999, 'LITTLE RUSSIA', 32.7, 50.07, 148, 18, .42), (0, 1677, 'LITTLE POLAND', 20.85, 50.75, 153, 18, .42)], 'tzemach_tzedek': [(0, 99999, 'WHITE RUSSIA', 29.81, 54.83, 139, 18, .42, -.2), (0, 99999, 'VOLIN', 25.45, 50.47, 63, 17), (0, 99999, 'PODOLYE', 26.9, 48.93, 94, 17), (0, 99999, 'UKRAINE', 29.8, 49.8, 98, 18), (0, 99999, 'LITTLE RUSSIA', 32.7, 50.07, 148, 18, .42)], 'maharash': [(0, 99999, 'WHITE RUSSIA', 29.81, 54.83, 139, 18, .42, -.2), (0, 99999, 'VOLIN', 25.45, 50.47, 63, 17), (0, 99999, 'PODOLYE', 26.9, 48.93, 94, 17), (0, 99999, 'UKRAINE', 29.8, 49.8, 98, 18), (0, 99999, 'LITTLE RUSSIA', 32.7, 50.07, 148, 18, .42)], 'rashab': [(0, 2500, 'WHITE RUSSIA', 29.81, 54.83, 139, 18, .42, -.2), (2500, 5864, 'WHITE RUSSIA', 29.81, 54.94, 139, 18, .42, -.2), (0, 5864, 'VOLIN', 25.45, 50.47, 63, 17), (0, 5864, 'PODOLYE', 26.9, 48.93, 94, 17), (0, 5864, 'UKRAINE', 29.8, 49.8, 98, 18), (0, 5864, 'LITTLE RUSSIA', 32.7, 50.07, 148, 18, .42)]}; RAL = int(os.environ.get('RAL', 115)); RK = os.environ.get('RK', 'i')   # (from, to, name, where, how wide and how high at 1 px a km, the gap between its words: the regions as the Rebbeim called them, notes 311 to 317, docs/REGIONS.md: one line spread over its land, thin and grey, lighter than a country's, growing with the land as the camera comes near, so that up close it is no town's name, and levelling off softly before it is wider than its land on the picture (grown()); each only in its years; notes 337 to 343)
def grown(k): u = k / 1.4; return k ** .16 if u < 1 else 1.4 ** .16 * u ** .75 / (1 + (u / 3.3) ** 6) ** .125
def spread(t, w0, sz0, sc, gap=.9, lead=None, _c={}):
    """a region's name at this scale: letter size, each letter's middle and each word's two ends, from the name's middle"""
    if (t, gap) not in _c: _c[t, gap] = np.array([width(ch, RK, 100) / 100 if ch != ' ' else gap for ch in t])
    g_ = grown(max(sc, .8)); sz = sz0 * g_; w = w0 * g_; a = _c[t, gap] * sz; g = (w - a.sum()) / (len(t) - 1); x = np.r_[0, np.cumsum(a + g)][:-1] - (w / 2 if lead is None else w * (1 + lead))      # (lead: the name stands to the left of its spot, this part of its width away from it; -.2: the spot lies four fifths along the name, so that it grows to the left as the camera comes near)
    q = [m.span() for m in re.finditer(r'\S+', t)]
    return sz, [(ch, x[i] + a[i] / 2) for i, ch in enumerate(t) if ch != ' '], [(x[p], x[q_ - 1] + a[q_ - 1]) for p, q_ in q]
SEE = {'alter_rebbe': [(0, 72, 1.02, 'Liozna', 1075, 125), (645, 1575, 9.216, 'Liozna', 925, 326), (1955, 2410, 1.1, 'Liozna', 1130, 112), (2905, 3770, 7.5, 'Liozna', 862, 440), (3958, 5403, 3.9, 'Liozna', 1000, 400), (5660, 5890, 2.7, 'Liozna', 1330, 400), (6190, 6595, 9.3, 'Liozna', 1105, 635), (6912, 6914, 1.75, 'Liozna', 1060, 135), (7210, 7945, 1.3, 'Mohilev', 860, 660), (8430, 9012, 2.1, 'Liozna', 1350, 205), (9162, 10166, 3.9, 'Liozna', 1000, 400),
   (10340, 10590, 2.1, 'Liozna', 1212, 250), (10690, 10850, 1.33, 'Liozna', 1130, 48), (11100, 11800, 3.9, 'Liozna', 1000, 400), (12000, 12002, 1.65, 'Liozna', 960, 1010), (12300, 14530, 6.0, 'Peterburg', 960, 500),
   (14780, 15430, 1.17, 'Liozna', 1000, 740), (15640, 16290, 3.0, 'Peterburg', 960, 440), (16480, 17040, 1.17, 'Liozna', 1000, 740), (17350, 18010, 3.7, 'Liadi', 1000, 520), (18260, 18640, 2.2, 'Liadi', 1510, 581), (19000, 19860, 3.2, 'Vyazma', 1175, 552), (20120, 21440, 1.6, 'Mozhaisk', 900, 262), (21680, 22345, 2.0, 'Piena', 1051, 416)],
   'mitteler_rebbe': [(0, 104, 2.0, 'Piena', 1051, 416), (284, 540, 2.0, 'Haditch', 1008, 480), (1190, 1910, 3.7, 'Lubavitch', 1000, 440), (2090, 3260, 7.5, 'Lubavitch', 1060, 600), (3866, 4852, 2.0, 'Niezhin', 867, 420)],
   'tzemach_tzedek': [(0, 49, 2.0, 'Niezhin', 867, 420), (420, 1420, 3.7, 'Lubavitch', 1000, 440), (1660, 1780, 1.15, 'Liozna', 980, 690), (2000, 3440, 2.2, 'Peterburg', 860, 400), (3640, 3740, 1.15, 'Liozna', 980, 690), (3960, 5190, 3.7, 'Lubavitch', 1000, 440)],
   'maharash': [(0, 1801, 3.7, 'Lubavitch', 1000, 440)],
   'rashab': [(0, 1530, 3.7, 'Lubavitch', 1000, 440), (2160, 2950, 2.2, 'Yekaterinoslav', 1200, 400), (3500, 4680, 1.4, 'Lubavitch', 960, 432), (4965, 9440, .8, 'Niezhin', 917, 534), (9850, 10333, 2.2, 'Rostov', 940, 560)],
   'frierdiker_rebbe': [(0, 960, 2.2, 'Rostov', 940, 560), (1320, 2320, .8, 'Niezhin', 917, 534), (3040, 4480, 2.0, 'Leningrad', 760, 400), (4774, 7270, 1.7, 'Leningrad', 430, 300), (7560, 8150, 1.9, 'Leningrad', 1250, 262), (8500, 10690, 1.07, 'Königsberg', 897, 475)]}      # (from, to, px a km, a town and where it stands on the picture: note 308, the camera shows what the scene is about and no more)
RIDES = {'alter_rebbe': [(0, 750), (186, 1930), (4265, 6880), (10113.1, 15062)], 'mitteler_rebbe': [(1504.1, 2526)], 'frierdiker_rebbe': [(0, 2316), (5515.4, 7519)]}; LOCK = {'alter_rebbe': 5400}; PACED = {'alter_rebbe': [(2496, 5414, 5734), (3233, 5760, 6080), (3969, 6177, 6384), (4117, 6559, 6745), (4265, 6880, 7206), (5656, 7950, 8340), (7047, 8489, 8669), (7508, 8826, 9006), (7968, 11823, 12180), (9040.6, 14530, 14890), (10113.1, 15062, 15430), (11185.6, 16900, 17330)], 'mitteler_rebbe': [(1504.1, 2526, 2750), (1621.4, 3144, 3368)], 'frierdiker_rebbe': [(5515.4, 7519, 7850)]}
EVEN = {'mitteler_rebbe': [(531, 1137, 531, 1136), (3410, 3879, 3411, 3930)], 'tzemach_tzedek': [(1465, 1674, 1465, 1930), (3490, 3854, 3470, 3930)], 'frierdiker_rebbe': [(2317, 2708, 2316, 3000)]}      # (a ride over several towns without a stop, one pace on the picture: the frames it had, the frames it gets)      # (LOCK: what is before it is approved and never changes. PACED: a ride's start on his way, and the frames it goes from and to, at one even pace on the picture; Film.setout)
ENDS2 = {'alter_rebbe': [('Reb Mendel goes on', 7954)]}; LATER = {'alter_rebbe': [(6155, 6320, 6384)]}; KNOTS = {'alter_rebbe': [[(7929, '1777-06-07'), (8340, '1778-01-30'), (8482, '1783-03-01'), (8688, '1783-08-10')],
   [(10342, '1793-01-23'), (10415, '1793-01-24'), (10450, '1795-10-20'), (10490, '1795-10-24'), (10582, '1795-10-26')], [(11830, '1798-10-04'), (11934, '1798-10-05'), (12236, '1798-10-09'), (12440, '1798-11-05'), (13051, '1798-11-07'), (13280, '1798-11-26')]]}; STAY = {'alter_rebbe': [(10646, 10800, 10830), (11131, 11800, 11801), (14056, 14495, 14530)]}; MONTHS = {'alter_rebbe': [['1798-10-05', '1798-11-26']]}      # (a caption's end; days the clock runs through evenly, from the first to the last)
YEARS = {'alter_rebbe': [(0, 18010), (21600, 22346)], 'mitteler_rebbe': [(0, 9999)], 'tzemach_tzedek': [(0, 9999)], 'maharash': [(0, 9999)], 'rashab': [(0, 3300)], 'frierdiker_rebbe': [(2300, 99999)]}; PINS = {'alter_rebbe': [('The Alter Rebbe sets out for', '1777-05-09'), ('At the Ottoman border', '1777-06-02'), ('Reb Mendel goes on', '1777-06-07')]}; MOVED = {'alter_rebbe': [('The Alter Rebbe founds Chassidus Chabad', 3600, '1772-01-08', 3973), ('The Tzemach Tzedek marries', 17620, '1803-11-19', 18080)]}; TOLD = {'alter_rebbe': [('In his cell', 12440), ('The prince has houses built', 16900), ('As the French close in', 19000)], 'mitteler_rebbe': [('The Mitteler Rebbe leaves Kremenchug', 531), ('The Mitteler Rebbe goes to the Alter', 3411)], 'rashab': [('With the German army', 4282)]}      # (Film.stand)
_hy = lambda d: heb(int(d) * 86400000)[2]; _cy = lambda d: int(str(np.datetime64(int(d), 'D'))[:4])
INTO = {'rr1930': [(8060, 8724)]}           # (over the ocean to New York, 1929)
BEHIND = {('rr1930', 'Toronto'): 'date', **{('alter_rebbe', n): 'caption' for n in ('Mezhibuzh', 'Shklov', 'Mohilev ', 'Slutzk', 'Homel', 'Bychov', 'Bobruisk', 'Brody', 'Lemberg', 'Ostroh', 'Dubno', 'Berditchev', 'Lutzk')}}      # (towns the camera's move takes past the caption: they go by behind it and out at the edge, instead of fading in the middle of the picture; note 301)
NUDGE = {'Horodok': -15, 'Polotzk': 20}                        # (px: a name over its dot a little to one side, clear of his line; note 303)
QUICK = {'alter_rebbe': [(600, 868, .45)]}   # (from, to: the clip's own frames, how long they last): from his birth to nine years old
THRU = {'rr1930': [(6873, 0.6), (7483, 0.6)]}     # (through Europe to the ship)
ONLYSEE = {'alter_rebbe': [(10166, 22346)], 'mitteler_rebbe': [(-1, 4853)], 'tzemach_tzedek': [(-1, 5191)], 'maharash': [(-1, 1802)], 'rashab': [(-1, 10334)], 'frierdiker_rebbe': [(-1, 10700)]}      # (from, to: no old view counts here, only those of SEE)
SKIP = {'alter_rebbe': [12123, 14626, 15366, 17017], 'mitteler_rebbe': [3556], 'tzemach_tzedek': [228, 1507, 3659], 'paris': [552], 'rr1930': [7402]}
ENDS = {'The Alter Rebbe is born': 606, 'The Alter Rebbe is arrested in Liozna and taken': 12222}      # (a caption that ends sooner, by hand, frame of its clip: Mezhibuzh went by through its letters)
HAND = {'alter_rebbe': [('The Alter Rebbe is born', 0, -50)], 'frierdiker_rebbe': [('The Rebbe marries', -300, -112)], 'tzemach_tzedek': [('The government calls', 0, -60), ('For the three months of the asifa', 0, 130), ('The Rebbe Maharash is born', -62, 0), ('The Rebbe Rashab is born', -62, 0)], 'maharash': [('The Rebbe Rashab marries', -62, 0)], 'rashab': [('The Frierdiker Rebbe marries', -62, 0)]}      # (by hand, px on the picture: in the view that has this caption all moves so much; Warsaw and POLAND come out from under the caption of the wedding, Mezhibuzh from under the first caption of all, and Lubavitch, which he leaves for Peterburg, from that of 1843, under which POLAND went off and came back; and Minsk out from under the long caption on Tomchei Tmimim, in the view of Lubavitch from 1829 to 1897; and Peterburg in 1843 lower, so that RUSSIAN EMPIRE has room above and beside it and does not hang on the picture's edge; and the views of 1928 further east, with Warsaw in the middle, so that more of the Soviet Union is in the picture and its name need not stand on the border)
PARTS = 'alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe rr1930 poland france chicago paris'.split()   # the pieces in order
NONAME = {'Brindisi', 'Le Havre', 'Azores', 'Madeira', 'Bermuda'}                                      # only where he changed ships: no name (the owner)
SMALL = {'Alexandria', 'Cairo'}; PUSH_N = 90
ALSO = {'alter_rebbe': [('Orel', 15210.8)], 'rr1930': [('Cairo', 2046.4, 270)]}                              # he turns south there in October 1812; the line ran up to a point with no dot and no name
SHIPS = ('Serpa Pinto', 'Drottningholm', 'Île de France', 'Ile de France', 'Mauretania')
# towns of Eretz Yisroel he did not stop in, so the map there is not bare
YISROEL = [('Chaifa', 34.992, 32.815), ('Akko', 35.076, 32.925), ('Shechem', 35.262, 32.221), ('Yericho', 35.455, 31.857), ('Aza', 34.462, 31.504), ('Be’er Sheva', 34.791, 31.243), ('Beis She’an', 35.499, 32.497)]
def unhook(P, d, keep=None, ratio=.45, most=45.):
    """a road without its hairpins: where it runs off to a place and comes back beside itself, straight on (both ways the same line).
    keep: towns on the map; a line that goes into one of them and out again stays"""
    P, d = np.asarray(P, float), np.asarray(d, float)
    for _ in range(12):
        q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
        if len(P) < 5 or q[-1] < 12: break
        u = np.linspace(0, q[-1], max(8, int(q[-1] / .5))); X = np.stack([np.interp(u, q, P[:, 0]), np.interp(u, q, P[:, 1])], 1); h = u[1]; best = None
        for n in range(int(4 / h), min(len(u) - 1, int(most / h)), max(1, int(.5 / h))):
            e = np.hypot(*(X[n:] - X[:-n]).T); m = e < ratio * n * h
            if m.any() and keep is not None:                           # (the far end of the hook, and is it a town?)
                for i in np.nonzero(m)[0]:
                    c = X[i:i + n + 1]; z = c[int(np.argmax(np.hypot(*(c - (c[0] + c[-1]) / 2).T)))]; m[i] = np.hypot(*(keep - z).T).min() > 4
            if m.any(): i = int(np.argmin(np.where(m, e, 9e9))); gain = n * h - e[i]; best = max(best or (0,), (gain, i, n))
        if best is None or best[0] < 2.5: break
        i, j = best[1], best[1] + best[2]; r = int(3 / h); i, j = max(0, i - r), min(len(u) - 1, j + r); a, b = X[i], X[j]; L = np.hypot(*(b - a)) * .4; t0, t1 = X[i] - X[max(0, i - 3)], X[min(len(u) - 1, j + 3)] - X[j]
        t0, t1 = (v / max(1e-6, np.hypot(*v)) * L for v in (t0, t1)); w = np.linspace(0, 1, 16)[:, None]; C = (1 - w) ** 3 * a + 3 * w * (1 - w) ** 2 * (a + t0) + 3 * w * w * (1 - w) * (b - t1) + w ** 3 * b
        k0, k1 = q < u[i], q > u[j]; P = np.vstack([P[k0], C, P[k1]]); d = np.r_[d[k0], np.interp(u[i] + (u[j] - u[i]) * w[:, 0], q, d), d[k1]]
    return P, d
def last(s):
    """what the next piece needs of this one: where his dot stands at its end"""
    os.makedirs(f'{at.D}/last', exist_ok=True); n = len(s.date) - 1; c = s.dcol[n]
    L = [(np.round(np.asarray(P, float)[flow_thin(P)], 2).tolist(), m, q, next(t['go'] for t in reversed(s.trip) if t['go'] + s.GO > n) - n - 1) for P, m, q, a in s.lines(n) if a > .01] if any(t['go'] + s.GO > n for t in s.trip) else []
    json.dump({'area': s.area, 'date': int(s.date[n]), 'dot': [float(v) for v in (s.at_d(s.dist[n])[0] if len(s.pd) > 1 else s.path[0])], 'col': '#%02x%02x%02x' % tuple(int(round(v)) for v in c), 'lines': L}, open(f'{at.D}/last/{s.clip}.json', 'w'))
def flow_thin(P): P = np.asarray(P, float); return Film.thin(P, .15)
REBBE = '#1f4f96'                                                        # the Rebbe's own colour, wherever he is apart from the Frierdiker Rebbe
APART = ('france', 'paris')                                              # the pieces whose traveller is the Rebbe
BREAK = {'rr1930': (39, 50)}                                             # a leg that begins a new journey though the stay before it was short: he had settled in Chicago till after Pesach (note 239); he sails home
def skia_rgb(h): c = ROUTE if not h else None; return np.array([skia.ColorGetR(ROUTE), skia.ColorGetG(ROUTE), skia.ColorGetB(ROUTE)] if not h else [int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def dashes(P, sc, scr, gap, long):
    """a ship's or a flight's line: dashes that stand still on the map (note 230), a new one growing between two as the camera nears. P: the way in km from its start; scr: km to the picture; gap, long: px"""
    P = np.asarray(P, float); r = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; e = r[-1]; L = 2. ** math.ceil(math.log2(gap / sc)); g = ease((L * sc - 1.375 * gap) / (.625 * gap)); h = long / 2 / sc; Q = scr(P); on = (np.abs(Q - (960, 540)) < (1030, 610)).all(1); p, part = skia.Path(), skia.Path()
    k = np.arange(0, int(e / L) + 1); C = scr(np.stack([np.interp(k * L, r, P[:, i]) for i in (0, 1)], 1)); see = (np.abs(C - (960, 540)) < (1010, 590)).all(1)
    for j in k[see]:
        w = h * (g if j % 2 else 1)
        if w <= 0 or (j % 2 and g < .02): continue
        a, b = max(0, j * L - w), min(e, j * L + w); u = np.linspace(a, b, 5); D = scr(np.stack([np.interp(u, r, P[:, i]) for i in (0, 1)], 1)); (part if j % 2 else p).addPoly([skia.Point(float(x), float(y)) for x, y in D], False)
    return p, part, g
class Film:
    def spot(s, p): return np.array(pc.ll2(*PLACE[p['name']], s.area), float).ravel() if p['name'] in PLACE else s.km(p['xy'])[0]
    def __init__(s, clip, area=None):
        s.C = C = json.load(open(f'{J}out/{clip}_clip.json')); cues.first(C, clip); F = {q['name']: q for q in json.load(open(J + 'frames.json'))}[C['canvas']]; area = area or ('west' if 'merc' in F['proj'] or C['frames']['date'][0] > -1275000000000 else 'east'); s.a = at.Atlas(area); s.area = area; s.M = json.load(open(f'{J}out/{C["canvas"]}.json'))
        T = Transformer.from_crs('EPSG:4326', F['proj'], always_xy=True); I = Transformer.from_crs(F['proj'], 'EPSG:4326', always_xy=True); x0, y0 = T.transform(*F['center']); s.k = F['k']; same = pc.PROJ[area].replace(' +datum=WGS84', '') in F['proj']
        W, H = F.get('W', 1920), F.get('H', 1080)
        def km(P):                                                   # the clip's map px to the atlas's km
            P = np.asarray(P, float).reshape(-1, 2); X, Y = (P[:, 0] - W / 2) / s.k * 1000 + x0, y0 - (P[:, 1] - H / 2) / s.k * 1000
            if same: return np.stack([X / 1000, -Y / 1000], 1)
            lo, la = I.transform(X, Y); return np.stack(pc.ll2(lo, la, area), 1)
        s.km = km; s.path = km(C['path']); s.pd = np.array(C['pathd']); s.cam = np.array([(c + [0])[:4] if len(c) < 4 else c[:4] for c in C['frames']['cam']], float); s.ck = km(s.cam[:, :2]); s.sc = s.cam[:, 2] * s.k; s.date = np.array(C['frames']['date'], np.int64); s.dist = np.array(C['frames']['dist'], float); s.clip = clip
        s.S = json.load(open(f'{at.D}/{area}/states/states.json')); s.S0 = np.array([np.datetime64(a, 'ms').astype(np.int64) for a, _, _ in s.S], float); s._st = {}; s._own = {}; s._day = {}; s._cap, s._w = {}, {}
        for n, d, *h in ALSO.get(clip, ()):                            # (a stop the clip's own list left out; a number: the ride ends there and another begins, else the line's turn is smoothed away short of the town; the two halves are rides n and n + 1 of rides.WAY)
            if h: k = next(k for k, g in enumerate(C['legs']) if g['d0'] < d < g['d1']); g = C['legs'][k]; C['legs'][k:k + 1] = [dict(g, d1=d), dict(g, d0=d)]; w = list(C.get('leg_was') or range(len(C['legs']) - 1)); w[k:k + 1] = [h[0], h[0] + 1]; C['leg_was'] = w
            if not any(p['name'] == n for p in C['places']): x, y = (float(np.interp(d, C['pathd'], [q[k] for q in C['path']])) for k in (0, 1)); C['places'].append({'name': n, 'xy': [x, y], 'visits': [d], 'key': False, 'small': True, 'imp': 11, 'x': x, 'y': y})
        ren = C.get('rename') or {}; tier = C.get('town_tier') or {}; seen = set(); s.T = []
        for p in C.get('places') or []: s.T.append((ren.get(p['name'], p['name']), *s.spot(p), 'town' if p['name'] in SMALL else 'place', p)); seen.add(ren.get(p['name'], p['name']))
        for x, y, n, r in [*(C.get('towns_add') or []), *s.M['towns']]:
            n = ren.get(n, n)
            if n not in seen and any(np.hypot(*(km([x, y])[0] - t[1:3])) < 7 for t in s.T if t[3] == 'place'): continue      # (the same town under its other name: Peterburg beside Leningrad)
            if n not in seen and n not in NONAME and (clip, n) != ('rr1930', 'Toronto'): seen.add(n); s.T.append((n, *(np.array(pc.ll2(*PLACE[n], area), float).ravel() if n in PLACE else km([x, y])[0]), tier.get(n, 'town' if n in ('Vilna', 'Warsaw', 'Kiev') else 'town'), r))
        s.T += [(n, *np.array(pc.ll2(lo, la, area), float).ravel(), 'town', 6) for v in FLY.get(clip, {}).values() for n, lo, la in v if n not in seen]
        if area == 'west': s.T += [(n, *pc.ll2(lo, la, area), 'town', 6) for n, lo, la in YISROEL if n not in seen]
        s.before()
        if clip == 'rr1930': C['others'] = []                          # (the Rebbe goes along as far as Italy: the caption says it; his dot was left standing in Brindisi, note 229)
        s.rides()
        if clip in APART: C.setdefault('others', []); C['others'].append(dict(f0=0, f1=1e9, at=np.array(next(t[1:3] for t in s.T if t[0] == 'New York'), float), segs=[], stay=True))      # (the Frierdiker Rebbe, in New York all the while; note 251)
        s.pace()
        s.N = [(a, b, t, *pc.ll2(lo, la, area), sz, ls, *w) for a, b, t, lo, la, sz, ls, *w in co.NAMES]; import warnames, landways; s.mv = {**landways.moving(s), **warnames.moving(s)}      # (mv: the armies' names of the Civil War, which drift with their land)
        s.vis2 = [(g['fa'], g['fb'], *P) for o in s.C.get('others') or [] for g in o['segs'] if g['fb'] > g['fa'] for P in (g['pts'][0], g['pts'][-1])]
        f_ = f'{at.D}/{area}/tchum.pkl'; s.tch = [(np.datetime64(q, 'ms').astype(np.int64), {k: at.path(v) for k, v in r.items()}) for q, r in pickle.load(open(f_, 'rb'))] if os.path.exists(f_) else []; s.tchraw = {(np.datetime64(q, 'ms').astype(np.int64), k): [np.asarray(l, float) for g in v for l in g if len(l) > 1] for q, r in (pickle.load(open(f_, 'rb')) if s.tch else []) for k, v in r.items()}; s.tch += [(np.datetime64('1915-08-19', 'ms').astype(np.int64), None)] if s.tch else []
        import fronts as fr, civil; s.fronts = [fr.Front(w, s.date) for w in FRONTS.get(clip, [])]; s.war = civil.Front(s.date, clip, s.date) if area == 'east' else None
        import push; s.push = [q for q in (push.Push(s, d, w) for d, w in (co.PUSH if area == 'east' else ())) if q.f0 < 10 ** 8 and q.R]
        if os.environ.get('MAPONLY'): return
        t0 = __import__('time').time(); s.plan(); print('names planned', round(__import__('time').time() - t0, 1), flush=True)
    def even(s):
        """the year from his coming to Rostov to the autumn of 1916 goes by at one swelling pace: where the Civil War is let in (cues.war) the date went from May to August 1916 in two frames. The Civil War keeps the clock it was drawn with (date_war)"""
        s.date_war = s.date
        if s.clip != 'rashab': return
        i = int(np.searchsorted(s.date, np.datetime64('1916-07-20', 'ms').astype(np.int64))); a, b = i - 95, i + 95; D = s.date.astype(float); u = np.arange(b - a + 1) / (b - a); m = (D[b + 10] - D[b]) / 10 * (b - a)
        s.date = s.date.copy(); s.date[a:b + 1] = np.round(D[a] + (D[b] - D[a]) * u * u * (3 - 2 * u) + m * u * u * (u - 1)).astype(np.int64)
    PACE, SEA, PAN = 240, 480, 300                                     # px a second on the picture: his dot on land, his dot over the ocean, the camera by itself
    def rides(s):
        """his ways along the railways and roads of the time (rides.py, survey.py) in place of the old lines, eased onto the towns' dots at both ends"""
        import rides as rd; G = s.C['legs']; V = [(d, s.spot(p)) for p in s.C.get('places') or [] for d in p['visits']]; R = {}
        def get(k):
            v = rd.way(s.clip, (s.C.get('leg_was') or range(len(G)))[k])
            if v is None: return None
            v = np.array(v, float); return np.stack(pc.ll2(v[:, 0], v[:, 1], s.area), 1)
        for k in range(len(G)):
            P = get(k)
            if P is not None: R[k] = P
        for k, (back, lo, la) in THROUGH.get(s.clip, {}).items():        # (a ride the old roads took past a town: into it, and on by the very road of the ride that starts or ends there)
            leg = lambda j: s.path[(s.pd >= G[j]['d0'] - 1e-6) & (s.pd <= G[j]['d1'] + 1e-6)]; P, B = leg(k), leg(back); t = np.array(pc.ll2(lo, la, s.area), float).ravel(); B = B[::-1] if np.hypot(*(B[-1] - t)) < np.hypot(*(B[0] - t)) else B; turn = np.hypot(*(P[0] - B[-1])) < np.hypot(*(P[-1] - B[-1])); P = P[::-1] if turn else P
            r = np.hypot(*(P - t).T); n = int(r.argmin()); i = n - int(np.argmax(r[:n + 1][::-1] > 9)); u = np.linspace(0, 1, 14)[1:-1, None]; e = B[0] - P[i]; c = P[i] + (P[i] - P[i - 1]) / max(1e-6, np.hypot(*(P[i] - P[i - 1]))) * np.hypot(*e) * .45; P = np.vstack([P[:i + 1], (1 - u) ** 2 * P[i] + 2 * u * (1 - u) * c + u * u * B[0], B]); R[k] = P[::-1] if turn else P
        for k, v in FLY.get(s.clip, {}).items():
            from pyproj import Geod; g = Geod(ellps='WGS84'); inv = pc.tr(s.area)[1]; m = (s.pd >= G[k]['d0'] - 1e-6) & (s.pd <= G[k]['d1'] + 1e-6); e = s.path[m]; q = [inv.transform(x * 1000, -y * 1000) for x, y in (e[0], e[-1])]; q = [q[0], *[(lo, la) for _, lo, la in v], q[1]]
            P = np.array([x for a, b in zip(q, q[1:]) for x in [a, *g.npts(*a, *b, 120)]] + [q[-1]]); R[k] = np.stack(pc.ll2(P[:, 0], P[:, 1], s.area), 1)
        s.new = sorted(R); path, pd = [], []
        for k, g in enumerate(G):
            m = (s.pd >= g['d0'] - 1e-6) & (s.pd <= g['d1'] + 1e-6); old = s.path[m]; od = s.pd[m]
            if k in R:
                P = R[k]; e = []
                for d, i, nb in ((g['d0'], 0, k - 1), (g['d1'], -1, k + 1)):
                    t = min(V, key=lambda q: abs(q[0] - d), default=(9e9, None)); e.append((t[1] if abs(t[0] - d) < 1 else (P[i] + R[nb][-1 - i if i == 0 else 0]) / 2 if nb in R and abs(G[nb]['d1' if i == 0 else 'd0'] - d) < 1e-3 else P[i] if nb < 0 or nb >= len(G) else old[i]) - P[i])
                q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L = q[-1]
                for v, u in ((e[0], q), (e[1], L - q)): w = min(max(4., 7 * np.hypot(*v)), L * .5); x = np.clip(1 - u / w, 0, 1); P = P + np.outer(x * x * (3 - 2 * x), v)
                q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; old, od = P, g['d0'] + q / q[-1] * (g['d1'] - g['d0'])
            if g.get('mode') in ('wagon', 'road', 'rail') and not (s.area == 'west' and (np.abs(old - pc.ll2(33.5, 31.3, 'west')) < 420).all(1).any()): old, od = unhook(old, od, np.array([t[1:3] for t in s.T], float), ratio=.45 if k not in R else .28)
            path.append(old); pd.append(od)
        if path: s.path, s.pd = np.concatenate(path), np.concatenate(pd)
        for k, a, b in PASS.get(s.clip, ()):                           # (a call at a harbour, in and straight out again: past it, out at sea)
            d = G[list(s.C.get('leg_was') or range(len(G))).index(k)]['d1']; i, j = np.searchsorted(s.pd, [d + a, d + b]); P = s.path; A, Z = P[i], P[j]; t0, t1 = A - P[i - 2], P[j + 2] - Z; L = np.hypot(*(Z - A)) * .42; w = np.linspace(0, 1, 60)[:, None]
            C = (1 - w) ** 3 * A + 3 * w * (1 - w) ** 2 * (A + t0 / np.hypot(*t0) * L) + 3 * w * w * (1 - w) * (Z - t1 / np.hypot(*t1) * L) + w ** 3 * Z; s.path = np.vstack([P[:i], C, P[j + 1:]]); s.pd = np.r_[s.pd[:i], np.linspace(s.pd[i], s.pd[j], 60), s.pd[j + 1:]]
        import glob; Q = [np.stack(pc.ll2(*np.array(json.load(open(p)), float).T, s.area), 1) for p in sorted(glob.glob(f'{at.D}/rides/*.json'))]
        for o in s.C.get('others') or []:                            # (another's journey: each stretch on the ride that joins the same two towns, turned round if need be)
            o['at'] = s.km(o['at'])[0]
            for g in o['segs']:
                P = s.km(g['pts']); d = lambda a, b: np.hypot(*(a - b)); L = np.hypot(*np.diff(P, axis=0).T).sum()
                c = min((max(d(q[0], P[0]), d(q[-1], P[-1])), i, q) for i, q in enumerate([*Q, *[q[::-1] for q in Q]])) if L > 50 else (99,)
                if c[0] < 12:
                    q = c[2]; r = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
                    for v, u in ((P[0] - q[0], r), (P[-1] - q[-1], r[-1] - r)): x = np.clip(1 - u / max(4., 7 * np.hypot(*v)), 0, 1); q = q + np.outer(x * x * (3 - 2 * x), v)
                    P = q
                g['pts'] = P; g['cum'] = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
        import flow; s.raw = (s.path, s.pd); flow.film(s)
    def pace(s):
        """the clip's own time stretched where he or the camera goes faster than the one pace of the film, and nowhere else: everything (camera, dates, captions) stretches with it"""
        n = len(s.date); keep = cues.before(s, n); import camera; s.ck, s.sc = camera.calm(s.ck, s.sc); at_ = np.array([s.at_d(d)[0] for d in s.dist]) if len(s.pd) > 1 else np.repeat(s.path[:1], n, 0); sc = s.sc; v = np.hypot(*np.diff(at_, axis=0).T) * sc[1:] * 60
        sea = np.zeros(n - 1, bool); G_ = s.C['legs']
        for g in s.C['legs']:
            if g['mode'] in ('sea', 'air'): sea |= (s.dist[1:] > g['d0']) & (s.dist[1:] <= g['d1'])
        cam = np.hypot(*np.diff(s.ck, axis=0).T) * sc[1:] * 60 + np.abs(np.diff(np.log(sc))) * 60 * 420
        from scipy.ndimage import gaussian_filter1d as gf, maximum_filter1d as mx
        x = np.maximum(v / np.where(sea, s.SEA, s.PACE), cam / np.where(sea, 330, s.PAN))
        if s.clip in OPEN: a, b = (np.datetime64(q, 'ms').astype(np.int64) for q in OPEN[s.clip]); q = np.asarray(s.date).astype(np.int64)[1:]; x = np.where((q > a) & (q < b), cam / 350, x)
        for o in s.C.get('others') or []:
            for g in o['segs']:
                a, b = int(g['fa']), int(min(g['fb'], n - 1))
                if b > a + 1 and a >= 0:                             # (only while he is on the picture)
                    t = (np.arange(a, b) - g['fa']) / (g['fb'] - g['fa']); u = g['cum'][-1] * t * t * (3 - 2 * t); p = np.stack([np.interp(u, g['cum'], g['pts'][:, i]) for i in (0, 1)], 1); see = (np.abs(p - s.ck[a:b]) * sc[a:b, None] < [1040, 640]).all(1); x[a:b] = np.maximum(x[a:b], see * g['cum'][-1] * 6 * t * (1 - t) / (g['fb'] - g['fa']) * 60 * sc[a:b] / s.PACE)
        x = gf(mx(x, 9), 7, mode='nearest'); dt = (1 + x ** 6) ** (1 / 6) * keep[1:]
        halt = []                                                      # (raw frame, frames he stands there)
        for k, w in FLY.get(s.clip, {}).items():                       # (down, a full stop of a quarter of a second, and up again; the plane slows over its last 60 px and gathers way again, and the camera glides on; note 264)
            for _, lo, la in w:
                r = np.hypot(*(at_ - np.array(pc.ll2(lo, la, s.area), float).ravel()).T) * sc; on = (s.dist > G_[k]['d0']) & (s.dist < G_[k]['d1']); r = np.where(on, r, 1e9); i = int(r.argmin()); halt.append((i, 16)); q = np.clip((r[1:] + r[:-1]) / 2 / 60, 0, 1); dt = dt / np.maximum(.22, np.sqrt(q))
        for g, h in zip(G_, G_[1:]):                                   # (a stay of months or years that went by in a second or two: he is seen to stay, and the line of the way there goes before he sets out again; note 169)
            i = np.nonzero(np.abs(s.dist - g['d1']) < .3)[0]
            if len(i) > 2 and (s.date[i[-1]] - s.date[i[0]]) / 86400000 >= s.AWAY and dt[i[0]:i[-1]].sum() < 190: dt[i[0]:i[-1]] *= 190 / max(1, dt[i[0]:i[-1]].sum())
        for a, b, k in QUICK.get(s.clip, ()): f = np.arange(len(dt)); w = np.clip(np.minimum((f - a) / 25., (b - f) / 25.), 0, 1); dt = dt * k ** (w * w * (3 - 2 * w))      # (years in which nothing is told go by quicker)
        s.stretch = dt; T = np.r_[0, np.cumsum(dt)]; idx = np.arange(n, dtype=float)
        for i, w in sorted(halt, reverse=True): T = np.r_[T[:i + 1], T[i:] + w]; idx = np.r_[idx[:i + 1], idx[i:]]
        m = int(round(T[-1])) + 1; x = np.linspace(0, T[-1], m); f = np.interp(x, T, idx); fc = f
        for i, w in halt: c = np.interp(i, idx, T) + w / 2; u = np.clip(1.6 - np.abs(x - c) / 170, 0, 1); u = u * u * (3 - 2 * u); fc = fc * (1 - u) + gf(fc, 34, mode='nearest') * u
        s.f_old = f
        for k in ('cam', 'ck'): a = getattr(s, k); setattr(s, k, np.stack([np.interp(fc, np.arange(n), a[:, i]) for i in range(a.shape[1])], 1))
        s.sc = np.exp(np.interp(fc, np.arange(n), np.log(sc))); s.dist = np.interp(f, np.arange(n), s.dist)
        # (the old camera's path was written down to a hundredth of its map's pixel: close in, the whole picture hopped a third of a pixel at a time instead of gliding)
        s.ck, s.sc, s.cam[:, 3] = camera.soft(s.ck, s.sc, s.cam[:, 3]); s.cam[:, 2] = s.sc / s.k; s.dist = gf(s.dist, 5, mode='nearest')
        if not os.environ.get('NOROOM'): s.room(lambda q: float(np.interp(q, idx + np.arange(len(idx)) * 1e-9, T)))
        s.date = np.interp(f, np.arange(n), s.date.astype(float)).astype(np.int64); s.even(); to = lambda q: float(np.interp(q, idx + np.arange(len(idx)) * 1e-9, T)) if q < n else q + T[-1] - n + 1
        for q in s.C['captions']: q['f0'], q['f1'] = to(q['f0']), to(q['f1'])
        for o in s.C.get('others') or []:
            for q in [o, *o['segs']]:
                for k in ('f0', 'f1', 'fa', 'fb', 'l1'):
                    if k in q: q[k] = to(q[k])
        s.to = to; cues.after(s)
        for q in s.C['captions']: q['f1'] = min(q['f1'], next((e for t, e in ENDS.items() if q['text'].startswith(t)), q['f1']))
        s.setout(); s.stand(); s.trips(); s.days(n)
    def setout(s):
        """a caption that tells of a ride comes up as his dot starts to move, not a second before it (note 330). RIDES: (where the ride starts on his way, the frame it starts at now); its caption comes with it and stays up as long as before"""
        for d0, f in RIDES.get(s.clip, ()):
            g = next(g for g in s.C['legs'] if abs(g['d0'] - d0) < .5)
            for e in (.02, .8):                                         # (.8: where the ride before left him a few steps past the town)
                m = np.nonzero((s.dist > g['d0'] + e) & (s.dist < g['d1'] - .02))[0]; a, b = int(m[0]) - 1, int(m[-1]) + 2; q = min((q for q in s.C['captions'] if a - 120 < q['f0'] <= a), key=lambda q: a - q['f0'], default=None)
                if q: break
            old = s.dist.copy(); assert f <= a, (d0, f, a); s.dist[f:f + b - a] = old[a:b]; s.dist[f + b - a:b] = old[b]; q['f1'] = min([q['f1'] + f - q['f0']] + [o['f0'] for o in s.C['captions'] if o['f0'] > q['f0']]); q['f0'] = float(f)
        for d0, a, b in PACED.get(s.clip, ()):                          # (on the picture he goes as fast at the end as at the start, whatever the camera does; easing off over half a second at each end)
            g = next(g for g in s.C['legs'] if abs(g['d0'] - d0) < .5); t = np.arange(a, b) + .5; v = np.clip(np.minimum(t - a, b - t) / 34, 0, 1); v = v * v * (3 - 2 * v) / s.sc[a:b]; m = np.nonzero((s.dist > g['d0'] + .02) & (s.dist < g['d1'] - .02))[0]
            lo, hi = max(min(a, int(m[0])), LOCK.get(s.clip, 0)), max(b, int(m[-1])); q = [x for x in PACED[s.clip] if abs(x[0] - g['d1']) < .5]; hi = max(hi, q[0][1]) if q else hi
            s.dist[lo:a + 1] = g['d0']; s.dist[a + 1:b + 1] = g['d0'] + (g['d1'] - g['d0']) * np.cumsum(v) / v.sum(); s.dist[b:hi] = g['d1']
        for u, w, a, b in EVEN.get(s.clip, ()):
            d0, d1 = float(s.dist[u]), float(s.dist[w]); t = np.arange(a, b) + .5; v = np.clip(np.minimum(t - a, b - t) / 34, 0, 1); v = v * v * (3 - 2 * v) / s.sc[a:b]; s.dist[min(a, u):a + 1] = d0; s.dist[a + 1:b + 1] = d0 + (d1 - d0) * np.cumsum(v) / v.sum(); s.dist[b:max(b, w) + 1] = d1
        for t, f in TOLD.get(s.clip, ()): q = next(q for q in s.C['captions'] if q['text'].startswith(t)); q['f0'], q['f1'] = float(f), f + q['f1'] - q['f0']      # (TOLD: a caption that comes at another frame and stays as long)
        for t, f in ENDS2.get(s.clip, ()): q = next(q for q in s.C['captions'] if q['text'].startswith(t)); q['f1'] = float(f)
    def stand(s):
        """the year stands still while a caption is up: it is the year of what the caption tells, and it goes on when the words go (notes 328, 329). MOVED: a caption set to other frames, with the day it stands on"""
        r = YEARS.get(s.clip)
        if not r: return
        D = s.date.astype(float); K = s.C['captions']; day = 86400000.; ms = lambda d: float(np.datetime64(d, 'ms').astype(np.int64)); O = D.copy()
        for t, f0, d, back in MOVED.get(s.clip, ()):                    # (from its new start the days run on evenly to the frame `back`, where the old clock is met again)
            q = next(q for q in K if q['text'].startswith(t)); L = q['f1'] - q['f0']; q['f0'], q['f1'] = f0, f0 + L; O[f0:back] = np.linspace(ms(d), D[back], back - f0, endpoint=False)
        D = O.copy(); P = {t: ms(d) for t, d in PINS.get(s.clip, ())}      # (PINS: where the months run, a caption and the month it stands in)
        for i, q in enumerate(K):
            v = next((v for t, v in P.items() if q['text'].startswith(t)), None)
            if v is None: continue
            a, b = int(q['f0']), int(q['f1']) - 25; n_ = K[i + 1]['f0'] if i + 1 < len(K) else 1e9; b = int(n_) if n_ - b < 30 else b; c = b if b == int(n_) else b + 150
            D[a:b] = v; D[b:c] = np.linspace(v, O[c], c - b, endpoint=False)
        for i, q in enumerate(K):
            a, b = int(q['f0']), int(q['f1']) - 25
            if not any(v[0] <= a < v[1] for v in r) or any(q['text'].startswith(t) for t in P): continue
            z = float(int(O[a] // day)); h = z
            while _hy(h + 1) == _hy(z) and _cy(h + 1) == _cy(z): h += 1
            end = h * day + day / 2
            if O[b] <= end: continue
            j = a + int(np.argmax(O[a:b + 1] > end)); c = int(min(len(O) - 1, K[i + 1]['f0'] if i + 1 < len(K) else b + 150, b + 150 if i + 1 >= len(K) or not any(m[1] == int(K[i + 1]['f0']) for m in MOVED.get(s.clip, ())) else 10 ** 9)); v = b + 40 + int(np.argmax(np.diff(s.dist[b + 40:c + 1]) * s.sc[b + 40:c] > .1)) if c > b + 41 else c; c = v if v > b + 40 else c; D[j:b] = end; D[b:c] = np.linspace(end, O[c], c - b, endpoint=False)
        for a, b, c in LATER.get(s.clip, ()): D[a:c] = np.linspace(O[a], O[b], c - a)      # (LATER: from a the clock goes slower and is at c where it was at b)
        for k in KNOTS.get(s.clip, ()): a, b = k[0][0], k[-1][0]; D[a:b] = np.interp(np.arange(a, b), [q[0] for q in k], [ms(q[1]) for q in k])
        for a, b, c in STAY.get(s.clip, ()): D[a:b] = D[a]; D[b:c] = np.linspace(D[a], D[c], c - b, endpoint=False)      # (STAY: the day of frame a stands to b and has caught up at c)
        s.date = np.maximum.accumulate(D).astype(np.int64)
    def room(s, to):
        """the camera a little aside where it stands, so that no country's name is at the picture's edge (tools/room.py finds by how much); it goes there with the camera's own moves"""
        f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'room.json'); R = json.load(open(f)).get(s.clip) if os.path.exists(f) else None
        if R and not os.environ.get('NOROOM_HAND'): R = [[a, b, x + sum(q[1] for q in w), y + sum(q[2] for q in w), k] for a, b, x, y, k in R for w in [[q for q in HAND.get(s.clip, ()) for c in s.C['captions'] if c['text'].startswith(q[0]) and a == next((g[0] for g in R if to(c['f0']) <= g[1] and g[0] <= to(c['f1'])), -1)]]]
        if not R or not any(q[2:] != [0, 0, 1] for q in R): return
        import camera; s.ck, s.sc, s.cam[:, 3], s.moves = camera.glide(s.ck, s.sc, s.cam[:, 3], R, [h for h in HOLD.get(s.clip, ()) if not any(a < h[0] < b for a, b in ONLYSEE.get(s.clip, ()))], [*SKIP.get(s.clip, ()), *(v[0] for v in R for a, b in ONLYSEE.get(s.clip, ()) if a < v[0] < b)], STRAIGHT.get(s.clip, ()), THRU.get(s.clip, ()), [h for h in LEAST.get(s.clip, ()) if not any(a < h[0] < b for a, b in ONLYSEE.get(s.clip, ()))], REST.get(s.clip, ()), [h for h in TRIP.get(s.clip, ()) if not any(a < h[0] < b for a, b in ONLYSEE.get(s.clip, ()))], INTO.get(s.clip, ()), [(a, b, z, next(t[1:3] for t in s.T if t[0] == n), X, Y) for a, b, z, n, X, Y in SEE.get(s.clip, ())]); s.cam[:, 2] = s.sc / s.k
    def days(s, n):
        """the two lines of the date on every frame (settled Dec 15): the full date only in the clip's stretches ('full_dates'), months where the days are not known, else the year alone;
        a day changes once (the evening, already the next Hebrew day, shows the next day whole); a stretch begins and ends on a day that stays up"""
        C = s.C; N = len(s.date); D = s.date.astype(np.int64); M = lambda d: int(np.datetime64(d, 'ms').astype(np.int64)); D = np.minimum(D, M(C['stop_date'])) if C.get('stop_date') else D
        eve = np.zeros(n, bool)
        for a, b in C['frames'].get('heve') or []: eve[a:b] = True
        eve = eve[np.clip(np.round(s.f_old).astype(int), 0, n - 1)] & (D == s.date) & (D % 86400000 > 43200000); w = np.r_[0, np.nonzero(np.diff(D // 86400000))[0] + 1, N]
        for a, b in zip(w[:-1], w[1:]): eve[a:b] = np.maximum.accumulate(eve[a:b])          # (once evening, evening till midnight)
        mo = C.get('month_only') or []; mo = ([] if not mo else mo if isinstance(mo[0], list) else [mo]) + MONTHS.get(s.clip, [])      # (MONTHS: the days are not known, or would only flicker)
        full = np.ones(N, bool) if not C.get('full_dates') else np.zeros(N, bool); vag = np.zeros(N, bool)
        for a, b in C.get('full_dates') or []: full |= (D >= M(a)) & (D < M(b))
        for a, b in mo: q = (D >= M(a)) & (D < M(b)); vag |= q; full |= q
        def line(h, d, k):
            dd, m, y = heb(int(h)); e = datetime.date(1970, 1, 1) + datetime.timedelta(days=int(d) // 86400000)
            return (gem(y % 1000), str(e.year), 'y') if k == 'y' else (f'{m} {gem(y % 1000)}', f'{MO[e.month - 1]} {e.year}', 'm') if k == 'm' else (f'{gem(dd)} {m} {gem(y % 1000)}', f'{e.day} {MO[e.month - 1]} {e.year}', 'd')
        known = vag.copy()                                                                                  # (stretches where only the month is known)
        # (days that would fly by, each up for under a quarter of a second: their month)
        q = np.r_[0, np.nonzero(np.diff(D // 86400000))[0] + 1, N]; quick = (np.diff(q) < 16) & (full & ~vag)[q[:-1]]; e = np.diff(np.r_[0, quick.astype(int), 0])
        for a, b in zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0]):
            if q[b] - q[a] >= 60: vag[q[a]:q[b]] = True
            elif b < len(q) - 1 and np.diff(q[a:b + 1]).min() < 6: D[q[a]:q[b]] = D[q[b]]; eve[q[a]:q[b]] = eve[q[b]]                       # (a few days gone in under a second: straight on to the day he stops at)
        k = np.where(full, np.where(vag, 1, 2), 0); q = np.r_[0, np.nonzero(np.diff(k))[0] + 1, N]           # (a full day or a month that would show for under half a second between others: as its neighbour)
        for a, b in zip(q[1:-2], q[2:-1]):
            if b - a < 30 and k[a]: k[a:b] = k[a - 1] if k[a - 1] else k[b]
        full, vag = k > 0, k == 1
        mem = {}; S = []
        for h, d, f, v in zip((D + eve * 86400000) // 86400000, D // 86400000, full, vag):
            k = (h, d, 'y' if not f else 'm' if v else 'd')
            if k not in mem: mem[k] = line(k[0] * 86400000, k[1] * 86400000, k[2])
            S.append(mem[k])
        def runs():
            R = []
            for f, q in enumerate(S):
                if R and R[-1][0][:2] == q[:2]: R[-1][2] = f + 1
                else: R.append([q, f, f + 1])
            return R
        def put(r, q): S[r[1]:r[2]] = [q] * (r[2] - r[1])
        R = runs(); i = 1
        while i + 1 < len(R):
            p, r, q = R[i - 1][0], R[i], R[i + 1][0]; L = r[2] - r[1]
            if r[0][2] != 'y' and q[2] == r[0][2]:
                if (L < 45 and eve[r[1]] and r[0][0] == q[0]) if r[0][2] == 'd' else L < 12 and ((r[0][0] == q[0] and r[0][1] == p[1]) or (r[0][1] == q[1] and r[0][0] == p[0])): put(r, q); i += 1
                elif r[0][2] == 'd' and L < 45 and eve[r[1]] and p[1] == r[0][1]: put(r, p)                    # (the evening before a jump of some days: no change)
            i += 1
        R = runs(); i = 0
        while i < len(R):
            if R[i][0][2] != 'd' or (i and R[i - 1][0][2] == 'd'): i += 1; continue
            j = i
            while j + 1 < len(R) and R[j + 1][0][2] == 'd': j += 1
            a, cut = i, 0
            while a < j and i > 0 and R[a][2] - R[a][1] < 60 and cut + R[a][2] - R[a][1] <= 90: cut += R[a][2] - R[a][1]; put(R[a], R[i - 1][0]); a += 1
            b, cut = j, 0
            while b > a and j + 1 < len(R) and R[b][2] - R[b][1] < 60 and cut + R[b][2] - R[b][1] <= 90: cut += R[b][2] - R[b][1]; put(R[b], R[j + 1][0]); b -= 1
            i = j + 1
        # (up to a histalkus the days are counted, one after the other without a break: not 'Teves' and then at once its 24th; and where there is no time for that, the day itself comes at once, without a moment of its month before it; the owner, note 201)
        R = runs()
        for q in C['captions']:
            if 'istal' not in q['text']: continue
            i = next((i for i, r in enumerate(R) if r[1] <= q['f0'] + 30 < r[2]), 0)
            j = i                                                          # (back over the whole of his last journey, to where only the year is shown; every place where the days gave way to a month is counted through)
            while j and R[j - 1][0][2] != 'y' and not known[R[j - 1][1]:R[j - 1][2]].any(): j -= 1
            u = D // 86400000; done = False; g = j; inv = {v: k for k, v in mem.items()}
            while g < i:
                h_ = g
                while h_ < i and (R[h_][0][2] == 'm' or R[h_][2] - R[h_][1] < 40 and any(r[0][2] == 'm' for r in R[g:h_]) and any(r[0][2] == 'm' for r in R[h_:min(h_ + 3, i)])): h_ += 1
                if h_ == g or not any(r[0][2] == 'm' for r in R[g:h_]): g += 1; continue
                if h_ < i and R[h_][2] - R[h_][1] < 40: h_ += 1
                a, b = R[g][1], R[h_][1]; h0 = inv[R[g - 1][0]][0] + 1 if g and R[g - 1][0][2] == 'd' else u[a]; n_ = int(inv[R[h_][0]][0] - h0); g = h_ + 1
                if not n_ or (b - a) / n_ < 5: continue
                x = np.linspace(0, 1, b - a, endpoint=False); y = np.clip((D[a:b] / 86400000 - h0) / n_, 0, 1)
                for w in np.arange(0, 1.01, .05):                          # (as near to the true days as can be with each one up for at least a tenth of a second)
                    v = np.clip(np.floor(((1 - w) * y + w * x) * n_), 0, n_ - 1).astype(np.int64)
                    if np.diff(np.r_[0, np.nonzero(np.diff(v))[0] + 1, b - a]).min() >= min(6, (b - a) / n_ * .8): break
                for f in range(a, b): S[f] = line((h0 + v[f - a]) * 86400000, (h0 + v[f - a]) * 86400000, 'd')
                done = True
                if os.environ.get('SAYDAYS'): print('days counted', s.clip, a, b, n_, 'share', round(w, 2), 'days off at most', int(np.abs(h0 + v - u[a:b]).max()))
            if done: continue
            if R[i - 1][0][2] == 'm' and R[i - 1][0][0].split()[0] in R[i][0][0] and R[i - 1][2] - R[i - 1][1] < 75: put(R[i - 1], R[i][0])
        # (a year or a month that would flash for under a second before the full date in it, or for a moment between others: the date that comes next, at once; note 201)
        R = runs(); i = len(R) - 2
        while i > 0:
            r, q = R[i], R[i + 1]; L = r[2] - r[1]; end = q[0][0].endswith(' ' + r[0][0]) or q[0][0] == r[0][0]
            if r[0][2] != 'd' and q[0][2] != r[0][2] and (end and L + q[3] < 50 if len(q) > 3 else end and L < 50): put(r, q[0]); R[i] = [q[0], r[1], q[2], L + (q[3] if len(q) > 3 else 0)]; del R[i + 1]
            elif L < 15 and q[0][2] != r[0][2] and (R[i - 1][0][2] != r[0][2] or r[0][2] == 'm'): put(r, q[0]); R[i] = [q[0], r[1], q[2]]; del R[i + 1]
            i -= 1
        s.DS = S; mw = {q[:2]: 64 + max(width(q[0], 'h', 64), 2 + width(q[1], 'r', 30)) + 14 for q in set(S)}; q = np.array([mw[k[:2]] for k in S]); n = len(q)   # how far the date reaches: names may stand beside a short one
        s.TW = np.convolve(np.pad(np.lib.stride_tricks.sliding_window_view(np.pad(q, 60, 'edge'), 121).max(1), 30, 'edge'), np.ones(61) / 61, 'valid')[:n] if n > 1 else q
    AWAY, HOLD, GO = 40, 110, 60                                       # days: a stay shorter than AWAY does not end a journey; frames: a journey's line stays HOLD after its end, and is gone GO later
    def trips(s):
        """his journeys (notes 169, 239, 248, 259): a line stays as long as he is on the way, there and back, and goes only once he is home or has settled; after a histalkus it stays till the words about it have gone.
        [legs, the frame he sets out, the frame he arrives, the frame the line starts to go]"""
        s.trip = []; day = lambda f: s.date[min(max(int(f), 0), len(s.date) - 1)] / 86400000; was = list(s.C.get('leg_was') or range(len(s.C['legs'])))
        for k, g in enumerate(s.C['legs']):
            if g['mode'] == 'stay' or g['d1'] - g['d0'] < 1e-6: continue
            e = min(1., max(.08, (g['d1'] - g['d0']) * .004)); a = int(np.searchsorted(s.dist, g['d0'] + e)); b = int(np.searchsorted(s.dist, g['d1'] - e))   # (he creeps the last of the way in)
            if s.trip and was[k] not in BREAK.get(s.clip, ()) and day(a) - day(s.trip[-1]['b']) < s.AWAY: s.trip[-1].update(b=b, d1=g['d1']); s.trip[-1]['legs'].append(g)
            else: s.trip.append(dict(a=a, b=b, d0=g['d0'], d1=g['d1'], legs=[g]))
        for t, u in zip(s.trip, [*s.trip[1:], None]):
            t['go'] = t['b'] + s.HOLD; q = next((q for q in s.C['captions'] if 'istal' in q['text'] and t['b'] - 60 < q['f0'] < (u['a'] if u else 1e9) and day(q['f0']) - day(t['b']) < 120), None)
            if q: t['go'] = max(t['go'], int(q['f1']) + 30)
        for q in s.C.get('others') or []:                            # (another's: the same; and a line does not go while the other sets out from its end, note 223)
            q.setdefault('col', None if q.get('stay') else REBBE)
            for g, h in zip(q['segs'], [*q['segs'][1:], None]):
                g['go'] = g['fb'] + s.HOLD
                for t in s.trip:
                    if g['fb'] - 30 <= t['a'] and day(t['a']) - day(g['fb']) < s.AWAY: g['go'] = max(g['go'], t['b'] + s.HOLD); break
                if h and day(h['fa']) - day(g['fb']) < s.AWAY: g['go'] = max(g['go'], h['fb'] + s.HOLD)
        U = {}; [U.setdefault(round(g['fa']), []).append(g) for q in s.C.get('others') or [] for g in q['segs'] if g['fb'] > g['fa']]; K = sorted(U)      # (his rides one after another, whichever entry they stand in: where he goes the same road again before its line has gone, the line stays, and is not drawn a second time over itself)
        for x, y in reversed(list(zip(K[:-1], K[1:]))):
            g, h = U[x][0], U[y][0]
            e = [np.asarray(q['pts'][k]) for q in (g, h) for k in (0, -1)]
            if h['fa'] < g['go'] + s.GO and min(max(np.hypot(*(e[0] - e[2])), np.hypot(*(e[1] - e[3]))), max(np.hypot(*(e[0] - e[3])), np.hypot(*(e[1] - e[2])))) < 5:
                for g_ in U[x]: g_['go'] = max(g['go'], h['go'])
                for h_ in U[y]: h_['again'] = True
        # the colour of his dot: grey only once the words of the histalkus have come (note 207); the Rebbe's own colour whenever he is apart from the Frierdiker Rebbe (notes 224, 242)
        n = len(s.dist); s.dcol = np.repeat([skia_rgb(REBBE if s.clip in APART else None)], n, 0).astype(float); f = np.arange(n)
        ez = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1))[:, None]
        if s.clip in APART:
            r = skia_rgb(None); k = ez((f - s.trip[-1]['b'] - 8) / 50); s.dcol = s.dcol * (1 - k) + r * k
            if s.clip == 'paris': k = ez((s.trip[0]['a'] - 6 - f) / 40); s.dcol = s.dcol * (1 - k) + r * k
        for g in s.C['legs']:
            if g.get('col'):
                a = int(np.searchsorted(s.dist, g['d0'] + .5)); q = next((q['f0'] for q in s.C['captions'] if 'istal' in q['text'] and a - 900 < q['f0'] <= a + 30), a - 30); k = ez((f - q) / 50); s.dcol = s.dcol * (1 - k) + skia_rgb(g['col']) * k; break
        if s.clip == 'rr1930':
            L = s.C['legs']; e = int(np.searchsorted(s.dist, L[25]['d1'])); [L[k].update(gone=e) for k in range(8, 25)]
        s.joins()
    def joins(s):
        """at a join: the dot of the piece before stands till it is out of the picture, and this one's is there when the picture comes to it (notes 207, 251)"""
        s.pv = None; s.nw = None; s.small = None
        if not s.prev: return
        n = min(900, len(s.dist)); xy = lambda p, f: s.view(f)(np.asarray(p, float)[None])[0]; off = lambda p, f: not (-14 < xy(p, f)[0] < 1934 and -14 < xy(p, f)[1] < 1094); p = s.prev['dot']; h = s.at_d(s.dist[0])[0] if len(s.pd) > 1 else s.path[0]
        if np.hypot(*(np.asarray(p) - h)) < 1: return
        o = next((f for f in range(n) if off(p, f)), None); s.pv = (o, o + 1) if o else (60, 130)
        if any(q.get('stay') and np.hypot(*(q['at'] - p)) < 3 for q in s.C.get('others') or []): s.pv = None; s.small = np.asarray(p, float)      # (the same dot goes on, and becomes the small one of somebody who stays: not in one frame)
        if not off(h, 0): s.nw = (60, 105)
    def lines(s, f):
        """the lines on the picture at a frame: [(points in km, mode, colour, strength)]; legs one after another in the same way are one line"""
        o = []; d = s.dist[f]
        for t in s.trip:
            a = 1 - ease((f - t['go']) / s.GO)
            if f < t['a'] or a < .01: continue
            last = None
            for g in t['legs']:
                if g['d0'] >= d: break
                if g.get('gone') is not None and f > g['gone'] + s.GO: last = None; continue      # (the drives in Eretz Yisroel, once he has left it; note 239)
                if g.get('back'): last = None; continue                # (back over the same sea: the line is there)
                e = min(d, g['d1']); m = (s.pd >= g['d0'] - 1e-6) & (s.pd <= e + 1e-6); P = s.path[m]; k = (g['mode'] if g['mode'] in ('sea', 'air') else 'rail', g.get('col') or (REBBE if s.clip in APART else None))
                if e < g['d1']: P = np.vstack([P, s.at_d(e)[0]])
                if len(P) < 2: continue
                if g.get('gone') is not None: o.append((P, *k, a * (1 - ease((f - g['gone']) / s.GO)))); last = None; continue
                if last == k: o[-1] = (np.vstack([o[-1][0], P]), *o[-1][1:])
                else: o.append((P, *k, a)); last = k
        if s.prev and f < s.HOLD + s.GO:                               # (what the piece before left on the picture goes as it would have there)
            for P, m, c, go in s.prev.get('lines') or []:
                a = 1 - ease((f - go) / s.GO)
                if a > .01: o.insert(0, (np.asarray(P, float), m, c, a))
        return o
    def rest(s, f):
        """the others, where they are at a frame: [(place, [(points, strength)], colour, strength of the dot)]"""
        o = []; drawn = set()
        for q in s.C.get('others') or []:
            if not (any(g['fb'] > g['fa'] for g in q['segs']) or q.get('stay')): continue      # (someone only waiting is not shown: the caption says it)
            if f < q['f0']: continue                                   # (the dot goes with its entry; the line stays as long as its own time, note 223)
            at_ = q['at']; L = []; here = f < q['f1'] + (q.get('fade') or 0)
            for g in q['segs']:
                if f < g['fa'] or not here and g['fa'] > q['f1']: break
                r = g['cum']; dd = r[-1] * (1 if g['fb'] <= g['fa'] else ease((f - g['fa']) / (g['fb'] - g['fa']))); i = max(1, int(np.searchsorted(r, dd))); i = min(i, len(r) - 1); u = min(1, max(0, (dd - r[i - 1]) / max(1e-9, r[i] - r[i - 1]))); at_ = g['pts'][i - 1] + (g['pts'][i] - g['pts'][i - 1]) * u; a = 1 - ease((f - g['go']) / s.GO)
                if a > .01 and g['fb'] > g['fa'] and not g.get('again') and round(g['fa']) not in drawn: L.append((np.vstack([g['pts'][:i], at_]), a)); drawn.add(round(g['fa']))
            if L: o.append((at_, L, q.get('col'), 1., True))
            if here and not q.get('nodot'): o.append((at_, [], q.get('col'), ((1 - ease((f - q['f1']) / q['fade'])) if q.get('fade') and f >= q['f1'] else 1) * (ease((f - q['f0']) / 30) if q['f0'] > 1 and not q.get('on') else 1), False))
        return o
    def state(s, day, sc, lod=None):                                             # who holds what on a day (prep_states.py), at the level of detail for this scale
        n = next((k for a, b, k in s.S if a <= day < b), None); lod = lod or at.level(s.area, sc)
        if (n, lod) not in s._st:
            o = pickle.load(open(f'{at.D}/{s.area}/states/{n}.pkl', 'rb')); s._own[n, lod] = {}; [s._own[n, lod].setdefault(co.GROUP.get(k, k), []).append(g) for k, g in o['fills'][lod]]; s._st[n, lod] = ([(co.colour(co.GROUP.get(k, k) if n < '1918-10-30' or k not in co.HABS else k, n), at.path(g), co.GROUP.get(k, k)) for k, g in o['fills'][lod]], at.lpath(o['lines'][lod]))
        return s._st[n, lod]
    def hue(s, k, col, f):
        """a country's colour at a frame: Germany darkens as its name turns to Nazi Germany (note 241), and the lands it takes whole go over to its colour"""
        if s.area != 'west' or k not in co.DARK: return col
        a = co.DARK[k]; h = lambda d, n: ease((f - s.day(d)) / n)
        if k != 'Germany': return blend(col, a[2], h(a[0], 130) * (1 - h(a[1], 130)))
        return blend(col, co.NAZI, h(a[0], 100) * (1 - h(a[1], 130)))
    def day(s, d):
        if d not in s._day: t = np.datetime64(d, 'ms').astype(np.int64); i = int(np.searchsorted(s.date, t)); s._day[d] = -9999 if i == 0 else i if i < len(s.date) else 10 ** 9
        return s._day[d]
    def inked(s, c, f, t, v, x, y, sz, a, ls):
        """a line of a country's name in the ink that reads best on its land: fuller on Nazi Germany and the lands it holds, the T'chum in its own colour"""
        h = lambda d, n: ease((f - s.day(d)) / n)
        if t.startswith('T’CHUM'): return name(c, v, x, y, 'i', sz, skia.ColorSetARGB(225, 134, 80, 10), a, ls, 'c', .8, 8)
        hl = t in HILLS; al = 215 if hl else 235 if t.startswith(('UKRAINIAN', 'WHITE')) else 215 if t in ('RED ARMY', 'GERMAN AND\nAUSTRIAN ARMIES') else 180; q = co.DARK.get(UNDER.get(t, '')) if s.area == 'west' else None
        if q: al += (240 - al) * h(q[0], 130) * (1 - h(q[1], 130))
        elif t in UNDER and s.area == 'west': al = 240
        if t == 'GERMANY' and s.area == 'west': q = co.DARK['Germany']; al += (250 - al) * ease((f - s.day(q[0]) - 30) / 36) * (1 - ease((f - s.day(q[1]) - 40) / 50))      # (dark letters as every other country's, note 284, only fuller, for the ground under them turns grey)
        name(c, v, x, y, 'm', sz, skia.ColorSetARGB(round(al), 48, 40, 36), a, ls, 'c', .8, 8, calm=.4 if hl else 0.)
    def seen(s, day, sc, f, lod=None): a, b = s.state(day, sc, lod); return [(s.hue(k, c, f), p) for c, p, k in a], b
    def along(s, day):
        """the rivers that the borders of a day run on, by class"""
        n = next((k for a, b, k in s.S if a <= day < b), None)
        if ('along', n) not in s._own: f = f'{at.D}/{s.area}/along/{n}.pkl'; s._own['along', n] = {k: at.Near(v) for k, v in pickle.load(open(f, 'rb')).items()} if os.path.exists(f) else {}
        return s._own['along', n]
    def whole(s, name, day, sc):                                       # all of a country's land on a day, as one outline
        s.state(day, sc); n = next(k for a, b, k in s.S if a <= day < b); p = skia.Path(); lod = at.level(s.area, sc)
        if ('path', name, n, lod) not in s._own: [p.addPath(at.path(g)) for q in ((name,) if isinstance(name, str) else name) for g in s._own[n, lod][q]]; s._own['path', name, n, lod] = p
        return s._own['path', name, n, lod]
    ST = {'hq': ('s', 36, 7, .98), 'place': ('s', 31, 5.6, .97), 'mid': ('s', 29, 5, .96), 'chabad': ('m', 26, 4.2, .9), 'known': ('m', 23.5, 3.6, .86), 'town': ('r', 23.5, 3.4, .82)}; GAP = {'hq': 7.6, 'place': 7.1, 'mid': 7, 'chabad': 6.7, 'known': 6.4, 'town': 6.4}; STEP = 6
    def sized(s, i, f):
        """how big a town's name is at a frame: [(look, strength)]"""
        z = s.TS.get(i) or [(0, 'town')]; j = max([k for k, (g, _) in enumerate(z) if g <= f], default=0); g = ease((f - z[j][0]) / 90) if j else 1
        return [(z[j][1], 1.)] if g > .995 or z[j][1] == z[j - 1][1] else [(z[j - 1][1], 1 - g), (z[j][1], g)]
    def view(s, f):
        sc = s.sc[f]; r = s.cam[f, 3]; cx, cy = s.ck[f]; a, b = math.cos(r) * sc, math.sin(r) * sc; return lambda P: np.stack([960 + a * (P[..., 0] - cx) - b * (P[..., 1] - cy), 540 + b * (P[..., 0] - cx) + a * (P[..., 1] - cy)], -1)
    def caps(s, cap):                                                  # a caption's lines, as even as they come, never over 1560 px
        t = re.sub(r'"([^"]*)"', r'“\1”', cap['text'].replace("'", '’'))
        if t not in s._cap:
            from itertools import combinations; w = t.split(' '); n = max(1, math.ceil(width(t, 'm', 42) / 1560))
            while True:
                best = min(((max(width(x, 'm', 42) for x in q), q) for br in combinations(range(1, len(w)), n - 1) for q in [[' '.join(w[a:b]) for a, b in zip((0, *br), (*br, len(w)))]]), default=(9e9, []))
                if best[0] <= 1560: break
                n += 1
            s._cap[t] = best
        return s._cap[t]
    def boxes(s, n, kd, X, Y):
        """the eight places of a name (right, left, above, below, the four corners); a look with +: a hair farther out, for the whole film, at a town where he stops: his dot is bigger than the town's, and the name never moves (notes 168, 185, 193, 200, 202)"""
        wide = kd[-1] == '+'; kd = kd.rstrip('+'); k, sz, dot, _ = s.ST[kd]; w = s._w.setdefault((n, kd), width(n, k, sz)); o = []
        for i, (x, y) in enumerate(places(n, k, sz, max(15.5, dot * .68 + s.GAP[kd]) if wide else dot * .68 + s.GAP[kd])):
            y1 = Y + sz * .5 + LOWER.get((n, i), 0) if i < 2 else Y + y + (sz * .1 if i in (2, 4, 6) else 0); x += NUDGE.get(n, 0) * (i in (2, 3)); o.append((X + x, y1 - sz * (1 if i < 2 else .8), X + x + w, y1))
        return tuple(o)
    def regions(s, f):
        if not hasattr(s, '_rg'): s._rg = [(a, b, t, tuple(np.array(pc.ll2(lo, la, s.area), float).ravel()), *g) for a, b, t, lo, la, *g in REGION.get(s.clip, ())]
        s.rgal = {t: (ease((f - a) / 50) if a else 1.) * (ease((b - f) / 60) if b < 90000 else 1.) for a, b, t, *_ in s._rg if a <= f < b}      # (a region that begins in the middle of a clip comes up softly, with the land it belongs to: White Russia, as Russia takes it in 1772; note 327)
        return [(t, p, *spread(t, g[0], g[1], s.sc[f], *g[2:])) for a, b, t, p, *g in s._rg if a <= f < b]
    def w(s, t, k, sz, ls=0): return s._w.setdefault((t, k, sz, ls), width(t, k, sz, ls))
    def before(s):
        """what the piece before leaves on the picture: its names (side and look) stay as they are, its dot goes slowly"""
        i = PARTS.index(s.clip) if s.clip in PARTS else 0; f = f'{at.D}/last/{PARTS[i - 1]}.json'; s.prev = json.load(open(f)) if i and os.path.exists(f) else None
        if s.prev and s.prev['area'] != s.area: s.prev = None              # (Part 2 begins afresh)
    def plan(s): import names; names.clip(s); last(s)
    @staticmethod
    def dense(P, step):
        q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; k = np.linspace(0, q[-1], max(2, int(q[-1] / step) + 1)); return np.stack([np.interp(k, q, P[:, i]) for i in (0, 1)], 1)
    @staticmethod
    def thin(P, tol):
        """the points that matter at this scale (a line's shape kept to within `tol` km)"""
        if len(P) < 60: return np.arange(len(P))
        q = cv2.approxPolyDP((P * 64).astype(np.int32)[:, None], tol * 64, False)[:, 0]; k = np.zeros(len(P), bool); j = 0; R = (P * 64).astype(np.int32)
        for v in q:
            while j < len(R) and (R[j] != v).any(): j += 1
            if j < len(R): k[j] = True
        k[0] = k[-1] = True; return np.nonzero(k)[0]
    def at_d(s, d): i = min(max(np.searchsorted(s.pd, d), 1), len(s.pd) - 1); u = (d - s.pd[i - 1]) / max(1e-6, s.pd[i] - s.pd[i - 1]); return s.path[i - 1] + (s.path[i] - s.path[i - 1]) * min(1, max(0, u)), i
    def draw(s, f, layers='all', under=None):                          # layers='map': the map alone; under: a map drawn before, only what stands on it is drawn (layers.py)
        C = s.C; W, H = 1920, 1080; sc = s.sc[f]; rot = s.cam[f, 3]; cx, cy = s.ck[f]; ms = int(s.date[f]); day = str(np.datetime64(ms, 'ms'))[:10]; lo, la = pc.tr(s.area)[1].transform(cx * 1000, -cy * 1000); fills = lines = None; at.wide(s.area, cx, cy, sc); co_, si_ = math.cos(rot) * sc, math.sin(rot) * sc
        scr = lambda p: (W / 2 + co_ * (p[0] - cx) - si_ * (p[1] - cy), H / 2 + si_ * (p[0] - cx) + co_ * (p[1] - cy)); d = s.dist[f]; here, hi = s.at_d(d) if len(s.pd) > 1 else (s.path[0], 0)
        def over(c, M, sc_):
            c.resetMatrix(); pol = POLITICAL.get(s.clip); pv = ease((f - pol[0]) / (pol[1] - pol[0])) if pol else 0
            if pv > 0:
                import world
                if not hasattr(s, '_pol'): s._pol = world.World()
                c.drawImage(s._pol.base(*world.xy(lo, la), sc, '1947-06-16')[0].makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=pv))
            cap = next((q for q in C['captions'] if q['f0'] <= f < q['f1']), None); fade = lambda a, b: ease((f - a) / 21) * ease((b - f) / 21); X, Y = scr(here)
            # the T'chum HaMoshav (tchum.py): a warm line with a soft band inside it; when a decree widens it, the old line gives way to the new
            if s.tch:
                if not hasattr(s, 'tq'):      # (a line that would stand less than a second and a half is left out, and the next one waits for the border: no half-faded line in the middle of the land)
                    s.tq = np.searchsorted([t for t, _ in s.tch], s.date, 'right') - 1; k = np.r_[0, np.flatnonzero(np.diff(s.tq)) + 1, len(s.tq)]
                    for a, b in zip(k[1:-2], k[2:-1]):
                        if b - a < 90: s.tq[a:b + 30] = s.tq[a - 1]
                q = s.tq[np.clip(np.arange(f - 40, f + 41, 2), 0, len(s.date) - 1)]
                for i, m in zip(*np.unique(q, return_counts=True)):
                    if i < 0 or s.tch[i][1] is None: continue
                    for l, z in at.levels(s.area, cx, cy, sc):
                        p = s.tch[i][1][l]; al = m / len(q); st = lambda a, w: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=skia.ColorSetARGB(round(255 * at.part(a * al, z)), 168, 104, 16), StrokeWidth=w / sc, StrokeJoin=skia.Paint.kRound_Join)
                        c.save(); c.concat(M); c.clipPath(s.a.land[l], skia.ClipOp.kIntersect, True); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.drawPath(p, st(.10, 34)); c.drawPath(p, st(.12, 18)); c.restore(); c.drawPath(p, st(.8, 2.6)); c.restore()
            # the way so far (one line for each journey), and the others' ways: first every line's light edge, then the lines, so that nothing breaks where two stretches meet (notes 232, 235)
            tos = lambda P: np.stack([W / 2 + co_ * (P[:, 0] - cx) - si_ * (P[:, 1] - cy), H / 2 + si_ * (P[:, 0] - cx) + co_ * (P[:, 1] - cy)], 1)
            st = lambda c_, w, **k: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=c_, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap, **k); rgb = lambda h: skia.Color(*[int(v) for v in skia_rgb(h)])
            others = s.rest(f); X_ = [(P, 'rail', col, round(a * b, 2)) for _, L, col, a, _ in others for P, b in L] + [(P, m, col, round(a, 2)) for P, m, col, a in s.lines(f)]
            for a in sorted({q[3] for q in X_}):
                if a < .99: c.saveLayerAlpha(None, int(255 * a))
                R_ = []
                for P, m, col, b in X_:
                    if b != a: continue
                    if m in ('sea', 'air'): R_.append((*dashes(P, sc, tos, 15 if m == 'sea' else 9, 8 if m == 'sea' else .02), m, col)); continue
                    p = skia.Path(); p.addPoly([skia.Point(float(x), float(y)) for x, y in tos(P[s.thin(P, .2 / sc)])], False); R_.append((p, None, 1, m, col))
                for p, _, _, m, col in R_:
                    if m == 'rail': c.drawPath(p, st(skia.ColorSetARGB(150, 250, 247, 240), 9.5))
                for p, q, g, m, col in R_:
                    w = 4 if m == 'sea' else 4.5 if m == 'air' else 5; c.drawPath(p, st(rgb(col), w))
                    if q is not None and g > .02: c.drawPath(q, st(rgb(col), w * (g if m == 'air' else 1)))
                if a < .99: c.restore()
            # the names (names_plan.py): each in its one spot, on its one side, for the whole part; it comes and goes slowly, and only where the plan says
            import names; show = lambda R: next(((q, k, (ease((f - a) / (names.FADE if sa is True else sa)) if sa else 1) * (ease((b - f) / (names.FADE if sb is True else sb)) if sb else 1)) for a, b, q, k, sa, sb in R if a <= f < b), None)
            und = [(56., 46., 72. + width(s.DS[f][0], 'h', 64), 120., 1.), (56., 116., 72. + width(s.DS[f][1], 'r', 30), 164., 1.)]; q_ = s.caps(cap)[1] if cap else []; und += [(W / 2 - width(l, 'm', 42) / 2 - 10, H - 64 - (len(q_) - 1 - j) * 56 - 40, W / 2 + width(l, 'm', 42) / 2 + 10, H - 64 - (len(q_) - 1 - j) * 56 + 15, ease((f - cap['f0']) / 30) * ease((cap['f1'] - f) / 30)) for j, l in enumerate(q_)]; c.saveLayer(None, None)
            for i, R in s.PC.items():                                   # the countries: one place each
                r = show(R)
                if not r or r[2] < .01: continue
                t, x, y, sz, ls = s.N[i][2:7]; x, y = s.mv[i][f] if i in s.mv else (x, y); X0, Y0 = scr((x, y)); q = co.lines(t); w = max(s.w(v, 'm', sz, ls) for v in q); al = s.N[i][7] if len(s.N[i]) > 7 else 'c'
                if len(al) > 1:                                         # (a name that only gains a word: the word it had stays where it was, never fading, and the new one comes before it; note 241)
                    v = t[:-len(al)]; o_ = next((show(q_) for j, q_ in s.PC.items() if j != i and s.N[j][2] == al), None); wv, wa = s.w(v, 'm', sz, ls), s.w(al, 'm', sz, ls)
                    if -wv - wa < X0 < W + wv and -90 < Y0 < H + 90: s.inked(c, f, 'GERMANY', v, X0 + wa / 2 - w / 2 - wa / 2, Y0 + sz * .36, sz, r[2], ls); s.inked(c, f, 'GERMANY', al, X0, Y0 + sz * .36, sz, 1. if o_ and o_[2] > 0 else r[2], ls)
                    continue
                if any(len(s.N[j]) > 7 and s.N[j][7] == t and (q_ := show(R_)) and q_[2] > 0 for j, R_ in s.PC.items()): continue
                X0 += {'l': w / 2, 'c': 0, 'r': -w / 2}[al]
                if not (-w / 2 - 40 < X0 < W + w / 2 + 40 and -90 < Y0 < H + 90): continue
                [s.inked(c, f, t, v, X0, Y0 + (j - (len(q) - 1) / 2) * sz * 1.35 + sz * .36, sz, r[2], ls) for j, v in enumerate(q)]   # (the T'chum is no country: its own colour)
            for t, (x, y), sz, L_, _ in s.regions(f):
                X0, Y0 = scr((x, y))
                if -60 < Y0 < H + 60: [name(c, ch, X0 + dx, Y0 + sz * .36, RK, 20, skia.ColorSetARGB(round(np.interp(sz, (18, 27), (RAL + 38, RAL))), 58, 50, 44), s.rgal[t], 0, 'c', .5, 6, sz / 20) for ch, dx in L_ if -40 < X0 + dx < W + 40]
            [c.drawRect(skia.Rect.MakeLTRB(*b[:4]), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(255 * b[4]), 0, 0, 0), BlendMode=skia.BlendMode.kDstOut, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7.))) for b in und if b[4] > .01]; c.restore()      # (a country's name that goes by under the date or a caption goes under it: the letters of the two never lie in each other)
            for i, R in s.P.items():
                r = show(R)
                if not r or r[2] < .01: continue
                q, kd, al = r; n, x, y = s.T[i][:3]; X0, Y0 = scr((x, y)); wide = '+' * (kd[-1] == '+'); L = s.sized(i, f)
                hid = [b for b in und if b[4] > .01 and any(e[0] < b[2] + 14 and e[2] > b[0] - 14 and e[1] < b[3] + 14 and e[3] > b[1] - 14 for e in [tuple(s.boxes(n, L[0][0] + wide, X0, Y0)[q])[:4], (X0 - 6, Y0 - 6, X0 + 6, Y0 + 6)])]
                if hid: c.saveLayer(None, None)
                for kd, u in L:                                         # (a town whose size changes: from the one to the other over a second and a half)
                    k, sz, dot, o = s.ST[kd]; bx = s.boxes(n, kd + wide, X0, Y0)[q]
                    if len(L) == 1 and (bx[2] < -40 or bx[0] > W + 40 or bx[3] < -40 or bx[1] > H + 40): break
                    if len(L) > 1: b2 = [s.boxes(n, v + wide, X0, Y0)[q] for v, _ in L]; g = L[1][1]; bx = tuple(p + (e - p) * g for p, e in zip(*b2)); z1 = s.ST[L[0][0]][1] + (s.ST[L[1][0]][1] - s.ST[L[0][0]][1]) * g; dot = s.ST[L[0][0]][2] + (s.ST[L[1][0]][2] - s.ST[L[0][0]][2]) * g
                    else: z1 = sz
                    if u is L[0][1]: c.drawCircle(X0, Y0, dot, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(255 * al), 251, 249, 244))); c.drawCircle(X0, Y0, dot * .68, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(225 * al), 33, 29, 26)))
                    name(c, n, (bx[0] + bx[2]) / 2, Y0 + z1 * .34 + LOWER.get((n, q), 0) if q < 2 else bx[3] - z1 * .1 if q in (2, 4, 6) else bx[3], k, sz, INK, al * o * (min(1., 2 * u) if f >= LOCK.get(s.clip, 0) else u), 0, 'c', .92, 9, z1 / sz)      # (one of the two always stands there in full: it never goes grey)
                if hid:
                    for d_, B in ((True, und[:2]), (False, und[2:])):
                        if d_:                                      # (the date: each of its two lines by itself, close to its letters; one box round both hid half of a name that stood free under the longer line)
                            for b in B:
                                if b in hid: c.drawRect(skia.Rect.MakeLTRB(b[0], b[1], b[2] - 4, b[3] - 7), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(255 * b[4]), 0, 0, 0), BlendMode=skia.BlendMode.kDstOut, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4.)))
                        elif any(b in hid for b in B): c.drawRect(skia.Rect.MakeLTRB(min(b[0] for b in B), min(b[1] for b in B) + 6 * (not d_), max(b[2] for b in B), max(b[3] for b in B) - 4 * (not d_)), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int((255 if d_ else 178) * B[0][4]), 0, 0, 0), BlendMode=skia.BlendMode.kDstOut, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7.)))
                    c.restore()
            for p, _, col, a, no in others:
                X, Y = scr(p)
                if no or np.hypot(X - scr(here)[0], Y - scr(here)[1]) < 1: continue
                b = 1 - ease((f - 10) / 45) if s.small is not None and f < 55 and np.hypot(*(np.asarray(p, float) - s.small)) < 3 else 0.
                for r, k in ((8.6, skia.Color(251, 249, 244)), (6.3 + 3.2 * b, rgb(col)), (2.3 + .3 * b, skia.Color(251, 249, 244))): c.drawCircle(X, Y, r, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(k, int(255 * a))))
            def dot(p, k, a):
                X, Y = scr(p)
                if a > .01: [c.drawCircle(X, Y, r, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(q, int(255 * a)))) for r, q in ((9.5, skia.Color(*[int(round(v)) for v in k])), (2.6, skia.Color(251, 249, 244)))]
            if s.pv and f < s.pv[1]: dot(s.prev['dot'], skia_rgb(s.prev['col']), 1 - ease((f - s.pv[0]) / (s.pv[1] - s.pv[0])) if s.pv[1] - s.pv[0] > 1 else 1)
            dot(here, s.dcol[f], ease((f - s.nw[0]) / (s.nw[1] - s.nw[0])) if s.nw and f < s.nw[1] else 1)
            text(c, s.DS[f][0], 64, 108, 'h', 64, INK, 1, 0, 'l', .9, 12); text(c, s.DS[f][1], 66, 156, 'r', 30, skia.ColorSetARGB(215, 33, 29, 26), 1, 0, 'l', .95, 12)
            if cap:
                al = ease((f - cap['f0']) / 30) * ease((cap['f1'] - f) / 30); L = s.caps(cap)[1]
                for j, l in enumerate(L):                              # (a ship's name in italics)
                    q = [w for w in re.split('(' + '|'.join(SHIPS) + ')', l) if w]; x = W / 2 - sum(width(w, 'i' if w in SHIPS else 'm', 42) for w in q) / 2
                    for w in q: k = 'i' if w in SHIPS else 'm'; text(c, w, x, H - 64 - (len(L) - 1 - j) * 56, k, 42, INK, al, 0, 'l', .94, 13); x += width(w, k, 42)
        if under is not None:
            cap = next((q for q in C['captions'] if q['f0'] <= f < q['f1']), None) if CALM else None
            if cap:                                                        # (the map behind a caption, softer: mountains, rivers and borders do not run through its letters; its colours stay; note 324)
                L = s.caps(cap); al = CALM * ease((f - cap['f0']) / 30) * ease((cap['f1'] - f) / 30); y0 = H - 64 - (len(L[1]) - 1) * 56 - 34; Y0 = y0 - 90; m = np.zeros((H - Y0, W), np.float32); m[90:H - 50 - Y0, max(0, int(W / 2 - L[0] / 2)):int(W / 2 + L[0] / 2)] = al; m = cv2.GaussianBlur(m, (0, 0), 24)[..., None]
                under = under.copy(); b = under[Y0:, :, :3].astype(np.float32); under[Y0:, :, :3] = (b * (1 - m) + cv2.GaussianBlur(b, (0, 0), 16) * m + .5).astype(np.uint8)
            M = skia.Matrix(); M.setTranslate(-cx, -cy); M.postRotate(math.degrees(rot)); M.postScale(sc, sc); M.postTranslate(W / 2, H / 2); v = np.empty((H, W, 4), np.uint8); v[..., :3] = under; v[..., 3] = 255
            sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W, H, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), v, W * 4); over(sf.getCanvas(), M, sc); sf.flushAndSubmit() if hasattr(sf, 'flushAndSubmit') else None; return v[..., :3]
        if layers == 'map': over = None
        fr = [(col, p, s.war.land(w), dk, al, st) for col, p, w, dk, al, st in s.war.at(f)] if s.war else []        # (the Civil War, civil.py; before it and after it the borders on the map)
        fr = fr or [(s.hue('Germany', col, f) if col == co.COL['Germany'] else col, p, s.whole(over, x.on, sc), dk, al, False) for x in s.fronts for col, p, over, dk, al in x.at(f)]
        if not hasattr(s, '_hw'):
            from scipy.ndimage import gaussian_filter1d as gf; s._hw = gf(np.where((s.date > np.datetime64('1917-12-10', 'ms').astype(np.int64)) & (s.date < np.datetime64('1920-12-31', 'ms').astype(np.int64)), 60., 24.), 40)    # (slower in the Civil War, where so many change at once; note 150)
        q = s.date[np.clip(np.round(f + np.linspace(-1, 1, 25) * s._hw[f]).astype(int), 0, len(s.date) - 1)]; n, k = np.unique(np.searchsorted(s.S0, q, 'right') - 1, return_counts=True); LV = at.levels(s.area, cx, cy, sc); mix = [(m / 25 * w, *s.seen(s.S[max(0, i)][0], sc, f, l)) for i, m in zip(n, k) for l, w in LV]; al_ = [(min(1, m / 12), s.along(s.S[max(0, i)][0])) for i, m in zip(n, k)]   # (when borders change, the old give way to the new over most of a second)
        for p in s.push:
            q = p.at(f)
            if q: return s.a.frame(lo, la, sc, (), None, rot, W, H, over, fronts=fr, mix=[(1, *s.seen(p.old, sc, f))], push=(q, *s.seen(p.new, sc, f)), along=[(1 - ease(2 * (f - p.f0) / PUSH_N - 1), s.along(p.old)), (ease(2 * (f - p.f0) / PUSH_N), s.along(p.new))])[0]
            if f >= p.f0 - 26 and f < p.f0: mix = [(w, *s.seen(p.old, sc, f, l)) for l, w in LV]; al_ = [(1., s.along(p.old))]
            elif p.f0 + PUSH_N <= f < p.f0 + PUSH_N + 26: mix = [(w, *s.seen(p.new, sc, f, l)) for l, w in LV]; al_ = [(1., s.along(p.new))]
        return s.a.frame(lo, la, sc, (), None, rot, W, H, over, fronts=fr, mix=mix, along=al_)[0]
if __name__ == '__main__':
    import time; t = time.time(); F = Film(sys.argv[1]); print('ready', round(time.time() - t, 1), flush=True)
    for f, o in zip(sys.argv[2::2], sys.argv[3::2]): t = time.time(); cv2.imwrite(o, F.draw(int(f))); print(f, round(time.time() - t, 2), flush=True)
