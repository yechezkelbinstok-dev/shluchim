# Part 3, June 1947 to today, from docs/PART3_PLAN.md: the scenes, the camera, the dots, the captions; drawn on the political map (world.py).
#   python3 part3.py still OUTPREFIX FRAME ...  |  python3 part3.py scenes  |  python3 part3.py film FROM TO OUT.mp4 [workers]
import sys, os, json, math, pickle, datetime, bisect, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia, film as fm, world as wo, owners as ow
from world import xy, XY, lpath, path
from film import text, width, ease, heb, gem, MO, INK, ROUTE
W, H = 1920, 1080; BLUE = (28, 78, 128); PAPER = (251, 249, 244)
D0 = datetime.date(1970, 1, 1); day = lambda s: (datetime.date.fromisoformat(s) - D0).days; iso = lambda n: (D0 + datetime.timedelta(days=math.floor(n))).isoformat()
ROADS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'part3_roads.json')))
SEVEN, TT, OHEL = (-73.9428, 40.6690), (-73.9545, 40.6776), (-73.7372, 40.6862)       # 770; the yeshiva at Bedford and Dean; the Ohel
# Camp Gan Israel: Ellenville its first summer, Swan Lake from 1957, about ten years later Parksville (lubavitch.com, 23 June 2026; chabadcamps.com; the Rebbe's visit of 1957 at Swan Lake)
GAN = [(-74.396, 41.717, '1956-06-10'), (-74.779, 41.753, '1957-06-20'), (-74.7507, 41.8448, '1967-06-20')]
# where the camera stands: lon, lat, px a km of the projection at the equator
V = {'end2': (-71.2, 40.615, 1.568), 'city': (-73.873, 40.682, 30), 'crown': (-73.9486, 40.6733, 95), 'ohel': (-73.84, 40.68, 32), 'us': (-79.3, 42.35, .74), 'paris': (3.3, 48.3, 1.35), 'ey': (34.93, 31.94, 10.5), 'ey2': (35.12, 32.30, 5.0), 'eywar': (34.4, 30.75, 2.25), 'ma': (-5.6, 32.2, 1.28), 'ma1': (-5.6, 32.9, 1.6),
     'world': (10, 31, .0482), 'gi': (-74.05, 41.2, 4.7), 'la': (-118.33, 34.02, 15), 'iran1': (53.5, 33.6, .62), 'iran': (0, 40, .07), 'ussr': (62, 53.5, .135), 'east': (-20, 38, .09)}
ZOOM, PAN = 2.2, 650.                                                 # no flight zooms faster than this (a second, natural logarithm) or lets the picture's middle go by faster than this (px a second)
def fly(a, b, least, rho=2.3):
    """the way from one view to another: out, across and in, at one pace to the eye (van Wijk's way), starting and ending softly; as long as it takes to keep to ZOOM and PAN.
    (It used to stay low and rush over the ocean at 3400 px a second; the higher it rises, rho, the calmer it goes by.)"""
    x0, y0, s0 = a; x1, y1, s1 = b; w0, w1 = W / s0, W / s1; u1 = math.hypot(x1 - x0, y1 - y0); near = u1 < .02 * min(w0, w1); v = np.linspace(0, 1, 3001)
    if near: u, w = u1 * v, w0 * (w1 / w0) ** v
    else:
        lim = W / .0482; rho = min(rho, max(1.25, math.sqrt(2.2 * max(lim, w0, w1) / u1)))      # (never farther out than the map of the world)
        b_ = lambda w, z: (w1 * w1 - w0 * w0 + z * rho ** 4 * u1 * u1) / (2 * w * rho * rho * u1); r = lambda b: -math.asinh(b); r0, r1 = r(b_(w0, 1)), r(b_(w1, -1)); q = r0 + (r1 - r0) * v
        u, w = w0 / rho ** 2 * (math.cosh(r0) * np.tanh(q) - math.sinh(r0)), w0 * math.cosh(r0) / np.cosh(q)
    P = np.stack([x0 + (x1 - x0) * (u / u1 if u1 else 0 * v), y0 + (y1 - y0) * (u / u1 if u1 else 0 * v), W / w], 1); wm = (w[1:] + w[:-1]) / 2
    d = np.hypot(np.abs(np.diff(np.log(w))) / ZOOM, np.abs(np.diff(u)) / wm * W / PAN); T = np.r_[0, np.cumsum(d)] * 60          # (frames at full speed)
    k = .34; n = max(least, round(T[-1] / (1 - k)))
    if not near and w.max() < 1.35 * max(w0, w1) and abs(math.log(w1 / w0)) > .3:      # (note 293: it does not first go a little the other way: one zoom, straight in or out, in the same time)
        w = w0 * (w1 / w0) ** v; u = u1 * (w - w0) / (w1 - w0); P = np.stack([x0 + (x1 - x0) * u / u1, y0 + (y1 - y0) * u / u1, W / w], 1); T = v * 1.
    t = np.linspace(0, 1, n + 1)[1:]; g = np.cumsum([ease(v / k) * ease((1 - v) / k) for v in t - .5 / n]); t = g / g[-1] * T[-1]
    return [tuple(float(np.interp(z, T, P[:, i])) if i < 2 else math.exp(float(np.interp(z, T, np.log(P[:, 2])))) for i in (0, 1, 2)) for z in t[:-1]] + [tuple(map(float, b))]
def gc(a, b, n=90):                                                    # a flight's way
    from pyproj import Geod; return XY([a, *Geod(ellps='WGS84').npts(*a, *b, n), b])
# a second spot for a country's name in a close-up, where its usual one is out of the picture: (country, spot, from and to which scale, from and to which day)
NEAR = [('JOR', (35.47, 32.1), 6., 99., '1948', '1967-06-05'), ('ISR', (34.85, 31.76), 6., 99., '1948', '1967-06-05'), ('ISR', (35.27, 32.33), 3.4, 99., '1967-06-12', '2000'), ('JOR', (36.35, 32.05), 3.4, 99., '1967-06-12', '2000'), ('SYR', (36.45, 32.95), 3.4, 99., '1967-06-12', '2000'),
        ('SUN', (60.2, 39.3), .3, 1.1, '1978', '1980'), ('SAU', (42.3, 28.5), .3, 1.1, '1978', '1980'), ('AFG', (63.6, 33.0), .3, 1.1, '1978', '1980'), ('EGY', (31.4, 30.5), 1.1, 9., '1948', '2000'), ('SAU', (37.4, 29.5), 1.1, 9., '1948', '2000')]
