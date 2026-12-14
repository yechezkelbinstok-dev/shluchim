# The Frierdiker Rebbe from Riga to Riga, 22 Tammuz 5689 - Elul 5690 (30 Jul 1929 - Sep 1930), as one continuous shot:
# Eretz Yisroel (il1929), across the Atlantic, America (us1930), and back home by Berlin.
# One map in Mercator (m1929: the Atlantic from America to the Black Sea) with sharper maps in the same projection over it
# (Europe, America, Egypt to Lebanon, Eretz Yisroel, the coast). Stops, dates and how he travelled: il1929 and us1930 (veyadata
# routes eretz and usa1929). The way home (usa1929 stops 33-40): the Bremen from New York, Thu 21 Tammuz (17 Jul 1930),
# landing 27 Tammuz (23 Jul); the port, Bremerhaven, is inferred (the Bremen's home port), as is the train by Hannover; Berlin
# that evening ("4,30 to Berlin, arriving 6,30"); still in Berlin on Motzei Shabbos 9 Av (2 Aug); about three weeks in
# Marienbad (the days are not in the sources); in Berlin by 11 Elul (4 Sep); left Sunday 14 Elul (7 Sep) for Riga, home
# by mid-Elul. Because the Marienbad days are not known, the date shows only the month from August 1930 on.
# The ships' lanes over the Atlantic are not recorded: drawn along the usual lanes of the day.
# Captions: only the approved ones (il1929's four, us1930's five). Europe: he goes straight through, no stops shown (owner).
import importlib.util, os
_H = os.path.dirname(os.path.abspath(__file__))
def _mod(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(_H, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
c = _mod('il1929common'); IL = _mod('il1929').JOURNEY; US = _mod('us1930').JOURNEY
NY = 'New York'
# by sea, Le Havre - New York (the France, 6-12 Elul 5689): down the Channel, past the Scillies, south of the Grand Banks
# to the Nantucket lightship, in by the Ambrose Channel and the Narrows (as us1930)
WEST = [(-0.3, 49.55), (-1.0, 49.68), (-3.0, 49.75), (-6.5, 49.55), (-20.0, 48.3), (-35.0, 45.5), (-47.0, 42.6), (-60.0, 41.0), (-69.5, 40.3),
        (-72.6, 40.38), (-73.83, 40.46), (-74.04, 40.606), (-74.035, 40.665), (-74.015, 40.700)]
# New York - Bremerhaven (the Bremen): out by the Narrows, east a little north of the way he came, up the Channel and the
# North Sea to the Weser
EAST = [(-74.015, 40.700), (-74.035, 40.665), (-74.04, 40.606), (-73.83, 40.46), (-72.6, 40.45), (-69.5, 40.55), (-58.0, 41.9), (-48.0, 43.7),
        (-35.0, 47.0), (-20.0, 49.6), (-10.0, 49.95), (-6.6, 49.7), (-3.0, 50.15), (0.0, 50.35), (1.45, 50.95), (2.6, 51.6), (3.8, 52.6),
        (5.5, 53.6), (7.3, 54.05), (8.15, 53.92), (8.45, 53.7), (8.56, 53.58)]
TINT = dict(c.TINT, **{'United Kingdom': '#dfe6d4', 'Irish Free State': '#d8e8d0', 'Kingdom of Spain': '#f0e2c4', 'Estado Novo': '#e2dcea',
                       'French Africa': '#f0e6d2', 'Kingdom of Norway': '#e6dcef', 'Kingdom of Sweden': '#d3e0ef', 'Denmark': '#efd9cf',
                       'Republic of Finland': '#e4e4d2', 'Estonia': '#e6d8c4', 'Kingdom of Iceland': '#d3e0ef'})
JOURNEY = {
 'canvas': 'm1929', 'north_up': True,
 # the sharper maps, by zoom over the main one (each about 2.56 times its zoom in il1929, whose main map was the Europe one)
 'layers': [('m1929eu', (1.0, 1.45)), ('m1930us', (1.3, 1.9)), ('m1929me', (2.56, 3.58)), ('m1929il', (8.18, 11.25)), ('m1929dan', (25.6, 32.0))],
 'sharp': 1.25, 'simplify': 0.12, 'smooth': 2,
 'tint': TINT,
 'networks': {'rail': [('../ne_roads/rail_eu.geojson', 1.0), ('../ne_roads/rail_box.geojson', 1.0)], 'car': [('../ne_roads/roads_il.geojson', 1.0)]},
 'box': (-96, 29, 37, 58.5),
 'places': dict(c.PLACES, **US['places'], **{'Bremerhaven': (8.58, 53.54), 'Hannover': (9.73, 52.37), 'Marienbad': (12.70, 49.96)}),
 'name_zone': IL['name_zone'], 'name_full': IL['name_full'],
 # his stops at their full size only with the camera close in (zoom zref), smaller with the map as it pulls back (journey.html
 # 'name_scale'), so from out over the Atlantic they are specks, not names the size of a state, and none has to come in on the
 # picture as the camera closes in on New York (the owner, Dec 14: "why are the place names so massive in America, especially from
 # so far away when he's sailing there", and Philadelphia, Springfield and Worcester still came in on the picture). America's
 # names are also a little smaller (0.85). The crowd round Tel Aviv is at full size only at the camera's closest there (90)
 'name_scale': [(34.70, 31.98, 34.95, 32.15, 90, 1.0), (34.2, 29.5, 36.0, 33.4, 38, 1.0),
                (-93.0, 36.0, -82.5, 45.0, 4.0, 0.85), (-80.0, 36.0, -69.0, 45.0, 6.0, 0.85)],
 # Washington's dot kept a little inside the left edge while he lands in New York and stays there, so its name is wholly on the
 # picture: half out at the edge it would have had to be left off, and he goes there in January (journey.py 'keep_in')
 'keep_in': [('Washington', '1929-09-17T12:00', '1929-12-15T12:00', (0.012, 0.0, 1.0, 1.0))],
 'passed': IL['passed'],
 # Worcester (a stop at the station, between Boston and Springfield) in the smaller type, so it has room at every zoom
 'small': ['Worcester'],
 'through': IL['through'] + ['Bremerhaven', 'Hannover', 'Marienbad'],
 'unlabelled': IL['unlabelled'],
 'month_only': ('1930-08-03T00:00', '1930-10-01T00:00'),
 'start': IL['start'],
 'legs': IL['legs'][:-1] + [
  dict(a='Le Havre', b=NY, mode='sea', via=WEST, stretch=1.8, dep='1929-09-11T13:00', arr='1929-09-17T13:00'),
 ] + US['legs'][1:-1] + [
  dict(a=NY, b='Bremerhaven', mode='sea', via=EAST, stretch=1.5, dep='1930-07-17T12:00', arr='1930-07-23T08:00'),
  dict(a='Bremerhaven', b='Hannover', mode='rail', dep='1930-07-23T11:00', arr='1930-07-23T14:30'),
  dict(a='Hannover', b='Berlin', mode='rail', dep='1930-07-23T16:30', arr='1930-07-23T18:30'),
  dict(a='Berlin', b='Marienbad', mode='rail', dep='1930-08-10T09:00', arr='1930-08-10T17:00'),       # the days are not known
  dict(a='Marienbad', b='Berlin', mode='rail', dep='1930-08-31T09:00', arr='1930-08-31T17:00'),
  dict(a='Berlin', b='Riga', mode='rail', back_of=[0], dep='1930-09-07T09:00', arr='1930-09-08T08:00'),
 ],
 # (the New York caption comes on arrival, so the stop there is a second longer than in us1930, to read it)
 'holds': IL['holds'] + [(t, 3.6 if t == '1929-09-17T13:00' else h) for t, h in US['holds'][1:]] + [('1930-09-08T08:00', 2.0)],
 'stay': IL['stay'], 'speed': IL['speed'], 'cam_speed': IL['cam_speed'], 'passes': IL['passes'], 'z_guess': 7.67, 'ramp': IL['ramp'], 'run_floor': IL['run_floor'], 'tail': 3.0,
 'captions': IL['captions'][:-1] + [dict(IL['captions'][-1], to='1929-09-17T13:00')]
             + [dict(US['captions'][0], **{'from': '1929-09-17T13:00'})] + US['captions'][1:-1] + [dict(US['captions'][-1], to='1930-10-01T00:00')],
 'views': {**IL['views'], **US['views'], 'atlantic': (-76.0, 38.0, 2.0, 52.0), 'home': (7.0, 48.5, 26.0, 58.0),
           # (a little further south than in us1930, which dropped every view; so St. Louis stays clear of the caption)
           'midwest': (-91.0, 37.7, -81.6, 43.4)},
 'camera': IL['camera'] + [('1929-09-11T13:00', 'atlantic', 0.1), ('1929-09-17T13:00', 'harbor', 0.95), ('1929-09-17T14:00', 'east', 0.0)] + US['camera'][2:]
           + [('1930-07-17T12:00', 'atlantic', 0.1), ('1930-07-23T08:00', 'home', 0.95), ('1930-09-07T09:00', 'baltic', 0.2)],
 'cam_sigma': IL['cam_sigma'], 'ydrop': 0, 'zmax': 90, 'fit': IL['fit'],
 'key': IL['key'] + US['key'],
 'importance': IL['importance'] + [NY, 'Chicago', 'Washington', 'Philadelphia', 'Baltimore', 'Boston', 'Detroit', 'St. Louis', 'Milwaukee', 'Springfield'],
}
