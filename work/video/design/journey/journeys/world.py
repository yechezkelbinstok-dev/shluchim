# The film from the Rebbe's arrival in New York (28 Sivan 5707, 16 June 1947, where 'paris' ends) to today, as one continuous
# shot on the whole-world map g1947 (the owner, Dec 19: "as the rebbe sends shluchim across the world you have to expand the
# map to the whole world ... use the dots we've been fucking dating to have the shluchim over the years start to appear around
# the world, you can zoom in to a place by a milestone tho. You don't have to have a city tag by every single one necessarily
# tho. And maybe have state lines be a bit more noticable"). It takes the place of the twelve pieces nesius ... today, whose
# captions, spans and dates it takes over word for word (each piece's file is read for them); from Yud Shevat 5710 it is the
# film's third part (the owner, Dec 19: "from now on yud shevat to today is the third video").
# The map: g1947 (Mercator lon_0=0, the whole world), its borders changing on their own days (world_borders.py: CShapes,
# 16 June 1947 to 2014; out/g1947.json 'events', 'bver'), every country in one colour all its life, colonies in their
# empire's until they are free, and each country's name set at the size that fits inside it (out/g1947_world.json 'labels':
# the biggest type that fits at the whole world's zoom, else at the view from America to Eretz Yisroel, the name coming in as
# the camera goes in that far; a country too small for its name there has it over the sea beside it where that is clear of
# other countries' land, as UNITED KINGDOM; never PALESTINE, GAZA or WEST BANK: the land is ERETZ YISROEL).
# The dots: every Chabad house, from the day its first center began (world_dots.py, out/world_dots.json): the sure years as
# they are, the less sure as they are, and those with no year spread over the years of their own area (never before the first
# dated center of their country). The first two shluchim's (Meknes, Iyar 5710; Casablanca, Shevat 5711) come in with their
# captions. No dot is named; the towns of the captions are, at their moment.
# The camera: New York harbour as 'paris' ends; out to the view from America to Eretz Yisroel (as 6g); out to the whole world
# as the shluchim go further (1953, with the first dots in Australia and South America off the picture); in to the United
# States for the first Chabad House (5729) and for the fifty states (5777); in to Eretz Yisroel for the 22 shluchim of 5736;
# each move between captions.
import importlib.util, os, json
NY, KFAR, LA = 'New York', 'Kfar Chabad', 'Los Angeles'
HERE = os.path.dirname(os.path.abspath(__file__))
def _piece(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(HERE, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.JOURNEY
PIECES = ['nesius', 'mivtzoim', 'chabad_house', 'hakhel', 'tut_altz', 'p1991a', 'stroke', 'p1992', 'gimmel_tammuz', 'p2006', 'p2008', 'today']
CAPS, SPANS, FULL, MONTH = [], [], [], []
for n in PIECES:
    J_ = _piece(n)
    CAPS += J_['captions']; SPANS += J_.get('spans', []); FULL += J_.get('full_dates', []) or []
    mo = J_.get('month_only') or []
    MONTH += (mo if mo and isinstance(mo[0], (list, tuple)) else [mo] if mo else [])
# (the fifteen years 1952-1967 had 8 s in 6h, a steady picture; here the camera goes out to the whole world in them and the
#  first hundred dots come in around it: 12 s)
SPANS = [(a, b, 12.0) if (a, b) == ('1952-06-01T00:00', '1967-06-02T00:00') else (a, b, s) for a, b, s in SPANS]
_W = json.load(open('out/g1947_world.json')) if os.path.exists('out/g1947_world.json') else {'tint': {}, 'labels': []}
# (a name's spot set here in place of world_borders.py's, the middle of its biggest piece: UNITED STATES there, in Nebraska,
#  stood cut off at the left edge as the camera pulls back from New York (6.3 s) and lost its whole stretch to 124 s, and
#  in the whole world's view it met New York's name: a spot further south-west is off the picture whole as the camera
#  pulls back and clear of New York, Dec 23)
SPOT = json.loads(os.environ['WSPOT']) if os.environ.get('WSPOT') else {'UNITED\nSTATES': [-98.5, 35.5]}
_W['labels'] = [[q[0], *SPOT[q[0]], *q[3:]] if q[0] in SPOT else q for q in _W['labels']]
JOURNEY = {
 'canvas': 'g1947', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (New York close in, as 'paris' ends: the 1930 map of the American east, sharper, from 1.6 on (1.3-1.9 on m1950's scale))
 'layers': [('m1930us', (1.63, 2.38))],
 'country_middle': False, 'country_alts': False,
 # (New York's name straight above its dot (side 6), not left of it: there it stood cut off at the left edge of the Atlantic
 #  view for the first half minute ('w York') and lay over the United States in the whole world's view, so UNITED STATES
 #  went unnamed until 1977; not the side 'paris' leaves it on (it changes in the join's blend), Dec 23)
 'sides': {NY: 6}, 'carry_sides_drop': [NY],
 'labels_add': [tuple(q) for q in _W['labels']],
 'tint': _W['tint'],
 'states_style': [0.42, 1.15],
 'dots': 'out/world_dots.json',
 'networks': {}, 'box': (-80, 25, 42, 55),
 'places': {NY: (-73.991, 40.771)},
 'named': [NY],
 # (the towns of the captions, each named at its caption's moment only)
 'towns_add': [(KFAR, 34.853, 31.988, 1), ('Meknes', -5.555, 33.895, 1), ('Casablanca', -7.59, 33.57, 1), ('Paris', 2.352, 48.857, 1),
               ('Marseille', 5.37, 43.30, 1), (LA, -118.44, 34.07, 1), ('Kiryat Malachi', 34.747, 31.730, 1), ('Yerushalayim', 35.214, 31.778, 1),
               ('Tzfas', 35.496, 32.965, 1), ('Washington', -77.036, 38.897, 1), ('Moscow', 37.618, 55.751, 1)],
 # (each named only while its caption is up, or just about: 'town_win')
 'town_win': {KFAR: ('1949-05-20T00:00', '1949-06-20T00:00'), 'Paris': ('1950-02-07T12:00', '1950-05-01T00:00'),
              'Meknes': ('1950-05-01T00:00', '1950-06-05T00:00'), 'Marseille': ('1951-01-24T00:00', '1951-03-01T00:00'),
              'Casablanca': ('1951-01-24T00:00', '1951-03-01T00:00'), LA: ('1969-03-01T00:00', '1969-05-22T00:00'),
              'Kiryat Malachi': ('1969-06-01T00:00', '1969-07-15T00:00'), 'Yerushalayim': ('1976-01-13T00:00', '1976-03-01T00:00'),
              'Tzfas': ('1976-01-13T00:00', '1976-03-01T00:00'), 'Washington': ('1979-12-15T00:00', '1980-01-20T00:00'),
              'Moscow': ('2000-06-01T00:00', '2000-08-01T00:00')},
 'start': '1947-06-16T10:28',
 'carry': {'clip': 'paris', 'trip': [0, 1, 2], 'hold': 2.0, 'fade': 2.0},
 'hq': [('1947-06-01T00:00', NY)],
 'heb_sunset': True,
 'legs': [],
 'end': '2026-12-16T00:00',
 'full_dates': FULL, 'month_only': MONTH,
 'holds': [('1947-06-16T10:28', 2.0)],
 'spans': SPANS,
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.0,
 'captions': CAPS,
 # views on g1947 (k 0.2; m1950's zooms x 1.25)
 'views': {'harbor0': (-76.70, 38.215, -65.70, 42.930, 7.84), 'nyout': (-74.5, 40.2, -73.5, 41.2, 1.56),
           'atl': (-84.0, 20.5, 44.0, 60.0, 0.67), 'world': (-180.0, -58.0, 180.0, 78.0, 0.2396),
           'usa': (-126.0, 25.0, -64.0, 50.5, 1.46), 'ey': (30.0, 28.0, 40.0, 35.0, 1.4)},
 'camera': [('1947-06-16T10:28', 'harbor0'), ('1948-02-01T00:00', 'nyout', 1.0, 2.5), ('1949-04-15T00:00', 'atl', 1.0, 3.0),
            ('1953-06-01T00:00', 'world', 1.0, 2.0),
            ('1969-02-12T00:00', 'usa', 1.0, 2.6), ('1969-05-22T00:00', 'world', 1.0, 2.6),
            ('1975-06-01T00:00', 'ey', 1.0, 2.6), ('1976-09-01T00:00', 'world', 1.0, 2.6),
            ('2016-08-01T00:00', 'usa', 1.0, 2.6), ('2026-04-01T00:00', 'world', 1.0, 2.6)],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY], 'importance': [NY],
}