class Part3:
    def __init__(s):
        s.w = wo.World(); s.cam = []; s.K = []; s.caps = []; s.scenes = []; s.tags = []; s.ways = []; s.reb = []; s.fl = []; s.pick = {}; s._w = {}; s._c = {}; d = pickle.load(open(wo.D + '/dots.pkl', 'rb')); s.data = d; s.nyc = pickle.load(open(wo.D + '/nyc.pkl', 'rb'))
        s.view = V['end2']; v = s.view; s.v = (*xy(*v[:2]), v[2]); s.ohel = np.asarray(XY([SEVEN, *map(tuple, ROADS['ohel']), OHEL]), float); s.script(); s.n = len(s.cam); s.finish()
    # ---- telling the story
    f = property(lambda s: len(s.cam))
    def scene(s, t): s.scenes.append((s.f, t))
    def go(s, to, sec):
        q = V[to] if isinstance(to, str) else to; b = (*xy(*q[:2]), q[2]); s.cam += fly(s.v, b, round(sec * 60)); s.v = b; return s
    def stay(s, sec): s.cam += [s.v] * round(sec * 60); return s
    def date(s, d, at=0): s.K.append((s.f + round(at * 60), day(d))); return s
    def cap(s, t, sec, at=0): a = s.f + round(at * 60); s.caps.append({'text': t, 'f0': a, 'f1': a + round(sec * 60)}); return s
    def tag(s, name, ll, side='r', at=0, until=None, sz=27): a = s.f + round(at * 60); q = [name, *xy(*ll), side, a, 10 ** 9, sz]; s.tags.append(q); return q
    def off(s, q, at=0):
        for t in q if isinstance(q, list) and q and isinstance(q[0], list) else [q]: t[5] = s.f + round(at * 60)
    def script(s):
        s.date('1947-06-16')
        s.scene('2 America, the yeshivas of 1940-45'); s.stay(.8); s.go('crown', 4)
        tt = s.tag('Tomchei Tmimim', TT, 'l', .4); s.pick['tt'] = s.f + 24; s.cap('The Frierdiker Rebbe has founded Tomchei Tmimim in New York', 5, .5); s.stay(5.2)
        s.off(tt, .5); s.date('1947-06-16'); s.go('us', 3.6); 
        s.cap('He has also founded yeshivos in more cities across America and Canada', 9.5, .2); C = [('Montreal', (-73.6431, 45.4927), 'r'), ('Pittsburgh', (-79.9278, 40.4322), 'l'), ('Newark', (-74.21, 40.72), 'l'), ('Worcester', (-71.824, 42.2718), 'ul'), ('Buffalo', (-78.8536, 42.905), 'l'), ('Rochester', (-77.602, 43.172), 'u'), ('Boston', (-71.11, 42.35), 'r'), ('Philadelphia', (-75.165, 39.96), 'l'), ('New Haven', (-73.008, 41.2996), 'ul'), ('Bridgeport', (-73.19, 41.18), 'dr'), ('Chicago', (-87.7, 41.88), 'l'), ('Springfield', (-72.54, 42.06), 'l'), ('Providence', (-71.41, 41.83), 'r')]
        s.early = []; us = []
        for n, ll, sd in C: s.stay(.15); us.append(s.tag(n, ll, sd, 0)); s.early.append((*ll, s.f)); s.stay(.6)
        s.stay(2.4); s.off(us, 1.0)
        s.scene('3 France'); s.date('1947-06-16'); s.go('paris', 4.2); s.date('1947-08-17'); pa = s.tag('*Paris', (2.352, 48.857), 'ul', -1.4); br = s.tag('Brunoy', (2.4964, 48.6953), 'r', .3); s.pick['brunoy'] = s.f + 18; s.cap('A yeshiva is founded in Brunoy, near Paris, by chassidim who escaped from the Soviet Union', 6, .3); s.stay(6.4)
        s.scene('4 Lod and Kfar Chabad'); s.date('1947-08-18'); s.off([pa, br], .5); s.go('ey', 4.2); s.date('1949-02-15'); e = [s.tag('Yerushalayim', (35.2137, 31.7934), 'r', -1.4), s.tag('Tel Aviv', (34.777, 32.066), 'l', -1.4), s.tag('Lod', (34.8931, 31.9515), 'dr', .3)]; s.stay(1.6); s.date('1949-02-16'); s.stay(1.2); s.date('1949-05-20'); e.append(s.tag('Kfar Chabad', (34.8491, 31.9901), 'ul', .2)); s.cap('The Frierdiker Rebbe founds Kfar Chabad, for chassidim who escaped from the Soviet Union', 6.2, .2); s.stay(6.4)
        s.scene('5 Yud Shevat 5710'); s.date('1949-05-21'); s.off(e, .5); s.go('ohel', 4.4); s.date('1950-01-28'); s.stay(.3); s.cap('Yud Shevat: histalkus of the Frierdiker Rebbe in 770. He is buried in Queens, at what becomes the Ohel', 6.6); oh = s.tag('*The Ohel', OHEL, 'r', 1.6); s.way(s.ohel, 1.2, 2.2, grey=True, hold=3.0, raw=True); s.stay(6.9)
        s.scene('6 Morocco, the first shliach'); s.date('1950-01-29'); s.off(oh, .5); s.go('ma1', 4.2); s.date('1950-02-07'); s.way(gc((2.352, 48.857), (-5.5473, 33.8935)), 0, 2.6, air=True, hold=2.4, raw=True); s.date('1950-05-01', 2.7); mk = s.tag('Meknes', (-5.5473, 33.8935), 'r', 2.7); s.cap("The Rebbe sends his first shliach to Morocco, as per the Frierdiker Rebbe's instructions", 6, .2); s.stay(6.2)
        s.scene('7 Yud Shevat 5711'); s.date('1950-05-02'); s.off(mk, .5); s.go('ohel', 4); s.date('1951-01-17'); s.cap('Yud Shevat: the Rebbe accepts the nesius with the maamar Basi Legani', 5.2, .3); s.stay(5.6)
        s.scene('8 Morocco, then the world'); s.date('1951-01-18'); s.go('ma', 4); s.date('1951-03-01'); m = [s.tag(n, ll, sd, a) for n, ll, sd, a in (('Casablanca', (-7.5898, 33.5731), 'l', -1.2), ('Meknes', (-5.5473, 33.8935), 'd', -1.2), ('Marrakech', (-7.99, 31.63), 'l', 2.5), ('Erfoud', (-4.23, 31.44), 'r', 1.5), ('Sefrou', (-4.83, 33.83), 'r', 1.7), ('Zagora', (-5.84, 30.33), 'd', 3.0))]; s.cap('Chabad schools open in towns all over Morocco', 6, .2); s.stay(6.6); s.date('1952-12-31'); s.stay(.6); s.off(m, .4)
        s.go('world', 4.2); s.date('1953-04-01'); s.mini = s.f - 40; w = []
        def nm(d, name, ll, sd): w.append((day(d), name, ll, sd))
        for q in (('1951-12-09', 'Melbourne', (145.0002, -37.8686), 'l'), ('1951-12-06', 'Tunis', (10.18, 36.816), 'ur'), ('1953-06-16', 'Cleveland', (-81.566, 41.507), 'l'), ('1957-12-20', 'Buenos Aires', (-58.41, -34.596), 'r'), ('1958-09-23', 'Detroit', (-83.188, 42.46), 'l'), ('1958-12-01', 'Milan', (9.21, 45.4715), 'l'), ('1959-05-16', 'London', (-.0705, 51.5724), 'l'), ('1960-02-20', 'São Paulo', (-46.639, -23.525), 'r'), ('1960-11-13', 'Miami', (-80.141, 25.782), 'r'), ('1961-12-16', 'Minneapolis', (-93.10, 44.89), 'ul'), ('1958-11-11', 'Rome', (12.5257, 41.9183), 'r'), ('1963-08-06', 'Manchester', (-2.2596, 53.5165), 'ul'), ('1964-06-16', 'Amsterdam', (4.8736, 52.3064), 'ur')): nm(*q)
        s.named = []                                                   # (the owner, note 139: no town names coming up while the whole world is in the picture; the list is kept for the places that get their own zoom)
        s.stay(3.4); s.date('1956-03-25'); s.stay(.3)
        s.scene('9 Camp Gan Yisroel 5716'); s.go('gi', 4.4); s.date('1956-06-25'); g = [s.tag('Ellenville', (-74.396, 41.717), 'r', -1)]; s.cap('The Rebbe visits Camp Gan Yisroel', 5, .4); road = [tuple(p) for p in ROADS['ellenville']]; road = s.clean(road); s.way(road, .5, 3.6, hold=1.2, rebbe=True, raw=True); s.stay(5.6); s.way(road[::-1], 0, 3, hold=.5, rebbe=True, raw=True); s.stay(3.5)
        s.date('1956-06-26'); s.off(g, .5); s.scene('10 Kfar Chabad 5716'); s.go('east', 3.6); s.date('1956-07-10'); s.way(gc(SEVEN, (34.8491, 31.9901)), 0, 3.4, air=True, hold=.6, raw=True); s.stay(3.6)
        s.go('ey', 4.4); s.date('1956-07-13'); k = s.tag('Kfar Chabad', (34.8491, 31.9901), 'l', -1.2); s.cap('After terrorists attack Kfar Chabad, the Rebbe sends a group of bochurim to strengthen the chassidim there', 6.4, -.2); s.stay(6.6); s.off(k, .6); s.date('1956-07-20')
        s.scene('11 Ufaratzta 5718'); s.go('world', 2.6); s.date('1957-12-12'); s.cap('The Rebbe calls for Ufaratzta', 3.8, -.2); s.stay(3.6); s.date('1958-09-10'); s.stay(5.9); s.date('1964-06-30'); s.stay(.3)
        s.scene('12 Vov Tishrei 5725'); s.go('ohel', 4); s.date('1964-09-12'); s.cap('Vov Tishrei: histalkus of Rebbetzin Chana', 5, .3); s.stay(5.4); s.date('1964-09-13')
        s.scene('13 The Six-Day War'); s.go('eywar', 4.4); s.date('1967-06-03'); s.cap('Two days before the Six-Day War, the Rebbe launches Mivtza Tefillin', 5.4, .1); s.stay(5.6); s.date('1967-06-04'); s.stay(5.2); s.date('1967-06-10'); s.stay(1.6); s.date('1967-06-11')
        s.scene('14 Los Angeles 5729'); s.go('la', 4.8); s.date('1969-03-15'); l = s.tag('Los Angeles', (-118.445, 34.066), 'r', .2); s.pick['la'] = s.f + 12; s.cap("Shlomo Cunin, the Rebbe's shliach to California, opens the world's first Chabad House in Los Angeles", 6.6, .2); s.stay(6.8); s.off(l, .4); s.date('1969-03-25')
        s.scene('15 Mivtzoim 5734'); s.go('ohel', 4.6); s.date('1974-06-05'); b = [s.tag(n, ll, 'c', -1, sz=0) for n, ll in ()]; s.cap('The Rebbe launches Mivtza Torah, Mezuzah, Tzedakah and Bayis Malei Seforim', 5, .1); s.stay(5.4); s.cap('The first mitzvah tanks drive through New York', 5, .1); s.tanks = (s.f + 10, s.f + 330); s.stay(5.6); s.date('1974-06-25')
        s.scene('17 Shemini Atzeres 5738'); s.go('ohel', 4.15); s.date('1977-10-04'); s.cap('Shemini Atzeres: the Rebbe has a severe heart attack during hakafos', 4.8, .2); s.stay(5.1); s.date('1977-10-05'); s.cap('For more than a month he is treated in 770, in his room', 4.8, .1); s.stay(5.1); s.date('1977-11-11'); s.cap('Rosh Chodesh Kislev: the Rebbe goes home for the first time since the heart attack. Chassidim dance in 770 all night', 7, .1); s.stay(7.3); s.date('1977-11-12')
        s.scene('18 Iran 5739'); s.go('iran1', 4.4); s.date('1979-01-10'); q = [s.tag('*Tehran', (51.39, 35.69), 'r', -.6)]; s.cap('The Rebbe has over 1,800 Jewish children brought out of Iran', 5.6, .1); s.stay(3.6); s.off(q, .2); s.go('iran', 3.4); [s.way(np.vstack([gc((51.39, 35.69), (12.25, 41.8)), gc((12.25, 41.8), SEVEN)[1:]]), a, 3.4, air=True, hold=.5, raw=True, planes=True) for a in (0, 1.1, 2.2)]; s.stay(6.4); s.date('1979-04-20')
        s.scene('19 Lag BaOmer, 20 Tzivos Hashem'); s.go('world', 3); s.date('1980-05-04'); s.cap('The Rebbe institutes Lag BaOmer parades all over the world', 4.8, 0); s.stay(5); s.date('1980-09-20'); s.cap('The Rebbe founds Tzivos Hashem', 4, .2); s.stay(4.4); s.date('1981-01-10'); s.stay(3.6); s.date('1985-04-20'); s.stay(.2)
        s.scene('21 The seforim, dollars, Hei Teves'); s.go('ohel', 4.2); s.date('1985-07-01'); s.cap("It is discovered that seforim are being taken from the Frierdiker Rebbe's library", 5.2, .1); s.stay(5.5); s.date('1986-04-20'); s.cap('The Rebbe begins giving out dollars every Sunday', 4, .1); s.stay(4.3); s.date('1987-01-06'); s.cap('Hei Teves, Didan Notzach: the court rules the library belongs to Agudas Chassidei Chabad. Chassidim dance in 770 for seven days', 7.4, .1); s.stay(7.7); s.date('1987-01-07')
        s.scene('22 Kinus, Chof-Beis Shevat'); s.go('world', 3.6); s.date('1987-11-21'); s.kinus = (s.f - 20, s.f + 290); s.cap('Shluchim from all over the world come to 770 for the first Kinus HaShluchim', 5, -.2); s.stay(5.2); s.date('1987-11-22'); s.go('ohel', 4); s.date('1988-02-10'); s.cap('Chof-Beis Shevat: histalkus of Rebbetzin Chaya Mushka', 5, .2); s.stay(5.4); s.date('1988-02-11')
        s.go('world', 3.4); s.date('1988-06-01'); s.stay(3.4); s.date('1991-02-20'); s.stay(.1)
        s.scene('24 Chof-Ches Nissan 5751'); s.go('ohel', 4); s.date('1991-04-12'); s.cap('Chof-Ches Nissan: “Tut altz vos ir kent”', 5, .2); s.stay(5.6); s.date('1991-04-13')
        s.scene('25 Chof-Zayin Adar 5752, 5754'); s.go('ohel', 4.2); s.date('1992-03-02'); a = [s.tag('*The Ohel', OHEL, 'r', -1)]; s.at_ohel = s.f; s.cap('Chof-Zayin Adar: the Rebbe has a stroke at the Ohel', 5, .2); s.stay(7); s.date('1992-03-03'); s.stay(2.2); s.date('1994-03-10'); s.cap('Chof-Zayin Adar: the Rebbe has a second stroke', 4.4, .1); s.stay(4.7); s.date('1994-03-11')
        s.scene('26 Gimmel Tammuz'); s.stay(1.4); s.date('1994-06-12'); s.cap('Gimmel Tammuz: histalkus of the Rebbe. He is buried at the Ohel, beside the Frierdiker Rebbe', 7, .1); s.way(s.ohel, 2, 3.2, grey=True, hold=1.2, rebbe=True, raw=True); s.last = s.f + 420; s.stay(7.7); s.off(a, .5); s.date('1994-06-13')
        s.scene('27 Until today'); s.go('world', 4.4); s.mini_ny = s.f - 40; s.date('1994-09-01'); s.stay(13); s.date('2016-01-01'); s.cap("Today, thousands of shluchim carry the Rebbe's shlichus to every corner of the world", 6.4, 4); s.stay(8); s.date('2026-12-24'); s.stay(3.4); s.cap('V’hu yig’aleinu v’yolicheinu komemiyus l’artzeinu, teikef u’miyad mamash', 5.6, 0); s.stay(6)
    def clean(s, road): P = XY(road); return fm.unhook(P, np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))], ratio=.6)[0]
    def way(s, P, at, sec, grey=False, air=False, hold=1., rebbe=False, raw=False, planes=False):
        P = np.asarray(P, float) if raw else XY(P); q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; a = s.f + round(at * 60); s.ways.append({'P': P, 'q': q, 'a': a, 'b': a + round(sec * 60), 'c': a + round((sec + hold) * 60), 'grey': grey, 'air': air, 'planes': planes})
        if rebbe: s.reb.append((a, a + round(sec * 60), P, q))
    # ---- everything that is worked out once
    def finish(s):
        n = s.n; s.cam = np.array(s.cam); k = sorted(s.K); X, Y = [], []
        for f, d in k:
            if X and f <= X[-1]: Y[-1] = max(Y[-1], d); continue
            X.append(f); Y.append(max(d, Y[-1] if Y else d))
        X.append(max(n, X[-1] + 1)); Y.append(Y[-1]); from scipy.interpolate import PchipInterpolator; s.t = np.maximum.accumulate(PchipInterpolator(X, Y)(np.arange(n)) + 1e-6); s.titles()
        t = s.t; first = lambda d: int(np.searchsorted(t, d)); P, F, G, Bk = [], [], [], []; t0 = t[0]
        def put(x, y, f, out=None): P.append((x, y)); F.append(f); G.append(10 ** 9 if out is None else out)
        E = [(*SEVEN, 236), (*TT, s.pick['tt']), *s.early, (2.4964, 48.6953, s.pick['brunoy']), (34.777, 32.066, s.scene_f('4 Lod') + 150)]
        for x, y, f in E: put(x, y, f)
        for i, (x, y, a) in enumerate(GAN): put(x, y, first(day(a)), first(day(GAN[i + 1][2])) if i < 2 else None)
        for x, y, a, b, _ in s.data['morocco']: put(x, y, first(day(a)), first(day(b)) if b else None)
        near = lambda x, y, q, km: math.hypot((x - q[0]) * math.cos(math.radians(y)), y - q[1]) * 111.2 < km
        for x, y, d, sure, out in s.data['dots']:
            if near(x, y, (-74.1, 40.9), 8) and d < '1930': continue      # (Anshe Lubavitch: not of this story)
            f = first(day(d)); g8 = s.scene_f('8 Mor') + 60 * 14
            if near(x, y, SEVEN, .5) and d < '1941' or .01 < math.hypot(x - SEVEN[0], y - SEVEN[1]) * 100 < .25: continue      # (what stands right beside 770: under its dot it looks like the point of a pin)
            if near(x, y, GAN[2][:2], .5) and d < '1957': continue
            if any(near(x, y, e, 6) for e in E[2:]) and d < '1947-06': continue
            if near(x, y, (34.849, 31.990), 2) and d < '1949': continue  # (Kfar Chabad is of 5709)
            if d < '1950' and not near(x, y, (34.8931, 31.9515), 2) and not near(x, y, (34.849, 31.990), 2): f = s.scene_f('4 Lod') + 150 if near(x, y, (35.2137, 31.7934), .1) else g8 + (len(P) * 7) % 60   # (the rest of the early ones, which are not told of, when the whole world comes in)
            put(x, y, f, first(day(out)) if out else None)
        s.P = XY(P); s.F = np.array(F); s.G = np.array(G); o = np.argsort(s.F, kind='stable'); s.P, s.F, s.G = s.P[o], s.F[o], s.G[o]
        for d, name, ll, sd in s.named:
            f = max(first(d), s.scene_f('8 Mor') + 60 * 14); s.tags.append([name, *xy(*ll), sd, f, s.scene_f('9 C') + 60 if f < s.scene_f('9 C') else min(f + 330, s.scene_f('12 Vov') + 60), 22, 'world'])
        for q in s.tags:
            if q[0] == 'Detroit': q[5] = first(day('1961-12-22'))         # (it stands over the dot of Minneapolis: it goes as that one comes)
        for name, ll, sd in getattr(s, 'ussr', ()):
            q = xy(*ll); f = [g for g, p in zip(s.F, s.P) if np.hypot(*(p - q)) < 45]
            if f and min(f) < s.ussr1 - 60: s.tags.append([name, *q, sd, max(min(f), s.ussr0 - 40), s.ussr1, 24])
            print(name, iso(s.t[min(f)]) if f and min(f) < s.n else None)
        for q in s.tags:                                               # (no name before its dot is there)
            if q[0][0] == '*' or not q[6]: continue
            m = (np.hypot(*(s.P - (q[1], q[2])).T) < 14) & (s.G > q[4]); f = s.F[m]
            if len(f) and q[4] < f.min() < q[5]: q[4] = int(f.min())
        s.changes(); s.spots(); s.trips(); s._put = []; s.seat()
    def scene_f(s, t): return next(f for f, q in s.scenes if q.startswith(t))
    def changes(s):                                                    # when the map changes hands, in frames; each over three quarters of a second
        D = [d for d in s.w.days if day(d) > s.t[0]]; s.st = [ow._] + s.w.days; f0 = [int(np.searchsorted(s.t, day(d))) if day(d) > s.t[0] else -10 ** 6 for d in s.w.days]; s.cf = np.array([-10 ** 7] + f0)
    def mix(s, f):
        q = np.searchsorted(s.cf, np.arange(f - 22, f + 23, 2), 'right') - 1; k, n = np.unique(q, return_counts=True); return [(m / 23, s.st[i]) for i, m in zip(k, n)]
    def titles(s):
        n = s.n; t = np.floor(s.t).astype(int); r = np.zeros(n)
        for f in range(n): a, b = max(0, f - 20), min(n - 1, f + 20); r[f] = (s.t[b] - s.t[a]) / max(1, b - a) * 60
        k = np.where(r < 2.2, 2, np.where(r < 62, 1, 0))
        def smooth(k, m):
            while True:
                e = np.r_[0, np.nonzero(np.diff(k))[0] + 1, n]; L = np.diff(e); j = [i for i in range(len(L)) if L[i] < m and 0 < i < len(L) - 1]
                if not j: return k
                i = min(j, key=lambda i: L[i]); k[e[i]:e[i + 1]] = min(k[e[i] - 1], k[e[i + 1]]) if min(k[e[i] - 1], k[e[i + 1]]) != k[e[i]] else max(k[e[i] - 1], k[e[i + 1]])
        k = smooth(k, 40); s.DS = []; mem = {}
        for d, q in zip(t, k):
            e = D0 + datetime.timedelta(days=int(d)); key = (int(d), q)
            if key not in mem: dd, m, y = heb(int(d) * 86400000); mem[key] = (gem(y % 1000), str(e.year)) if q == 0 else (f'{m} {gem(y % 1000)}', f'{MO[e.month - 1]} {e.year}') if q == 1 else (f'{gem(dd)} {m} {gem(y % 1000)}', f'{e.day} {MO[e.month - 1]} {e.year}')
            s.DS.append(mem[key])
        while True:                                                    # (no date up for a blink: it goes straight on to the next)
            e = [0] + [f for f in range(1, n) if s.DS[f] != s.DS[f - 1]] + [n]; j = [i for i in range(len(e) - 2) if e[i + 1] - e[i] < 14]
            if not j: break
            i = min(j, key=lambda i: e[i + 1] - e[i]); s.DS[e[i]:e[i + 1]] = [s.DS[e[i + 1]]] * (e[i + 1] - e[i])
    def spots(s):
        """each country's name: one place in the middle of its land, as large as its land lets it be"""
        import shapely; ne = s.w.names(); U = s.w.U[.16][0]; G = {}; s.lab = {}
        for u, L in U.items(): G[u] = shapely.union_all([shapely.make_valid(shapely.Polygon(q[0])) for q in L if len(q[0]) > 3])
        s.when = {}
        for i, d in enumerate(s.st):
            own = {}
            for u in U: own.setdefault(ow.owner(u, d), []).append(u)
            for o, us in own.items():
                if ':' in o and o != 'FRA:MAR': continue
                s.when.setdefault((o, tuple(sorted(us))), []).append(i)
        A = {'SUN': (92, 62), 'USA': (-98.5, 39.3), 'CAN': (-101, 57.5), 'RUS': (96, 62), 'YUG': (19.2, 44.1), 'CSK': (17.3, 49.35), 'DDR': (13, 52.3), 'ISR': (34.9, 30.9), 'VNS': (107.9, 13.2), 'YMD': (48.5, 15.6), 'EGY': (29.6, 27), 'CHN': (103, 35.5), 'IND': (78.8, 22.5), 'BRA': (-52.5, -9.5), 'AUS': (134, -25), 'DZA': (2.6, 28), 'ZAF': (23.5, -30.2), 'IDN': (113.6, -.9), 'KAZ': (67, 48.3), 'FRA': (2.4, 46.7), 'GRL': None, 'JOR': (36.6, 31.0), 'SYR': (38.6, 35), 'PAK': (68.5, 29.3), 'NOR': (9.5, 61.3), 'CHL': None, 'GBR': (-1.6, 52.9), 'MAR': (-6.4, 32.1), 'FRA:MAR': (-6.4, 32.1)}
        for (o, us), I in s.when.items():
            if o in A and A[o] is None: continue
            p = A.get(o) or (ne[o][1:] if o in ne else None); t = 'MOROCCO' if o == 'FRA:MAR' else 'WEST\nGERMANY' if o == 'DEU' and 'DDR' not in us else ow.NAME.get(o) or (ne[o][0].upper() if o in ne else o)
            if p is None: continue
            if o == 'DEU' and 'DDR' not in us: p = (8.9, 50.6)
            x, y = xy(*p); g = shapely.union_all([G[u] for u in us]); shapely.prepare(g); q = t.split('\n'); w1 = max(width(v, 'm', 100, 8) for v in q) / 100; h1 = 1.3 * len(q); lo, hi = 1., 9000.
            gx, gy = np.meshgrid(np.linspace(-.5, .5, 13), np.linspace(-.42, .42, 5)); inside = lambda w: shapely.contains_xy(g, x + gx * w, y + gy * w * h1 / w1).mean()
            if inside(8) < .7: continue
            for _ in range(22):
                m = math.sqrt(lo * hi)
                if inside(m) >= .93: lo = m
                else: hi = m
            s.lab.setdefault(o, []).append((t, x, y, lo / w1, w1, h1, {i for i in I}))
        s.near = {}
        for o, ll, a, b, d0, d1 in NEAR:
            I = {i for i, d in enumerate(s.st) if d0 <= d < d1}; t, w1, h1 = next((L[0], L[4], L[5]) for L in s.lab[o]); s.near.setdefault(o, []).append((t, *xy(*ll), a, b, w1, h1, I))
    def trips(s):                                                      # the first Kinus: from every place there is, to New York
        a, b = s.kinus; r = np.random.default_rng(3); T = xy(*SEVEN); K = [i for i in range(len(s.P)) if s.F[i] < a and s.G[i] > b and math.hypot(s.P[i][0] - T[0], s.P[i][1] - T[1]) > 500]; r.shuffle(K); inv = lambda p: (math.degrees(p[0] / wo.R) + wo.LON0, s.lat(p[1])); s.kin = []
        cell = set()
        for i in K:
            c = (round(s.P[i][0] / 420), round(s.P[i][1] / 420))
            if c not in cell: cell.add(c); P = gc(inv(s.P[i]), SEVEN, 40); P[:, 0] = np.unwrap(P[:, 0], period=2 * math.pi * wo.R); s.kin.append((P, a + int(r.uniform(0, 60)), b - int(r.uniform(20, 90))))
    @staticmethod
    def lat(y):
        lo, hi = -84., 84.
        for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if wo.merc(m) > y else (lo, m)
        return lo
    # ---- a frame
    def details(s, n=26):
        """which map each frame is drawn from (world.LOD, world.REG), and near a change of it the other one and how much of that shows: the finer coast comes in softly, it does not jump (notes 195, 197). The map of a small region reaches no further than its own box, so it comes in after the change to it and is gone before the change from it"""
        L = [s.w.lod(*c) for c in s.cam]; J = [f for f in range(1, len(L)) if L[f] != L[f - 1]]; o = {f: (k, None, 0.) for f, k in enumerate(L)}; reg = lambda k: 0 if not isinstance(k, str) else 1 / wo.REG[k][1]; near = {}
        for j in J:
            A, B = L[j - 1], L[j]; a, b = (j, j + n) if reg(B) > reg(A) else (j - n, j) if reg(A) > reg(B) else (j - n // 2, j + n // 2)
            for f in range(max(0, a), min(len(L), b)):
                if L[f] not in (A, B) or (f in near and near[f] <= abs(f - j)): continue
                near[f] = abs(f - j); u = (f + .5 - a) / (b - a); u = u * u * (3 - 2 * u); o[f] = (B, A, 1 - u) if u > .5 else (A, B, u)
        return o
    def ground(s, f, mix):
        if 'det' not in s._w: s._w['det'] = s.details()
        a, b, u = s._w['det'][f]; F, M = s.w.base(*s.cam[f], mix, l=a)
        if b is not None and u > .004: F.getCanvas().drawImage(s.w.base(*s.cam[f], mix, l=b)[0].makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=float(u)))
        return F, M
    def draw(s, f, sub=False):
        cx, cy, sc = s.cam[f]; mix = s.mix(f); s.w.now = 1970 + s.t[f] / 365.25; F, M = s.ground(f, mix); c = F.getCanvas(); X = lambda p: (W / 2 + (p[0] - cx) * sc, H / 2 + (p[1] - cy) * sc)
        k0 = next((k for k, p in (('nyc', SEVEN), ('ca', (-118.3, 34.03))) if sc > 4 and abs(cx - xy(*p)[0]) < 90 and abs(cy - xy(*p)[1]) < 90), None)
        if k0: s.streets(c, M, sc, f, k0)
        s.lands(c, f, cx, cy, sc, mix, X); s.lines(c, f, sc, X); s.dots(c, f, cx, cy, sc); s.rebbe(c, f, sc, X); s.names(c, f, sc, X); s.minis(c, f, mix); s.title(c, f); return F
    def fade(s, f, a, b, n=30): return ease((f - a) / n) * ease((b - f) / n)
    def streets(s, c, M, sc, f, k0):
        S = s.nyc[k0]; q = s._c.setdefault(('st', k0), None) or s._c.__setitem__(('st', k0), {k: lpath(v) for k, v in S['roads'].items()}) or s._c[('st', k0)]; g = s._c.setdefault(('pk', k0), None) or s._c.__setitem__(('pk', k0), path(S['parks'])) or s._c[('pk', k0)]; a = ease((sc - 4) / 9); c.save(); c.concat(M); c.clipPath(s.w.c(('land', k0), lambda: path(s.w.land[k0])), skia.ClipOp.kIntersect, True)
        c.drawPath(g, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(150 * a), 158, 192, 138))); y = (s.t[f] / 365.25 + 1970)
        for k, w, al, z in (('side', .55, 95, ease((sc - 34) / 40)), ('ave', 1.2, 170, ease((sc - 12) / 14) if k0 == 'nyc' else a * .8), ('S1200', 1.7, 215, a), ('S1100', 2.2, 215, a * (ease((y - 1957) / 6) if k0 == 'nyc' else 1))):   # (the highways are of the 50's and 60's)
            if z > .02 and k in q: c.drawPath(q[k], skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=skia.ColorSetARGB(round(al * z), 253, 252, 246), StrokeWidth=w * (1 + .7 * ease((sc - 30) / 60)) / sc, StrokeCap=skia.Paint.kRound_Cap))
        c.restore()
    def countries(s, f, mix, X, sc):
        """the countries' names on a frame: text, place, size, strength, box"""
        wt = {s.st.index(d): m for m, d in mix}; up = {}
        for o, L in s.lab.items():
            B = {}
            for t, x, y, room, w1, h1, I in L:
                a = sum(m for i, m in wt.items() if i in I)
                if a > 0: q = B.setdefault((t, x, y), [0, 0, w1]); q[0] += a; q[1] += a * room
            for (t, x, y), (a, r, w1) in B.items():
                k = r / a * sc * .88; cap = 25 if o in ('USA', 'SUN', 'CAN', 'CHN', 'BRA', 'AUS', 'RUS', 'IND') else 21; z = min(cap * (1 + .5 * ease((sc - .15) / .7)), k); X0, Y0 = X((x, y)); al = a * ease((k - 10.5) / 3.5)
                if o == 'FRA:MAR': al *= ease((sc - .3) / .4)
                if al < .02 or not (30 < X0 < W - 30 and 30 < Y0 < H - 30): continue
                w = w1 * z / 2; al *= ease((X0 - w - 4) / 60) * ease((W - 4 - X0 - w) / 60) * ease((Y0 - z - 4) / 40) * ease((H - 4 - Y0 - z) / 40)
                up[o] = max(up.get(o, 0), al); yield t, X0, Y0, z, al, (X0 - w, Y0 - z * .7 * (1 + t.count('\n')), X0 + w, Y0 + z * .7 * (1 + t.count('\n')))
        for o, L in s.near.items():                                     # (close up, where the usual spot is out of the picture)
            for t, x, y, lo, hi, w1, h1, I in L:
                al = sum(m for i, m in wt.items() if i in I) * ease(math.log(sc / lo) / .3) * ease(math.log(hi / sc) / .3) * (1 - up.get(o, 0)); X0, Y0 = X((x, y)); z = (25 if o in ('USA', 'SUN') else 21) * 1.5; w = w1 * z / 2
                if al < .02 or not (30 < X0 < W - 30 and 30 < Y0 < H - 30): continue
                al *= ease((X0 - w - 4) / 60) * ease((W - 4 - X0 - w) / 60) * ease((Y0 - z - 4) / 40) * ease((H - 4 - Y0 - z) / 40); yield t, X0, Y0, z, al, (X0 - w, Y0 - z * .7, X0 + w, Y0 + z * .7)
    def planned(s):
        """the ways of the countries' names (part3_names.py): words, whose, where at each frame, when, how large the land lets them be; None if there are none for this timing"""
        if '_plan' not in s.__dict__:
            import os, part3_names as pn; s._plan = None
            if os.path.exists(pn.FILE) and not os.environ.get('NOPLAN3'):
                z = np.load(pn.FILE, allow_pickle=False)
                if int(z['n']) != s.n: print('part 3: the names were planned for another timing: python3 part3_names.py', flush=True)
                else:
                    s._plan = []; fr = z['fr']
                    for k in z.files:
                        if k[0] != 'w': continue
                        k = k[1:]; o, t = k.replace('~', '\n').split('|'); d = np.diff(np.r_[0, z['u' + k].astype(int), 0]); on = [(int(fr[a]) if a else -99, int(fr[b]) if b < len(fr) else s.n + 99) for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])]; w_ = z['w' + k]; seen = lambda f: (lambda c, p, g: abs((p[0] - c[0]) * c[2]) < W / 2 + g * float(z['h' + k][0]) * .38 and abs((p[1] - c[1]) * c[2]) < H / 2 + g * float(z['h' + k][1]) * .38)(s.cam[f], [np.interp(f, fr, w_[:, j]) for j in (0, 1)], float(pn.size(o, float(np.max(z['r' + k])), s.cam[f][2]))); on = [(a, b, a >= 0 and seen(a), b < s.n and seen(b)) for a, b in on]; rm = float(np.max(z['r' + k])); zz = lambda f: float(pn.size(o, rm, s.cam[min(s.n - 1, max(0, f))][2])) * (o != 'FRA:MAR' or s.cam[min(s.n - 1, max(0, f))][2] > .42); on = [(a, b, 2 if x and zz(a - 40) < pn.SMALL else x, 2 if y and zz(b + 40) < pn.SMALL else y) for a, b, x, y in on]; s._plan.append(dict(o=o, t=t, fr=fr, w=w_, on=on, room=z['r' + k], h1=float(z['h' + k][1])))      # (what is out of the picture when it comes or goes does not fade: note 285)
        return s._plan
    def crowd(s, f, b, cx, cy, sc):
        """how far a country's name lies under dots: once it can no longer be read it steps back (the United States from the 1980s, on the map of the world)"""
        P = (s.P - (cx, cy)) * sc + (W / 2, H / 2); m = (P[:, 0] > b[0]) & (P[:, 0] < b[2]) & (P[:, 1] > b[1] + 2) & (P[:, 1] < b[3] - 2); F, G = s.F[:len(P)][m], s.G[:len(P)][m]; R = s.radius(f, sc) + .9
        n = float((np.clip((f - F) / 120 + .5, 0, 1) * (G > f)).sum()); return ease((n * math.pi * R * R / ((b[2] - b[0]) * (b[3] - b[1])) - .09) / .12)
    def lands(s, c, f, cx, cy, sc, mix, X):
        N = s.planned()
        if N is not None:                                               # (as planned for the whole part: it steps back for nothing, and is off before a caption comes, not under it)
            import part3_names as pn; wt = {s.st.index(d): m for m, d in mix}
            for q in N:
                gz = ease((float(pn.size(q['o'], float(np.max(q['room'])), sc)) - 7.8) / (pn.SMALL - 7.8)) * (ease((sc - .3) / .3) if q['o'] == 'FRA:MAR' else 1)      # (a small country's name grows with its land till one can read it: 2)
                al = max((min(gz, ease((f - a + 90) / 60)) if x == 2 else ease((f - a) / 40) if x else float(f >= a)) * (min(gz, ease((b + 90 - f) / 60)) if y == 2 else ease((b - f) / 40) if y else float(f < b)) for a, b, x, y in q['on'])
                if al < .02: continue
                x, y = (np.interp(f, q['fr'], q['w'][:, j]) for j in (0, 1)); X0, Y0 = X((x, y)); a = sum(m for i, m in wt.items() if q['room'][i] > 0); i = max(wt, key=lambda i: wt[i] if q['room'][i] > 0 else -1); z = float(pn.size(q['o'], q['room'][i], sc))
                if z < 6 or a < .02 or not (-300 < X0 < W + 300 and -60 < Y0 < H + 60): continue
                for j, v in enumerate(q['t'].split('\n')): text(c, v, X0, Y0 + (j - (q['t'].count('\n')) / 2) * z * 1.3 + z * .36, 'm', round(z * 4) / 4, skia.ColorSetARGB(215, 44, 37, 35), al * min(1., a), z * .08, 'c', .55, 6)
            return
        for t, X0, Y0, z, al, b in s.countries(f, mix, X, sc):
            al *= s.dim(f, b, True) * (1 - s.crowd(f, b, cx, cy, sc))
            for j, v in enumerate(t.split('\n')):
                if al > .02: text(c, v, X0, Y0 + (j - (t.count('\n')) / 2) * z * 1.3 + z * .36, 'm', round(z * 4) / 4, skia.ColorSetARGB(215, 44, 37, 35), al, z * .08, 'c', .55, 6)
    def seat(s):
        """the towns' names keep off each other (the countries' names go round them: part3_names.py): each takes the first free side for its whole time, or, on the world map, is left off"""
        out = []
        for q in sorted(s.tags, key=lambda q: q[4]):
            n = q[0].lstrip('*'); w = width(n, 's', q[6]) if q[6] else 0; a, b = int(q[4]), int(min(q[5], s.n - 1, q[4] + 60 * 40)); best = None
            if not w: out.append(q); continue
            F = []
            for f in range(a + 10, max(a + 11, b - 9), 12):
                cx, cy, sc = s.cam[f]; X = lambda p: ((p[0] - cx) * sc + W / 2, (p[1] - cy) * sc + H / 2); x, y = X((q[1], q[2]))
                if -20 < x < W + 20 and -20 < y < H + 20: F.append((x, y, s.gap(f, sc, n), [], [o[-1](f) for o in s._put if o[0] < f < o[1]] + [s.tagbox(*X((x_, y_)), n_, s.gap(f, sc, n_), z_, d_) for n_, x_, y_, d_, z_, a_ in s.always(f) if a_ > .1], (s.P[:bisect.bisect_right(s.F, f)] - (cx, cy)) * sc + (W / 2, H / 2)))
            for i, sd in enumerate([q[3]] + [v for v in ('ul', 'dl', 'ur', 'dr', 'u', 'd', 'l', 'r') if v != q[3]]):
                hit = lambda A, B, m: A[0] - m < B[2] and B[0] < A[2] + m and A[1] - m < B[3] and B[1] < A[3] + m; c1 = c2 = c3 = 0
                for x, y, g, C, T, D in F: A = s.tagbox(x, y, n, g, q[6], sd); c1 += any(hit(A, v, 5) for v in C); c2 += any(hit(A, v, 3) for v in T); c3 += int(((D[:, 0] > A[0] - 3) & (D[:, 0] < A[2] + 3) & (D[:, 1] > A[1] - 3) & (D[:, 1] < A[3] + 3)).sum() > 0)
                v = (100 * (c1 + c2) + 6 * c3) / max(1, len(F)) + .5 * i
                if best is None or v < best[0]: best = (v, sd, c1 + c2)
            if q[3] != best[1] or best[2]: print('name', n, iso(s.t[a]), q[3], '->', best[1], 'left off' if best[2] and len(q) > 7 else 'still touching' if best[2] else '')
            if best[2] and len(q) > 7: continue
            q[3] = best[1]; out.append(q)
            def box(f, q=q, n=n, sd=best[1]): cx, cy, sc = s.cam[f]; return s.tagbox((q[1] - cx) * sc + W / 2, (q[2] - cy) * sc + H / 2, n, s.gap(f, sc, n), q[6], sd)
            s._put.append((a, q[5], box))
        s.tags[:] = out
    def gap(s, f, sc, n):
        """how far a name's nearest letter stands from the middle of its dot (the Rebbe's ring is bigger than a dot)"""
        g = s.radius(f, sc) + 6.2; return max(g, s.ring(sc) + 5) if n in ('770', 'New York', 'The Ohel') else g
    def ring(s, sc): return 9.5 * float(np.interp(math.log(sc), [math.log(.05), math.log(.7)], [.62, 1]))
    def seatat(s, n, sz, g, sd):
        """a name's left end and its baseline, from its dot (film.py places(); taken between two whole px, so that it glides while the camera zooms)"""
        i = ('r', 'l', 'u', 'd', 'ur', 'dr', 'ul', 'dl').index(sd); a = math.floor(g); u = g - a; (x0, y0), (x1, y1) = (fm.places(n, 's', sz, v)[i] for v in (a, a + 1)); return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
    def tagbox(s, x, y, n, g, sz, sd):
        w = s._w.setdefault((n, sz), width(n, 's', sz)); dx, dy = s.seatat(n, sz, g, sd); return x + dx, y + dy - sz * .8, x + dx + w, y + dy + sz * .1
    def boxes(s, f):
        o = [((40, 40, 470, 180), 1.)] + [(b, m) for b, m in (((30, 512, 196, 968), s.mini_a(f)), *(((q[0] - 6, q[1] - 26, q[2] + 6, q[3] + 10), s.mini_a(f, k)) for k, (q, *_) in s.MINI.items() if k != 'ey')) if m > .02]
        for q in s.caps:
            if q['f0'] - 2 < f < q['f1'] + 2: w, L = s.cap_lines(q); o.append(((W / 2 - w / 2 - 20, H - 104 - 56 * (len(L) - 1), W / 2 + w / 2 + 20, H), s.fade(f, q['f0'], q['f1'])))
        cx, cy, sc = s.cam[f]; s._t = []
        for n, x, y, sd, sz, a in s.always(f): s._t.append((s.tagbox(W / 2 + (x - cx) * sc, H / 2 + (y - cy) * sc, n, s.gap(f, sc, n), sz, sd), a))
        for q in s.tags:
            if q[4] < f < q[5]: n = q[0].lstrip('*'); s._t.append((s.tagbox(W / 2 + (q[1] - cx) * sc, H / 2 + (q[2] - cy) * sc, n, s.gap(f, sc, n), q[6], q[3]), ease((f - q[4]) / 30) * ease((q[5] - f) / 30)))
        return o
    def dim(s, f, b, towns=False):
        a = 1.
        for t, k in s._b if s.__dict__.get('_bf') == f else s.__dict__.update(_bf=f, _b=s.boxes(f)) or s._b: q = math.hypot(max(t[0] - b[2], b[0] - t[2], 0), max(t[1] - b[3], b[1] - t[3], 0)); a *= 1 - k * (1 - min(1, q / 14))
        for t, k in s._t if towns else []: q = math.hypot(max(t[0] - b[2], b[0] - t[2], 0), max(t[1] - b[3], b[1] - t[3], 0)); a *= 1 - k * (1 - min(1, q / 8))
        return a
    def radius(s, f, sc): y = 1970 + s.t[f] / 365.25; w = 3.5 - 1.1 * ease((y - 1965) / 40); return float(np.interp(math.log(sc), [math.log(v) for v in (.05, .16, .74, 3, 30, 95)], [w, w + .5, 5.6, 6.4, 7.4, 8.4]))
    def under(s, f):
        """where there are words over the map (the date, a caption): a dot there steps back, so that it does not show between the letters"""
        o = [((64, 58, 66 + max(width(s.DS[f][0], 'h', 64), width(s.DS[f][1], 'r', 30)), 162), 1.)]
        for q in s.caps:
            if q['f0'] <= f < q['f1']: w, L = s.cap_lines(q); o.append(((W / 2 - w / 2, H - 98 - 56 * (len(L) - 1), W / 2 + w / 2, H - 50), s.fade(f, q['f0'], q['f1'])))
        return o
    def dots(s, c, f, cx, cy, sc, box=None, r=None):
        x0, y0, x1, y1 = box or (0, 0, W, H); r = r or s.radius(f, sc); n = bisect.bisect_right(s.F, f); P = (s.P[:n] - (cx, cy)) * sc + ((x0 + x1) / 2, (y0 + y1) / 2); m = (P[:, 0] > x0 - 12) & (P[:, 0] < x1 + 12) & (P[:, 1] > y0 - 12) & (P[:, 1] < y1 + 12) & (s.G[:n] + 60 > f); I = np.nonzero(m)[0]
        rim, ink = skia.Paint(AntiAlias=True, Color=skia.Color(*PAPER)), skia.Paint(AntiAlias=True, Color=skia.Color(*BLUE)); old = [i for i in I if f - s.F[i] >= 70 and s.G[i] > f]; R = r + (1.5 if r > 4.5 else .9)
        T = [] if box else s.under(f); U = {i: math.prod(1 - k * (1 - min(1, math.hypot(max(b[0] - P[i, 0], P[i, 0] - b[2], 0), max(b[1] - P[i, 1], P[i, 1] - b[3], 0)) / 10)) for b, k in T) for i in I if any(b[0] - 10 < P[i, 0] < b[2] + 10 and b[1] - 10 < P[i, 1] < b[3] + 10 for b, k in T)}; old = [i for i in old if i not in U]
        for x, y in P[old]: c.drawCircle(float(x), float(y), R, rim)
        for x, y in P[old]: c.drawCircle(float(x), float(y), r, ink)
        for i in I:
            t = f - s.F[i]
            if t >= 70 and s.G[i] > f and i not in U: continue
            x, y = map(float, P[i]); a = ease(t / 24) * (1 - ease((f - s.G[i]) / 60)) * U.get(i, 1); k = 1 + .5 * math.sin(math.pi * min(1, t / 70)) ** 2 if t < 70 else 1
            if t < 70: c.drawCircle(x, y, r * (1 + 3.2 * ease(t / 70)), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(90 * a * (1 - ease(t / 70))), *BLUE)))
            c.drawCircle(x, y, R * k, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * a), *PAPER))); c.drawCircle(x, y, r * k, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * a), *BLUE)))
    def lines(s, c, f, sc, X):
        st = lambda col, w, a, **k: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=skia.ColorSetARGB(round(255 * a), *col), StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap, **k)
        first, then = [], []                                           # (every line's light edge first, then the lines: nothing breaks where two of them meet; notes 232, 235)
        for w in s.ways:
            if not w['a'] <= f <= w['c'] + 40: continue
            u = ease((f - w['a']) / (w['b'] - w['a'])); L = w['q'][-1] * u; k = np.searchsorted(w['q'], L); P = w['P'][:max(1, k)]; e = np.array([np.interp(L, w['q'], w['P'][:, i]) for i in (0, 1)]); P = np.vstack([P, e]); a = 1 - ease((f - w['c']) / 36); col = (112, 108, 104) if w['grey'] else BLUE if w['air'] else (158, 44, 36)
            if w['air']:
                p, q, g = fm.dashes(P, sc, lambda Q: np.stack(X(np.asarray(Q, float).T), 1), 9, .02)      # (the dashes stand still on the map: note 230)
                for r, z in ((p, 1), (q, g)):
                    if z > .02: first.append((r, st(PAPER, 5.6 * z, .75 * a), True)); then.append((r, st(col, 3.6 * z, a), True))
            else: p = skia.Path(); p.addPoly([skia.Point(*X(q)) for q in P], False); first.append((p, st((250, 247, 240), 9.5, .6 * a), False)); then.append((p, st(col, 5, a), False))
        for p, q, air in first + then:
            if air: c.save(); c.clipRect(skia.Rect(*s.under(f)[0][0]).makeOutset(9, 4), skia.ClipOp.kDifference)   # (not through the date)
            c.drawPath(p, q)
            if air: c.restore()
        a, b = s.kinus
        if a - 5 < f < b + 40:
            for P, t0, t1 in s.kin:
                u = ease((f - t0) / (t1 - t0)); m = len(P) - 1
                if u <= 0 or u >= 1: continue
                k = u * m; tail = max(0, k - 7); Q = [np.array([np.interp(v, np.arange(m + 1), P[:, i]) for i in (0, 1)]) for v in np.linspace(tail, k, 9)]; al = ease(u / .08) * ease((1 - u) / .06)
                for o in (-1, 0, 1):                                   # (over the Pacific: out at one side of the map, in at the other)
                    q = [X((z[0] + o * 2 * math.pi * wo.R, z[1])) for z in Q]
                    if not any(-20 < z[0] < W + 20 for z in q): continue
                    for (x, y), (x2, y2), v in zip(q, q[1:], np.linspace(.1, .8, 8)): c.drawLine(x, y, x2, y2, st(BLUE, 1.9, v * al))
                    c.drawCircle(*q[-1], 3.2, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * al), *BLUE)))
        a, b = s.tanks
        if a - 5 < f < b + 60: s.tank(c, f, X, a, b)
    def tank(s, c, f, X, a, b):                                        # mitzvah tanks: from Crown Heights out along the avenues
        T = s._c.get('tk')
        if T is None:
            import networkx as nx; from scipy.spatial import cKDTree; g = nx.Graph(); key = lambda p: (round(float(p[0]) * 20), round(float(p[1]) * 20))
            for l in s.nyc['nyc']['roads']['S1200'] + s.nyc['nyc']['roads']['ave']:
                for p, q in zip(l[:-1], l[1:]): g.add_edge(key(p), key(q), weight=float(np.hypot(*(p - q))))
            big = max(nx.connected_components(g), key=len); N = np.array(sorted(big)); tr = cKDTree(N); at = lambda ll: tuple(N[tr.query(np.array(xy(*ll)) * 20)[1]]); h = at(SEVEN); T = []
            for ll in ((-73.985, 40.757), (-73.99, 40.735), (-73.982, 40.578), (-73.83, 40.76), (-73.79, 40.71), (-73.90, 40.86), (-73.95, 40.80), (-74.02, 40.63), (-73.88, 40.74)): P = np.array(nx.shortest_path(g, h, at(ll), weight='weight'), float) / 20; T.append((P, np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]))
            s._c['tk'] = T
        for i, (P, q) in enumerate(T):
            u = min(1, max(0, (f - a - i * 9) / (b - a - 90))) * q[-1]; al = ease((f - a - i * 9) / 20) * ease((b + 40 - f) / 40)
            if al <= .01: continue
            x, y = X([np.interp(u, q, P[:, j]) for j in (0, 1)]); x2, y2 = X([np.interp(min(q[-1], u + .4), q, P[:, j]) for j in (0, 1)]); x1, y1 = X([np.interp(max(0, u - .4), q, P[:, j]) for j in (0, 1)]); r = math.degrees(math.atan2(y2 - y1, x2 - x1)); c.save(); c.translate(x, y); c.rotate(r)
            c.drawRoundRect(skia.Rect.MakeXYWH(-12, -6.5, 24, 13), 3, 3, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * al), *PAPER))); c.drawRoundRect(skia.Rect.MakeXYWH(-10.4, -5, 20.8, 10), 2.4, 2.4, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * al), *BLUE))); c.drawRect(skia.Rect.MakeXYWH(5.4, -3.6, 2.6, 7.2), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(230 * al), *PAPER))); c.restore()
    def rebbe(s, c, f, sc, X):                                         # the red ring: the Rebbe, in New York from June 1947
        p = xy(*SEVEN); a = 1 - ease((f - s.last) / 60)
        if f < s.scene_f('2 A') + 200: u = ease((f - 60) / 170); q = xy(-73.991, 40.771); p = (q[0] + (p[0] - q[0]) * u, q[1] + (p[1] - q[1]) * u)
        for t0, t1, P, q in s.reb:
            if f >= t0 and (f <= t1 or t1 == s.reb[-1][1] or np.hypot(*(P[-1] - xy(*SEVEN))) > 1 and f < next((r[0] for r in s.reb if r[0] > t0), t1)): u = ease((f - t0) / (t1 - t0)) * q[-1]; p = [float(np.interp(u, q, P[:, i])) for i in (0, 1)]
        if f >= s.at_ohel - 200 and f < s.at_ohel + 264: p = xy(*OHEL)                      # (home again the same day, before the date runs on)
        elif s.at_ohel + 264 <= f < s.at_ohel + 424: u = ease((f - s.at_ohel - 264) / 150); P = s.ohel[::-1]; q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; p = [float(np.interp(u * q[-1], q, P[:, i])) for i in (0, 1)]
        if a <= .01: return
        k = s.ring(sc) / 9.5; x, y = X(p)
        for r, col in ((9.5, (158, 44, 36)), (2.6, PAPER)): c.drawCircle(x, y, r * k, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * a), *col)))
    def join(s):
        """the towns' names as Part 2 leaves them on its last frame: name, place, look, side (names_plan/part2_end.json, written by `python3 part3.py join` after Part 2's names are planned)"""
        if '_join' not in s.__dict__: s._join = [tuple(v) for v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'names_plan', 'part2_end.json')))]
        return s._join
    def always(s, f):
        """770 and New York: named by how close one is, on the same side every time (the first way in: as large as Part 2 leaves New York)"""
        sc = s.cam[f][2]; l = math.log(sc)
        for n, sd, a in (('770', 'ur', ease((l - math.log(7)) / .36)), ('New York', 'dr', ease((l - math.log(.34)) / .4) * (1 - ease((l - math.log(4.8)) / .34)))):
            if a > .02: x, y = xy(*SEVEN) if n == '770' or f > 400 else xy(-73.991, 40.771); yield n, x, y, sd, 36 if n != '770' and f < 400 else 27, a
    def names(s, c, f, sc, X):
        for n, ll, kd, q in s.join() if f < 400 else ():
            k, sz, dot, o = fm.Film.ST[kd.rstrip('+')]; X0, Y0 = X(xy(*ll)); bx = fm.Film.boxes(type('o', (), {'_w': s._w, 'ST': fm.Film.ST, 'GAP': fm.Film.GAP})(), n, kd, X0, Y0)[q]; al = 1 - ease((math.log(sc) - math.log(4.8)) / .34) if n == 'New York' else 1 - ease((f - 16) / 40)
            if al < .02: continue
            for r, col in ((dot, (251, 249, 244, 255)), (dot * .68, (33, 29, 26, 225))) if n != 'New York' else ():    # (the Rebbe's own dot stands on New York)
                c.drawCircle(X0, Y0, r, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(col[3] * al), *col[:3])))
            text(c, n, (bx[0] + bx[2]) / 2, Y0 + sz * .34 if q < 2 else bx[3] - sz * .1 if q in (2, 4, 6) else bx[3], k, sz, INK, al * o, 0, 'c', .92, 9)
        for n, x, y, sd, sz, a in s.always(f):
            x, y = X((x, y))
            if n == 'New York' and f < 400: continue                       # (drawn above, exactly as Part 2 leaves it)
            if -20 < x < W + 20 and -20 < y < H + 20: bx = s.tagbox(x, y, n, s.gap(f, sc, n), sz, sd); text(c, n, bx[0], bx[3] - sz * .1, 's', sz, INK, a, 0, 'l', .95, 10)
        for q in s.tags:
            n, x, y, sd, a, b, sz = q[:7]; own = n[0] == '*'; n = n.lstrip('*')
            if not a - 2 < f < b + 2 or not sz: continue
            al = ease((f - a) / 30) * (1 - ease((f - b + 30) / 30)); x, y = X((x, y))
            if len(q) > 7: al *= 1 - ease((math.log(sc) - math.log(.062)) / .5)
            if al < .02 or not (-20 < x < W + 20 and -20 < y < H + 20): continue
            bx = s.tagbox(x, y, n, s.gap(f, sc, n), sz, sd); al *= s.dim(f, (bx[0], bx[1], bx[2], bx[3] - sz * .1))
            if own and al > .02: c.drawCircle(x, y, 5.2, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * al), *PAPER))); c.drawCircle(x, y, 3.5, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(225 * al), 33, 29, 26)))
            if al > .02: text(c, n, bx[0], bx[3] - sz * .1, 's', sz, INK, al, 0, 'l', .95, 10)
    # (note 288, 292: New York, and with it Paris, South Florida and Los Angeles, in the last minute only)
    MINI = {'nyc': ((206, 700, 440, 926), (-74.02, 40.80), 2.65, 'New York'), 'ey': ((40, 540, 190, 926), (35.06, 31.42), .735, 'Eretz Yisroel'), 'la': ((40, 392, 226, 494), (-117.95, 33.78), .8, 'Los Angeles'), 'fl': ((744, 730, 880, 926), (-80.25, 26.2), 1.25, 'South Florida'), 'par': ((650, 340, 836, 500), (2.36, 48.86), 2.8, 'Paris')}
    def mini_a(s, f, k='ey'):
        cx, cy, sc = s.cam[f]; return ease((f - (s.mini if k == 'ey' else s.mini_ny) + 40) / 60) * (1 - ease((math.log(sc) - math.log(.055)) / .28))
    def minis(s, c, f, mix):
        """the small maps: Eretz Yisroel from the first view of the world on, New York from 1994 (there were four or five places in the whole city until 1970, 55 in 1994)"""
        for k, (b, ll, sc, n) in s.MINI.items():
            a = s.mini_a(f, k)
            if a < .02: continue
            w, h = b[2] - b[0], b[3] - b[1]; o = tuple((round(m, 2), d) for m, d in mix) if k == 'ey' else 0; q = ('mini', k, o); x, y = xy(*ll)
            if q not in s._c: s._c[q] = s.w.base(x, y, sc, mix, w * 2, h * 2, 2)[0].makeImageSnapshot()
            r = skia.Rect.MakeLTRB(*b); c.saveLayerAlpha(None, round(255 * a)); c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 5, 5), skia.ClipOp.kIntersect, True); c.drawImageRect(s._c[q], r, skia.SamplingOptions(skia.CubicResampler.Mitchell())); s.dots(c, f, x, y, sc, b, 2.7)
            if k == 'nyc' and f < s.last + 60: X_, Y_ = [(p - v) * sc + (b[i] + b[i + 2]) / 2 for i, (p, v) in enumerate(zip(xy(*SEVEN), (x, y)))]; al = 1 - ease((f - s.last) / 60); [c.drawCircle(X_, Y_, r_, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * al), *col))) for r_, col in ((6, (158, 44, 36)), (1.8, PAPER))]
            c.restore(); c.drawRRect(skia.RRect.MakeRectXY(r, 5, 5), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Color=skia.ColorSetARGB(210, 250, 248, 242))); text(c, n, (b[0] + b[2]) / 2, b[1] - 10, 'm', 21, INK, 1, 0, 'c', .9, 9); c.restore()
    def cap_lines(s, q): return fm.Film.caps(type('o', (), {'_cap': s._w.setdefault('cap', {})})(), q)
    def title(s, c, f):
        text(c, s.DS[f][0], 64, 108, 'h', 64, INK, 1, 0, 'l', .9, 12); text(c, s.DS[f][1], 66, 156, 'r', 30, skia.ColorSetARGB(215, 33, 29, 26), 1, 0, 'l', .95, 12); a = ease((f - s.mini) / 60) * (1 - ease((math.log(s.cam[f][2]) - math.log(.055)) / .28))
        if a > .02: c.drawCircle(47, 952, 6.4, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * a), *PAPER))); c.drawCircle(47, 952, 5, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(round(255 * a), *BLUE))); text(c, 'Chabad mosdos', 62, 959, 'r', 22, INK, a, 0, 'l', .95, 10)
        for q in s.caps:
            if not q['f0'] <= f < q['f1']: continue
            al = s.fade(f, q['f0'], q['f1']); L = s.cap_lines(q)[1]
            for j, l in enumerate(L): text(c, l, W / 2, H - 64 - (len(L) - 1 - j) * 56, 'm', 42, INK, al, 0, 'c', .94, 13)
