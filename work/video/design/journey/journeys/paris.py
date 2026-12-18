# Film piece 6f ("paris"): from the Frierdiker Rebbe's return from Chicago (15 Shevat 5702, 2 Feb 1942, where 6e ends) to the
# Rebbe and his mother's arrival in New York (28 Sivan 5707, 16 Jun 1947), as one continuous shot. Made from pa1947.py (its
# legs, captions and views), on the same map as 6e (m1929), so it opens on 6e's last picture ('carry') with nothing to blend:
# the whole line from New York to Chicago, the years to 1947 going by (the year alone on the date), then the flight to Paris.
# (pa1947.py's own notes follow)
# The Rebbe goes to Paris to bring his mother, Rebbetzin Chana, to America: 25 Adar - 28 Sivan 5707 (17 Mar - 16 Jun 1947),
# as one continuous shot.
# Recorded (veyadata events "הרמ"מ נוסע לפריז להביא את אמו הרבנית חנה" and "התוועדות הפרידה של הרמ"מ, והפלגתו עם אמו לניו יורק",
# routes ramam stops 62-64; Chabad.org, "A Biography of Rebbetzin Chana Schneerson" and "Meeting in Paris"; he.chabad.org,
# "חיים של אומץ ומסירות"):
#   Rebbetzin Chana left Russia with the chassidim (the 5706 exodus) and reached Paris in Adar 5707;
#   on 25 Adar 5707 he set out for Paris, by plane, to be with her and bring her to America (the Frierdiker Rebbe's letter of
#   26 Adar: "ברוך אתה בבואך"); he had not seen her for about twenty years, since he left Russia early in 5688;
#   he stayed in Paris about three months (Hotel Edouard VII, 39 avenue de l'Opéra), and founded the Beis Rivkah and Beis Sarah
#   schools for girls there (the Frierdiker Rebbe's letter of 25 Iyar 5707);
#   after Shavuos, a farewell farbrengen ("צאתכם לשלום") in the shul in Rabbi Shneur Zalman Schneersohn's house went on, with
#   dancing, until eight in the morning, and that day he and his mother boarded the ship for New York (the exact day is not
#   recorded); by ship and not by plane, at the Frierdiker Rebbe's instruction; a large crowd saw them off at the port;
#   the ship reached New York on 28 Sivan 5707.
# Worked out, not recorded (marked here): the hours of the flight and the day it landed (the next day: the flights of 1947
# took about a day, by Gander in Newfoundland and Shannon in Ireland, where they stopped to refuel; drawn as bends, unnamed);
# the day they left Paris and the hours of the train and the ship (so from the day after Shavuos to the arrival the date shows
# only the month); the port (not recorded: the line goes to Le Havre, the boat trains' port for Paris, and no port is named or
# marked); the ship's track (rr1930's lane from the Channel to New York).
import importlib.util, math, os
_H = os.path.dirname(os.path.abspath(__file__))
def _mod(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(_H, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
RR = _mod('rr1930')
def _gc(a, b, n):
    """points along the great circle from a to b (lon, lat), n - 1 of them between the ends"""
    (l1, p1), (l2, p2) = [(math.radians(x), math.radians(y)) for x, y in (a, b)]
    u = [math.cos(p1) * math.cos(l1), math.cos(p1) * math.sin(l1), math.sin(p1)]; v = [math.cos(p2) * math.cos(l2), math.cos(p2) * math.sin(l2), math.sin(p2)]
    d = math.acos(max(-1.0, min(1.0, sum(x * y for x, y in zip(u, v))))); out = []
    for k in range(1, n):
        f = k / n; A, B = math.sin((1 - f) * d) / math.sin(d), math.sin(f * d) / math.sin(d); w = [A * x + B * y for x, y in zip(u, v)]
        out.append((round(math.degrees(math.atan2(w[1], w[0])), 3), round(math.degrees(math.atan2(w[2], math.hypot(w[0], w[1]))), 3)))
    return out
NY, PARIS = 'New York', 'Paris'
GANDER, SHANNON = (-54.568, 48.937), (-8.925, 52.702)
FLIGHT = _gc((-73.991, 40.771), GANDER, 5) + [GANDER] + _gc(GANDER, SHANNON, 10) + [SHANNON] + _gc(SHANNON, (2.352, 48.857), 3)
JOURNEY = {
 'canvas': 'm1929', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (the 1940 France map for the months in Paris, as it was before the attack of May 1940: its western borders are those of
 # 1947 again (Eupen-Malmedy Belgian, Alsace-Lorraine French). Without it the camera could not close in on Paris (the 1929
 # Europe map ends just west of Paris) and the picture reached far into Eastern Europe, drawn as it was in 1929)
 'layers': [('m1929eu', (1.0, 1.45)), ('w1940fr', (2.6, 3.4)), ('m1930us', (1.3, 1.9))],
 'borders_base': ['w1940fr'],
 'labels_hide': ['CANADA'],
 # (names that would run into each other, or into Paris's name, with the camera out over the ocean: FRANCE below Paris, IRELAND
 # north of the flight's line over it, UNITED KINGDOM clear of that line too, PORTUGAL below SPAIN, and narrower, as in fr1940)
 'label_xy': {'UNITED STATES': (-80.6, 38.95), 'FRANCE': (2.4, 46.3), 'IRELAND': (-8.3, 53.95), 'UNITED KINGDOM': (-1.2, 52.85), 'SPAIN': (-3.6, 40.55), 'PORTUGAL': (-8.0, 39.0)},
 'labels_tight': ['PORTUGAL'],
 # (no second spots: UNITED STATES's, in the east, was drawn on the first frame as well, as a name of 6e's last picture, and faded)
 'country_alts': False,
 # (the France map's countries in the colours the 1929 maps give them, so nothing changes colour as it comes in; Germany is not
 # the dark Nazi Germany of 1940)
 'tint': dict(RR.TINT, **{'France': '#f0e0cc', 'Germany': '#c9d7ec', 'Nazi Germany': '#c9d7ec', 'Belgium': '#e4e4d2', 'Netherlands': '#e4e4d2',
                          'Switzerland': '#ecd6d6', 'Italy': '#d6e4d0', 'Spain': '#f0e2c4', 'Francoist Spain': '#f0e2c4', 'Portugal': '#e2dcea',
                          'Channel Islands': '#dfe6d4', 'Ireland': '#d8e8d0', 'Protectorate of Bohemia and Moravia': '#e2d4ea'}),
 # (the France map's towns that are on it for the 1940 story, not for their size: Vichy, Cerbère at the Spanish border, Gap;
 # and Le Havre, where the line ends: the port they sailed from is not recorded)
 'towns_hide': ['Le Havre', 'Vichy', 'Cerbère', 'Gap'],
 'networks': {'rail': [('../ne_roads/rail_sw.geojson', 1.0)]}, 'box': (-1.5, 47.5, 4.0, 50.5),
 'places': {NY: (-73.991, 40.771), PARIS: (2.352, 48.857), 'port': (0.107, 49.494), 'Chicago': (-87.632, 41.875)},
 # (Chicago a stop as 6e ends, named as one from the start until the camera leaves it: as a plain town here, the join blended
 #  its bold name into the town's smaller one, both on the picture for a second)
 'named': ['Chicago'],
 'unlabelled': ['port'],
 # (the Hebrew date turns at sunset where he is, not at midnight)
 'heb_sunset': True,
 # (6e's last picture: its 'route' view, the line to Chicago and back (the way back, its last trip, over the way there) and the
 #  Frierdiker Rebbe's dot in New York, where the Rebbe's starts)
 'start': '1942-02-02T08:20',
 'carry': {'clip': 'chicago', 'trip': 1, 'hold': 2.0, 'fade': 2.0},
 # (New York, where the Frierdiker Rebbe lives, drawn biggest, as 6c-6e have it)
 'hq': [('1942-02-01T00:00', NY)],
 # (the country's name where 6e has it, over West Virginia)
 'legs': [
  dict(a=NY, b=PARIS, mode='air', lane=True, via=FLIGHT, secs=6, dep='1947-03-17T10:00', arr='1947-03-18T14:00'),
  dict(a=PARIS, b='port', mode='rail', dep='1947-06-09T09:00', arr='1947-06-09T13:00'),
  dict(a='port', b=NY, mode='sea', via=RR.WEST, secs=8, dep='1947-06-09T16:00', arr='1947-06-16T09:00'),
 ],
 # (the day after Shavuos to the arrival: the day they left is not recorded)
 'month_only': ('1947-05-27T00:00', '1947-06-16T00:00'),
 # (the five years from Chicago to the flight: the year alone, as they go by in a few seconds)
 'full_dates': [('1942-01-01T00:00', '1942-02-05T00:00'), ('1947-03-10T00:00', '1947-12-31T00:00')],
 'holds': [('1942-02-02T08:20', 2.0), ('1947-03-17T08:00', 2.0), ('1947-03-18T14:00', 3.0), ('1947-06-16T09:00', 1.0)],
 # the three months in Paris with the clock always moving, slowly enough for each caption to be read
 # (the first and the farewell captions, 22 and 25 words, a little longer: the owner, Dec 18, "why do they go by so fast?")
 'spans': [('1942-02-02T08:30', '1947-03-17T08:00', 6.0), ('1947-03-18T14:00', '1947-04-15T00:00', 3.8), ('1947-04-15T00:00', '1947-05-25T00:00', 5.0), ('1947-05-25T00:00', '1947-06-09T09:00', 5.4)],
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.0,
 'captions': [
  dict(text="The Rebbe's mother, Rebbetzin Chana, leaves Russia and reaches Paris. The Rebbe flies there to bring her to America",
       **{'from': '1947-03-17T08:00', 'to': '1947-03-18T14:00'}),
  dict(text='He sees his mother for the first time in some twenty years, and stays with her in Paris for about three months',
       **{'from': '1947-03-18T14:00', 'to': '1947-04-15T00:00'}),
  dict(text='In Paris he founds the Beis Rivkah and Beis Sarah schools for girls', **{'from': '1947-04-15T00:00', 'to': '1947-05-25T00:00'}),
  dict(text='After Shavuos the chassidim make a farewell farbrengen that goes on until morning, and that day he and his mother set out for New York',
       **{'from': '1947-05-25T00:00', 'to': '1947-06-09T16:00'}),
  dict(text="At the Frierdiker Rebbe's instruction they go by ship, not by plane", **{'from': '1947-06-09T16:00', 'to': '1947-06-16T09:00'}),
  dict(text='The Rebbe and his mother arrive in New York', **{'from': '1947-06-16T09:00', 'to': '1947-06-18T00:00'}),
 ],
 # ('paris' given its zoom: the France map's sharp middle fills the picture, from Brittany to the Rhine and from the Channel
 # to Bordeaux, and it stops short of the Arlberg, where that map, drawn after 1938, has Austria in Germany; 'atlantic' too:
 # fitted to the whole ocean, the picture reached 15°E at its widest, onto the Oder and Istria, which the 1929 map still gives
 # to Germany and Italy)
 'views': {'route': (-89.6, 39.2, -71.8, 43.8), 'harbor0': (-76.70, 38.215, -65.70, 42.930, 6.272), 'nyc': (-79.0, 37.5, -64.0, 45.0), 'atlantic': (-46.0, 38.0, -22.0, 56.0, 0.85), 'paris': (-1.0, 46.8, 1.0, 48.2, 4.0),
           'harbor': (-75.6, 39.2, -66.8, 42.0)},
 # (the crossings about 8 s each, the camera's moves over the open sea three times as fast, as in rr1930 and fr1940)
 # (6e's view, then in on New York while the years go by (6d's last picture), so the towns inland slide off the picture
 #  before the flight's pull-out: from the whole line to Chicago they crowded together as the camera went out, and the flight's
 #  line ran through Boston, so the page let them all go at the start, fading; then out over the ocean as pa1947 has it)
 'camera': [('1942-02-02T08:20', 'route'), ('1944-06-01T00:00', 'harbor0'), ('1947-03-17T10:00', 'atlantic', 0.1, 3.0), ('1947-03-18T14:00', 'paris', 0.95, 3.0),
            ('1947-06-09T16:00', 'atlantic', 0.1, 3.0), ('1947-06-16T09:00', 'harbor', 0.95, 3.0)],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY, PARIS], 'importance': [NY, PARIS],
}
