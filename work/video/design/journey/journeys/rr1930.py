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
# (the lines of the time, Dec 19, the owner: "all possible places you can use accurate to the time roads and stuff u do it":
#  with no towns to go by, a ride took the shortest way over today's lines. Each now by the main line of 1929-30, all open by
#  then: Brindisi up the Adriatic line (1865) to Bologna, Verona (the direct line, 1924), over the Brenner (1867) to Munich, and
#  by Nuremberg, Saalfeld and Halle to Berlin; Bremerhaven by Bremen (1862) to Hannover; Berlin by Leipzig, Plauen and Eger
#  (Hof-Eger 1865, Eger-Marienbad 1872) to Marienbad. Hannover-Berlin by the Lehrte line (1871), the way the express ran)
BRENNER = [(16.871, 41.117), (13.505, 43.617), (11.342, 44.494), (10.993, 45.438), (11.508, 47.003), (11.404, 47.263),
           (11.558, 48.140), (11.082, 49.452), (11.364, 50.649), (11.970, 51.482)]
EGER = [(12.374, 51.340), (12.138, 50.495), (12.371, 50.080)]
LEHRTE = [(9.970, 52.373), (10.977, 52.431), (11.858, 52.603), (12.340, 52.603)]
JOURNEY = {
 'canvas': 'm1929', 'north_up': True,
 # The film's one shot goes on from frierdiker_rebbe, which ends on Riga on 22 Tammuz 5689 on the w1813 map (conic). This clip
 # opens on that same picture ('carry': the camera turned into this map at the same kilometres to the pixel, its names, each on
 # its side), holds there while the one map gives way to the other (morph_join.py, on the rendered video: the camera still, each
 # point of the picture gliding from where the conic map has it to where this map has it, up to 40 px at the corners, as the
 # look changes), then pulls out over the Baltic; the first caption comes once the camera is still
 'carry': {'clip': 'frierdiker_rebbe', 'hold': 1.8, 'fade': 2.0, 'pivot': True},
 # (towns of that last picture this map has not, at the size class they have there; the same places as on w1813)
 'towns_add': [('Dvinsk', 26.54, 55.87, 2), ('Pskov', 28.33, 57.82, 2), ('Shavel', 23.32, 55.93, 3), ('Memel', 21.13, 55.71, 3)],
 # (Riga, where the Frierdiker Rebbe lives, the Chabad capital of the time: drawn biggest, as at the end of frierdiker_rebbe)
 'hq': [('1929-07-30T00:00', 'Riga')],
 # the sharper maps, by zoom over the main one (each about 2.56 times its zoom in il1929, whose main map was the Europe one)
 'layers': [('m1929eu', (1.0, 1.45)), ('m1930us', (1.3, 1.9)), ('m1929me', (2.56, 3.58)), ('m1929il', (8.18, 11.25)), ('m1929dan', (25.6, 32.0))],
 'sharp': 1.25, 'simplify': 0.12, 'smooth': 2,
 'tint': TINT,
 'networks': {'rail': [('../ne_roads/rail_eu.geojson', 1.0), ('../ne_roads/rail_box.geojson', 1.0)], 'car': [('../ne_roads/roads_il1933.geojson', 1.0)]},
 # (the car rides on the motor roads of the Survey of Palestine Motor Map, 1933, the nearest official road map to 1929, traced
 # into data/roads_1933_palestine; before, Natural Earth's present-day world-scale roads. The owner, Dec 18: "What did you even
 # use for the roads in Israel? ... I want you to use proper data for that")
 # (the traced roads are in pieces split at each junction: only real dead ends are joined on, to a town within 1.5 km, and
 # across gaps of up to 2 km (where the trace breaks at a fold of the paper map); a road goes through a town's centre if it
 # passes within 1.2 km. With the defaults made for the 1820s atlas the rides took straight shortcuts between the roads)
 'net_opts': {'car': {'true_ends': True, 'ends_km': 1.5, 'gap_km': 2.0, 'hub_km': 1.2}},
 'box': (-96, 29, 37, 58.5),
 'places': dict(c.PLACES, **US['places'], **{'Bremerhaven': (8.58, 53.54), 'Hannover': (9.73, 52.37), 'Marienbad': (12.70, 49.96)}),
 # (the Rebbe's dot, in Berlin, where he lives from January 1929 (frierdiker_rebbe ends with it there); the owner, Dec 18: "you
 # should show the Rebbe as well as the Frierdiker Rebbe". In Berlin he joins the Frierdiker Rebbe and travels with him as far
 # as Italy (the first caption); they part at Brindisi. Not drawn as a second dot riding along: a dot of another's moves at its
 # own pace and the two would drift apart, so his dot goes under the Frierdiker Rebbe's as they leave Berlin together and comes
 # out from under it at Brindisi as the ship sails. His way back to Berlin (the days are not known) while the camera is far off
 # in Eretz Yisroel, and the line gone before it comes back; his dot in Berlin from then on, as poland.py has it)
 'others': [dict(legs=[dict(a='Berlin', b='Berlin', mode='stay', dep='1929-07-30T06:00', arr='1929-07-30T06:00')],
                 **{'from': '1929-07-30T06:00', 'until': '1929-07-31T22:50'}),
            dict(legs=[dict(a='Brindisi', b='Berlin', mode='rail', via=BRENNER, dep='1929-08-08T08:00', arr='1929-08-10T08:00')],
                 line_until='1929-08-12T00:00', **{'from': '1929-08-04T12:00'})],
 # names one steady size everywhere (no 'name_scale': the owner, Dec 14, "why does eretz Yisroel do this weird shrinking thing");
 # his stops in Eretz Yisroel a fifth smaller (but not Yerushalayim), in America a little smaller (0.85). From far out his stops
 # are not named at all (journey.html: only with the camera about as close as it is around his time there)
 'name_zone': [(34.2, 29.5, 36.0, 33.4, 0.8), (-93.0, 36.0, -69.0, 45.0, 0.85)], 'name_full': IL['name_full'],
 # Washington's dot kept a little inside the left edge while he lands in New York and stays there, so its name is wholly on the
 # picture: half out at the edge it would have had to be left off, and he goes there in January (journey.py 'keep_in')
 'keep_in': [('Washington', '1929-09-17T12:00', '1929-12-15T12:00', (0.012, 0.0, 1.0, 1.0))],
 'passed': IL['passed'],
 # POLAND a little north of its middle (23.29, 51.37), still in the middle of the country: there, as the camera stands over
 # Riga at the end, it sat under the caption and was left off (the owner, Dec 14: "is the center of Poland not visible when
 # he goes back to Riga? Shouldn't the country name be shown?")
 # (SOVIET UNION west of the map's own spot, for the closer last view: at 30.4 E it ran off the right edge. POLAND at the
 # end in the middle of the part on the picture, clear of the caption under it and of East Prussia over it, and where
 # journeys/poland.py keeps it, clear of the line of 1933 from Bialystok to Warsaw)
 'label_xy': {'POLAND': (21.4, 53.08), 'SOVIET UNION': (29.0, 53.15),
              # (ESTONIA just off the picture at the join with frierdiker_rebbe, so it comes in at the edge as the camera pulls out)
              'ESTONIA': (26.0, 58.75),
              # (GERMANY in the north of it, where it is in the middle of the part on the picture both as the camera holds over
              # Germany on the way home and at the end, Riga, with the north of Germany at the foot of the picture; at the map's
              # spot, 9.9 E 51.7 N, it was named over Germany and slid off the foot of the picture with the camera, and the
              # last picture had no GERMANY; journeys/poland.py opens with it here too)
              'GERMANY': (11.6, 53.25)},
 # (LATVIA and LITHUANIA there at the start, and from 15 Aug 1929, the camera over Eretz Yisroel, where they stand as he comes
 #  home to Riga: each in the middle of its country (the owner, Dec 16: "Why is this to the side", and of LATVIA under the
 #  Daugava and LITHUANIA east: "THEY'RE STILL NOT BOTH IN THE MIDDLE OF THE COUNTRY"): LATVIA just north-east of Riga, in
 #  the middle of the land east of the gulf, clear of Riga's name, upper left over the gulf from then (see 'sides'), and of
 #  the line of 1933 along the Daugava in journeys/poland.py; LITHUANIA by the country's middle (23.65, 55.45), just east of
 #  the line from Berlin, which runs through the middle itself. LITHUANIA spaced a little closer ('labels_tight'). So both are on the last picture, which journeys/poland.py opens on: a name not on it could only come in on the
 #  picture there, and Latvia is on it until 1933)
 # (WHITE RUSSIA, the region, left off: it came onto the last picture only, by Minsk, and as journeys/poland.py opens out from
 #  there for the trip of 1933 the two meet)
 'labels_hide': ['LATVIA', 'LITHUANIA', 'WHITE RUSSIA'],
 'labels_add': [('LATVIA', 25.997, 57.419, IL['start'], [('1929-08-15T00:00', 25.65, 57.15)]),   # (the start: where frierdiker_rebbe leaves it)
                ('LITHUANIA', 24.7, 55.3, IL['start'], [('1929-08-15T00:00', 23.95, 55.25)])],
 'labels_tight': ['LITHUANIA'],
 # (Worcester in the stops' own type, not the smaller: the owner, Dec 14, "why is Worcester so small")
 # the sides of the names round Tel Aviv, so all five have room at the one zoom the camera keeps over Eretz Yisroel (Tel Aviv
 # upper left, Yaffo left, Mikveh Yisroel lower left, clear of the line to Lod, Bnei Brak lower right, Petach Tikva upper
 # right), of Springfield (lower right: on the left the line up the Hudson runs through it), Baltimore (lower right, clear of
 # the edges), New York (upper left, clear of the lines out of it), and the towns Berlin and Venice (Venice left: the line down
 # to Trieste ran through its name; Berlin above: on the right the line from Riga ran along it, on the left or below it meets
 # GERMANY as the camera comes back over Europe and is left off all the way home, upper left the line from Hannover runs
 # through it, and lower right it is cut off at the edge as the camera comes in, so is left off too; above, it slides in at
 # the right edge over half a second at 228 s), and Alexandria (upper right, clear of the caption's text as the ship leaves it,
 # and of the sea lane in and the line on to Kantara). Indices into journey.html's SIDE: 0 right, 1 left, 2 upper right, 3 upper
 # left, 4 lower right, 5 lower left, 6 above, 7 below. Riga upper left, over the gulf, from 15 Aug 1929, the camera over Eretz
# Yisroel, so it stands there at the end, which journeys/poland.py opens on: there the line of 1933 leaves Riga east along
# the Daugava (through the name on the right), and LATVIA stands north-east of the dot (upper right it met the name). Kovno
# on the left: on the right, as journeys/poland.py opens out for the trip of 1933, it met Vilna
 'sides': {'Riga': [('1929-01-01T00:00', 0), ('1929-08-15T00:00', 3)], 'Kovno': 1,
           'Tel Aviv': 3, 'Yaffo': 1, 'Mikveh Yisroel': 5, 'Bnei Brak': 4, 'Petach Tikva': 2, 'Rechovos': 3, 'Springfield': 4, 'Baltimore': 4, NY: 3, 'Migdal Eder': 1,
           'Tzfas': 5,
           'Berlin': 6, 'Venice': 1, 'Alexandria': 2,
           # (Dvinsk and Memel on the left, where they stood at the end before frierdiker_rebbe's last view changed and they no
           #  longer came in named from it: chosen afresh they went to the right, and journeys/poland.py opens on them)
           'Dvinsk': 1, 'Memel': 1},
 # (Alexandria a stop of its own, not passed through: he met people there, overnight on the way in (the owner, Dec 14), and a
 # few hours on the way back before the ship)
 'through': [x for x in IL['through'] if x != 'Alexandria'] + ['Bremerhaven', 'Hannover', 'Marienbad'],
 # (and Be’er Yaakov, a station he passes, unnamed here: at the one zoom the camera keeps over Eretz Yisroel the line from
 # Rechovos to Mikveh Yisroel runs through its name on every side it could take.
 # On the 1933 roads: Rechovos upper left (the train passes just west of it and loops back east of it from Lod, and the
 # road north to Mikveh Yisroel and the ride from Motza run just right of that corner, the only clear one);
 # Migdal Eder on the left (the Chevron road runs 2 km east of it); Tzfas lower left (the road comes up from the
 # Kinneret from the south-east, the one to Meron leaves to the north-west, and Meron's name is on the left))
 # (Brindisi, where the ship only puts in, unnamed: the owner, Dec 19, "Birindsi or whatever is not a city that needs to be shown")
 'unlabelled': IL['unlabelled'] + ['Be’er Yaakov', 'Brindisi'],
 # (Berlin, where the Rebbe lives, named at any zoom, so it is on the last picture and poland carries it on into 1933, Dec 23)
 'stops_any_zoom': ['Berlin'],
 'month_only': ('1930-08-03T00:00', '1930-10-01T00:00'),
 'start': IL['start'],
 # (the Hebrew date turns at sunset where he is, as in the other pieces: the backlog's sunset audit, Dec 19)
 'heb_sunset': True,
 # (the trains across the Sinai and up the coast, there and back, a third quicker on the picture than the usual pace: the camera
 # is closer in over the Sinai than before (so it goes into Eretz Yisroel at the one zoom it stays at there), and at the usual
 # pace those rides took 10 and 8 seconds longer. They come from il1929 as they are otherwise. 'through' joins them into one
 # trip with the rest, so 'stretch' (per leg), not 'ride' (per trip))
 'legs': [dict(L, stretch=0.67) if (L['a'], L['b']) in (('Kantara', 'El Arish'), ('El Arish', 'Yerushalayim'), ('Lod', 'El Arish'), ('El Arish', 'Kantara')) else L
          for L in IL['legs'][:-1]] + [
  dict(a='Le Havre', b=NY, mode='sea', via=WEST, secs=8, dep='1929-09-11T13:00', arr='1929-09-17T13:00'),
 ] + US['legs'][1:-1] + [
  dict(a=NY, b='Bremerhaven', mode='sea', via=EAST, secs=8, dep='1930-07-17T12:00', arr='1930-07-23T08:00'),
  dict(a='Bremerhaven', b='Hannover', mode='rail', via=[(8.807, 53.083)], dep='1930-07-23T11:00', arr='1930-07-23T14:30'),
  dict(a='Hannover', b='Berlin', mode='rail', via=LEHRTE, dep='1930-07-23T16:30', arr='1930-07-23T18:30'),
  dict(a='Berlin', b='Marienbad', mode='rail', via=EGER, dep='1930-08-10T09:00', arr='1930-08-10T17:00'),       # the days are not known
  dict(a='Marienbad', b='Berlin', mode='rail', via=EGER[::-1], dep='1930-08-31T09:00', arr='1930-08-31T17:00'),
  dict(a='Berlin', b='Riga', mode='rail', back_of=[0], dep='1930-09-07T09:00', arr='1930-09-08T08:00'),
 ],
 # (the New York caption comes on arrival, so the stop there is a second longer than in us1930, to read it)
 # (and 4.4 s on the first morning, the clock on an hour: the hold on frierdiker_rebbe's picture and the pull out over the Baltic)
 'holds': [('1929-07-30T06:00', 4.4)] + IL['holds'] + [('1929-08-06T14:00', 1.4), ('1929-08-23T10:00', 0.7)]
          + [(t, 3.6 if t == '1929-09-17T13:00' else h) for t, h in US['holds'][1:]] + [('1930-09-08T08:00', 2.0)],
 'stay': IL['stay'], 'speed': IL['speed'], 'cam_speed': IL['cam_speed'], 'passes': IL['passes'], 'z_guess': 7.67, 'ramp': IL['ramp'], 'run_floor': IL['run_floor'], 'tail': 3.0,
 # (the first from 7:00, once the camera has pulled out and is still: no camera move under a caption)
 # (each caption up only as long as it takes to read, at about 2.8 words a second, and a second and a half more, though the
 # journey it tells of goes on: the owner, Dec 18, of the caption up the whole way from Lod to New York, 34 s, "Why does it
 # stay on screen so freaking damn long?"; the tour of Eretz Yisroel, Tel Aviv, America and the way home were 13-18 s)
 'cap_read': (2.8, 1.5, 3.5),
 # (the road from Tzfas down to the Kinneret and along its shore to Teveria, both ways: Natural Earth's road and its coarse
 # outline of the lake (23 points) put the line in the water there; the owner, Dec 18, "I'm pretty sure there's no roads in
 # lakes". The same where the train runs by the shore of the Vistula Lagoon, Elbing to Königsberg, and of Lake Erie at
 # Buffalo. Every other point of the route on the water is where he really crosses it: the canal at Kantara, the port of
 # Yaffo, the Susquehanna, the Connecticut, the Harlem and the East River)
 'dry': [('m1929il', 8, (35.40, 32.65, 35.70, 32.95)), ('m1929eu', 8, (19.2, 54.1, 20.6, 54.8)),
         ('m1930us', 14, (-79.2, 42.55, -78.6, 43.05))],
 'captions': [dict(IL['captions'][0], **{'from': '1929-07-30T07:00'})] + IL['captions'][1:-1] + [dict(IL['captions'][-1], to='1929-09-17T13:00')]
             + [dict(US['captions'][0], **{'from': '1929-09-17T13:00'})] + US['captions'][1:-1] + [dict(US['captions'][-1], to='1930-09-07T16:00')],
 # (the last one gone as the camera comes to rest over Riga, on the train home: POLAND's name, in the middle of the part of
 #  Poland on the last picture, is just over the caption's place there, and no name may stand under a caption)
 # The camera closes in and pulls back only over open sea or desert, where there are no names to come and go on the picture:
 # into Eretz Yisroel over the Sinai (in to the closest the map there holds, 38.5, by El Arish, then along with him at that one
 # zoom for all of Eretz Yisroel, out again over the Sinai on the way back), and to America mid-ocean ('midatl': closer in
 # mid-Atlantic, then west with the ship, so New York, Boston and the rest come onto the picture at the edge, already named;
 # the same on the way home). A fifth number is the view's zoom, given outright (out over the sea, where only water is to see)
 'views': {**IL['views'], **US['views'], 'atlantic': (-76.0, 38.0, 2.0, 52.0),
           # (back in Germany, Bremerhaven to Berlin and Marienbad: at the last view's zoom, centred 12 E 52 N, so Latvia and
           # Lithuania are off the picture until the camera goes east with him to Riga at that zoom; held further out, over
           # the Baltic too, their names had to keep clear of Riga's and of the line from Berlin there, and stood at their
           # edges (the owner, Dec 16: "THEY'RE STILL NOT BOTH IN THE MIDDLE OF THE COUNTRY"))
           'home': (1.39, 48.4, 22.61, 55.45, 3.25),
           # (home in Riga: il1929's 'baltic' 2.95 degrees further east, so Berlin and the lines south of it, to Marienbad and
           # Vienna, are left of the caption, not through its "He")
           'riga': (14.95, 51.6, 29.15, 57.4),
           # (and the last view a tenth closer, centred 1.7 degrees further west, its zoom given: the picture journeys/poland.py
           # opens on, whose 1939 maps end about 31 E, so its right edge (31.0 E) must be inside them; at 'riga' it reached
           # 33.7 E, and there the camera of that clip was pushed back 60 px off the picture here, with the coarse world map
           # and the map's edge showing at the right. Berlin's lines south stay left of the caption. Its foot at 52.78 N, just
           # north of Warsaw (its name upper right of it in journeys/poland.py, and over 40 px off the picture, or it counts as
           # on it) and Otvotsk: on the picture here, their dots and
           # names had no way into that clip but to appear on it as the camera opened out for 1933; from just under it they
           # slide in. Berlin's dot just under it too, with its name off as it comes to the foot of the picture)
           'home2': (9.74, 52.77, 30.96, 59.433, 3.25),
           # (a little further south than in us1930, which dropped every view; so St. Louis stays clear of the caption)
           'midwest': (-91.0, 37.7, -81.6, 43.4),
           'sinai': (33.1, 30.9, 33.9, 31.3, 38.5), 'sinai2': (32.6, 30.9, 33.4, 31.3, 38.5), 'exit': (34.2, 31.2, 35.0, 31.75, 38.5),
           # (Tel Aviv right of the middle of the picture, so Yerushalayim, Kever Rochel and Migdal Eder, at the bottom, are clear of
           # the caption; the view over Chevron a little higher, so Petach Tikva's name is not cut off at the top)
           'telaviv': (34.43, 31.927, 34.68, 32.077, 38.5), 'south': (34.0, 31.3, 35.4, 31.95, 38.5), 'chevron': (34.621, 31.508, 35.221, 31.948),
           # (on the way home, out to sea at the zoom it had over New York, ahead of the ship, until Boston, Worcester and
           # Springfield are off the picture, and only then back to the whole Atlantic: pulling back with them still on it crowded
           # their names together)
           'midatl': (-56.0, 40.3, -48.0, 44.3, 2.4), 'east2': (-66.6, 39.5, -58.6, 42.9, 4.69), 'midatl2': (-53.0, 40.5, -45.0, 44.5, 2.4),
           # (St. Louis to New York at the Midwest's own zoom, a pan, not pulled back to show Boston, Worcester and Springfield
           # crowded at the edge: they stay off the picture until it moves on to the Northeast, and come in at its edge as it
           # pans, while St. Louis, where he sets out, stays whole at the left; high enough that Milwaukee is clear of the date.
           # The Northeast further west and a little north of us1930's, so the line along Lake Ontario runs below the date, not
           # through it (the owner, Dec 14), with the line along Lake Erie under the date's corner lower than the date, Detroit whole at
           # the left edge, and Washington still clear of the caption). The whole view a quarter of a degree further west than
           # it was, so Worcester's name, at the stops' own size (the owner, Dec 14), is wholly off the right edge while the camera
           # holds here, not standing there with its first letter on the picture, and slides in whole as it pans on
           'all': (-90.05, 38.5, -74.05, 43.1, 3.94), 'northeast': (-79.4, 38.25, -72.2, 43.05)},
 # (the zooms in over the sea to Egypt, over the Sinai to Eretz Yisroel's one zoom, and out again over the Sinai on the way
 # back at twice the usual camera speed, so Egypt and the Sinai go by quickly: the owner, Dec 14)
 'camera': [(e[0], e[1], 0.5, 2.0) if e[1] == 'egypt' else e for e in IL['camera'] if e[0] < '1929-08-07'] + [('1929-08-07T20:00', 'sinai', 0.5, 2.0), ('1929-08-08T08:00', 'jlm')]
           + [e for e in IL['camera'] if '1929-08-08T08:00' < e[0] < '1929-08-22T08:00']
           # (on the way back, at Eretz Yisroel's zoom only until the names round Tel Aviv are off the picture, past El Arish, then
           # out quickly: zooming out with them still on it crowded them together, and they were left off for the whole stay)
           + [('1929-08-22T08:00', 'exit'), ('1929-08-22T14:00', 'sinai2'), ('1929-08-22T17:00', 'egypt', 0.3, 2.0)]
           + [e for e in IL['camera'] if e[0] > '1929-08-22T21:00']
           # (the crossings about 8 s each (the owner, Dec 14: "way too long"), so the camera's moves over the open sea three times as fast)
           + [('1929-09-11T13:00', 'atlantic', 0.1, 3.0), ('1929-09-15T06:00', 'midatl', 0.5, 3.0), ('1929-09-17T13:00', 'harbor', 0.95, 3.0), ('1929-09-17T14:00', 'east', 0.0)]
           # (not us1930's last view, the harbour, as he sails home: there Washington's name stood cut off at the left edge)
           + US['camera'][2:-1]
           + [('1930-07-18T00:00', 'east2', 1.0, 3.0), ('1930-07-18T18:00', 'midatl2', 0.5, 3.0), ('1930-07-20T00:00', 'atlantic', 0.5, 3.0), ('1930-07-23T08:00', 'home', 0.95, 3.0), ('1930-09-07T09:00', 'home2', 0.2)],
 'cam_sigma': IL['cam_sigma'], 'ydrop': 0, 'zmax': 38.5, 'fit': IL['fit'],
 'key': IL['key'] + US['key'],
 'importance': IL['importance'] + [NY, 'Chicago', 'Washington', 'Philadelphia', 'Baltimore', 'Boston', 'Detroit', 'St. Louis', 'Milwaukee', 'Springfield'],
}