def part(P, a, b, p):
    import cv2, subprocess; cv2.setNumThreads(1); w = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '60', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-x264-params', 'keyint=300:ipratio=1.1:pbratio=1.1', '-threads', '1', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', p], stdin=subprocess.PIPE)
    for f in range(a, b): w.stdin.write(np.ascontiguousarray(P.draw(f).toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]).tobytes())
    w.stdin.close(); sys.exit(w.wait())
def part2_end():
    F = fm.Film('paris'); f = len(F.sc) - 1; import prep_common as pc; tr = pc.tr(F.area)[1]; o = []
    for i, R in F.P.items():
        r = next(((q, k) for a, b, q, k, _, _ in R if a <= f < b), None); n, x, y = F.T[i][:3]; X, Y = (x - F.ck[f][0]) * F.sc[f] + W / 2, (y - F.ck[f][1]) * F.sc[f] + H / 2
        if r and -200 < X < W + 200 and -100 < Y < H + 100: o.append([n, list(tr.transform(x * 1000, -y * 1000)), F.sized(i, f)[-1][0] + '+' * (r[1][-1] == '+'), r[0]])
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'names_plan', 'part2_end.json'), 'w')); print(o)
if __name__ == '__main__' and sys.argv[1:] == ['join']: part2_end(); sys.exit()
if __name__ == '__main__':
    import time; t = time.time(); P = Part3(); print('frames', P.n, 'min', round(P.n / 3600, 2), 'dots', len(P.P), 'ready', round(time.time() - t, 1), flush=True); w = sys.argv[1]
    if w == 'scenes':
        for i, (f, q) in enumerate(P.scenes): print(f, round(f / 60, 1), iso(P.t[f]), q)
        for q in P.caps:
            r = len(q['text'].split()) / ((q['f1'] - q['f0']) / 60 - .5)
            if r > 3.3: print('fast', round(r, 1), q['text'])
    elif w == 'still':
        for f in map(int, sys.argv[3:]): t = time.time(); P.draw(f).makeImageSnapshot().save(f'{sys.argv[2]}{f:05d}.jpg', skia.kJPEG, 92); print(f, round(time.time() - t, 2), end='  ', flush=True)
    else:
        import multiprocessing as mp, subprocess; a, b, out = int(sys.argv[2]), min(int(sys.argv[3]), P.n), sys.argv[4]; n = int(sys.argv[5]) if len(sys.argv) > 5 else 4; E = np.linspace(a, b, n + 1).round().astype(int); Q = [f'{out}.{i}.mp4' for i in range(n)]; J = [mp.get_context('fork').Process(target=part, args=(P, int(E[i]), int(E[i + 1]), Q[i])) for i in range(n)]; [j.start() for j in J]; [j.join() for j in J]
        if any(j.exitcode for j in J): sys.exit('a piece failed')
        open(out + '.txt', 'w').writelines(f"file '{os.path.abspath(p)}'\n" for p in Q); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', out + '.txt', '-c', 'copy', '-movflags', '+faststart', out], check=True); [os.remove(p) for p in [*Q, out + '.txt']]; print('DONE', b - a, round(time.time() - t), 's', flush=True)
