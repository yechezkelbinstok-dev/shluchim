# Film piece 6g ("nesius"): from the Rebbe and his mother's arrival in New York (28 Sivan 5707, 16 Jun 1947, where 6f ends) to
# 5712 (1952), as one continuous shot: the timeline's 62-67 (data/history-lives.json), each caption word for word:
#   62 Kfar Chabad (21 Iyar 5709), 63 Yud Shevat 5710, 64 the first shliach (Reb Michoel Lipsker, Paris to Meknes, 5710),
#   65 Yud Shevat 5711, 66 Reb Shlomo Matusof (Marseille to Casablanca, Shevat 5711), 67 Tzach and N'shei uBnos Chabad (5712).
# It opens on 6f's last picture (New York harbour, the 'carry' of 6f's ship line), and while the two years to 1949 go by (the
# year alone on the date) the camera pulls out once to the whole of it: New York on the left, Eretz Yisroel on the right, France
# and Morocco between. From there it does not move: one steady picture for the five years, nothing coming or going on it but the
# two shluchim's dots, each growing in on the town he went to as he gets there (no lines: the owner, Dec 19).
# The map: m1950, the same Mercator as 6c-6f (lon_0=-25, k=0.25) with the borders of June 1950 (CShapes, work/history/
# cshapes_sets.py C1950=1950-06-01): Israel and Jordan as the 1949 armistice left them (the West Bank and Gaza drawn in
# Jordan's and Egypt's colours, unnamed), the two Germanys, Morocco a French protectorate with the Spanish zone and Tangier.
# Its own changes in these years (the two Germanys named from Oct 1949, Libya independent Dec 1951) are not shown: Germany is at
# the top edge, and Libya's name is the same before and after.
# Recorded: Kfar Chabad founded 21 Iyar 5709 at the Frierdiker Rebbe's directive (the timeline); Yud Shevat 5710; the Rebbe's
# letter appointing Reb Michoel Lipsker, then in Paris, as shliach to Morocco, 20 Shevat 5710, ten days after Yud Shevat
# (Chabadpedia, "Michael Lipsker"; Chabad.org, "1950: Leadership"); he reached Meknes in Iyar 5710 and opened a yeshiva there
# with the city's Rav, Rabbi Refael Baruch Toledano (Chabadpedia; Torah Recordings; Derher, Tishrei 5778, has "by the beginning
# of Sivan"); Yud Shevat 5711; Reb Shlomo Matusof, in Marseille for the Lubavitch office in Europe, set out with his wife for
# Casablanca in early 1951 (Chabad.org, "A Chassid Riding a Donkey": February 1951; the timeline: Shevat 5711).
# Not recorded: how either of them travelled (ship, train or plane), and the day each set out (the date shows only the month
# then). Neither way is drawn: a dot in the shluchim's blue on the town he came to, from when he is there.
import math
NY, KFAR = 'New York', 'Kfar Chabad'
PARIS, MEKNES, MARSEILLE, CASA = (2.352, 48.857), (-5.555, 33.895), (5.37, 43.30), (-7.59, 33.57)
def _bow(a, b, bow, n=14):
    """points along a gentle bow from a to b (lon, lat), its middle pushed 'bow' of the length to the left of a->b (negative: the
    right), on a flat lon/lat plane, lon shrunk by the cosine of the middle latitude so the bow is round on the map"""
    c = math.cos(math.radians((a[1] + b[1]) / 2)); ax, ay, bx, by = a[0] * c, a[1], b[0] * c, b[1]
    dx, dy = bx - ax, by - ay; nx, ny = -dy, dx; out = []
    for k in range(1, n):
        t = k / n; h = 4 * t * (1 - t) * bow
        out.append((round((ax + dx * t + nx * h) / c, 3), round(ay + dy * t + ny * h, 3)))
    return out
# (the colours of the 1929 maps for the countries that go on, so nothing changes colour from 6f; the new ones in colours of
#  their own; Israel light blue)
TINT = {'United Kingdom': '#dfe6d4', 'Éire': '#d8e8d0', 'Francoist Spain': '#f0e2c4', 'Estado Novo': '#e2dcea', 'French Fourth Republic': '#f0e0cc',
        'French Africa': '#f0e6d2', 'Tangier International Zone': '#ece4d4', 'German Federal Republic': '#c9d7ec',
        'Allied-occupied Germany': '#c9d7ec', 'German Democratic Republic': '#d9d2e4', 'Poland': '#f1d0c2', 'Union of Soviet Socialist Republics': '#b9d2ac',
        'Czechoslovakia': '#e2d4ea', 'Second Republic of Austria': '#efe0b4', 'Hungary': '#e6d8c4', 'Republic of Italy': '#d6e4d0',
        'Socialist Federal Republic of Yugoslavia': '#efd9cf', 'Kingdom of Greece': '#d3e0ef', 'Republic of Turkey': '#dccbe8', 'Kingdom of Egypt': '#f0dcc4',
        'Gaza': '#f0dcc4', 'British Africa': '#e9e2c4', 'Kingdom of Romania': '#e6dcef', "People's Republic of Bulgaria": '#f0d6c0',
        'Kingdom of Belgium': '#e4e4d2', 'Netherlands': '#e4e4d2', 'Luxembourg': '#e4e4d2', 'Albania': '#ead8d8', 'Syria': '#e2dcea', 'Lebanon': '#ecd6d6',
        'Kingdom of Saudi Arabia': '#efe4d0', 'Italian Africa': '#ece4d4', 'Swiss Confederation': '#ecd6d6', 'Kingdom of Iraq': '#e9e2c4',
        'Israel': '#d6e3f0', 'Kingdom of Jordan': '#e6d8c4', 'West Bank': '#e6d8c4', 'Denmark': '#efd9cf', 'Kingdom of Sweden': '#d3e0ef',
        'Kingdom of Norway': '#e6dcef', 'Republic of Finland': '#e4e4d2', 'Republic of Iceland': '#d3e0ef', 'Canada': '#e6dbe2',
        'British Colonial Empire': '#e6dbe2'}
SHLIACH = '#2d5f8a'
JOURNEY = {
 'canvas': 'm1950', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 'layers': [('m1930us', (1.3, 1.9))],
 # (Canada unnamed, as in 6c-6f. From this far out a country's name is wider than many countries: the smallest go unnamed
 #  (their names ran over three countries each and pushed Paris's, Meknes's and Kfar Chabad's off), the middle-sized ones in
 #  the small type; JORDAN, cut by the picture's edge, sat on Kfar Chabad)
 'labels_hide': ['CANADA', 'JORDAN', 'BELGIUM', 'NETHERLANDS', 'SWITZERLAND', 'AUSTRIA', 'DENMARK', 'ALBANIA', 'HUNGARY', 'CZECHOSLOVAKIA', 'LEBANON', 'PORTUGAL'],
 'labels_small': ['WEST GERMANY', 'EAST GERMANY', 'POLAND', 'ROMANIA', 'YUGOSLAVIA', 'BULGARIA', 'GREECE', 'TUNISIA', 'SYRIA', 'NORWAY', 'FINLAND',
                  'IRELAND'],
 # (Casablanca's name out over the ocean, so Meknes's has room beside its own dot; MOROCCO south of the Atlas, clear of both)
 'sides': {'Casablanca': 1, 'Meknes': 0, 'Paris': 3},
 'country_alts': False,
 'label_xy': {'MOROCCO': (-6.3, 30.4), 'FRANCE': (2.4, 46.4), 'WEST GERMANY': (11.2, 49.6)},
 'tint': TINT,
 'networks': {}, 'box': (-80, 25, 42, 55),
 'places': {NY: (-73.991, 40.771)},
 # (New York a stop as 6f ends, bold, where he lives: named from the start, as 6f leaves it)
 'named': [NY],
 # (the towns of the story: Kfar Chabad, and the four the shluchim's lines go from and to; Yerushalayim and Tel Aviv left off,
 #  a few pixels from Kfar Chabad at this distance)
 'towns_add': [('Philadelphia', -75.165, 39.953, 2), (KFAR, 34.853, 31.988, 1), ('Meknes', -5.555, 33.895, 1), ('Marseille', 5.37, 43.30, 1),
               ('Casablanca', -7.59, 33.57, 1)],
 'towns_hide': ['Yerushalayim', 'Tel Aviv'],
 'start': '1947-06-16T10:28',
 'carry': {'clip': 'paris', 'trip': [0, 1, 2], 'hold': 2.0, 'fade': 2.0},   # (all three of paris's lines: the flight's and the ship's are both on its last picture)
 # (New York, where the Frierdiker Rebbe lives and then the Rebbe, drawn biggest, as 6c-6f have it)
 'hq': [('1947-06-01T00:00', NY)],
 'heb_sunset': True,
 'legs': [],
 # (the two shluchim's lines, each drawn from the town he set out from as he goes, with no dot of its own: see the notes above)
 # (the two shluchim as a dot each in the shluchim's blue, at the town he went to, from when he is there: no line from where he
 #  set out (the owner, Dec 19, of the lines to Morocco: "DITCH THE FUCKING LINES ... REPRESENT THEM WITH SOME OTHER WAY LIKE
 #  DOT"); in 1950-51 (nesius) each dot grows in on its town as he arrives, with the caption ('grow', seconds)
 'others': [dict(legs=[dict(a='Meknes', b='Meknes', mode='stay', dep='1950-05-01T00:00', arr='1950-05-01T00:00')],
                 places={'Meknes': MEKNES}, col=SHLIACH, grow=0.8, **{'from': '1950-05-01T00:00'}),
            dict(legs=[dict(a='Casablanca', b='Casablanca', mode='stay', dep='1951-02-04T00:00', arr='1951-02-04T00:00')],
                 places={'Casablanca': CASA}, col=SHLIACH, grow=0.8, **{'from': '1951-02-04T00:00'})],
 'end': '1952-06-01T00:00',
 # (the dates: the year alone between the captions; the full date for the captions that have a day; the month while a line is
 #  drawn and for Shevat 5711, whose day is not recorded)
 'full_dates': [('1947-06-01T00:00', '1947-06-20T00:00'), ('1949-05-20T00:00', '1949-06-20T00:00'), ('1950-01-27T00:00', '1950-02-09T00:00'),
                ('1951-01-16T00:00', '1951-01-24T00:00')],
 'month_only': [('1950-02-09T00:00', '1950-06-05T00:00'), ('1951-01-24T00:00', '1951-03-01T00:00')],
 'holds': [('1947-06-16T10:28', 2.0)],
 # (four captions a little longer, to about 3.3 words a second: the owner, Dec 18, "why do they go by so fast?")
 'spans': [('1947-06-16T11:00', '1949-05-20T00:00', 7.0), ('1949-05-20T00:00', '1949-06-20T00:00', 7.2), ('1949-06-20T00:00', '1950-01-28T08:00', 2.0),
           ('1950-01-28T08:00', '1950-02-07T12:00', 6.0), ('1950-02-07T12:00', '1950-05-01T00:00', 6.8), ('1950-05-01T00:00', '1950-06-05T00:00', 4.0),
           ('1950-06-05T00:00', '1951-01-17T00:00', 2.0), ('1951-01-17T00:00', '1951-01-24T00:00', 4.5), ('1951-01-24T00:00', '1951-03-01T00:00', 9.8),
           ('1951-03-01T00:00', '1952-01-01T00:00', 1.5), ('1952-01-01T00:00', '1952-06-01T00:00', 4.0)],
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.0,
 'captions': [
  dict(text="Kfar Chabad is founded at the Frierdiker Rebbe's directive, to settle the chassidim who got out of the Soviet Union after the war",
       **{'from': '1949-05-20T00:00', 'to': '1949-06-20T00:00'}),
  dict(text='Yud Shevat: histalkus of the Frierdiker Rebbe in 770. He is buried in Queens, at what becomes the Ohel',
       **{'from': '1950-01-28T08:00', 'to': '1950-02-07T12:00'}),
  dict(text='Ten days after Yud Shevat, the Rebbe writes to Reb Michoel Lipsker in Paris that the Frierdiker Rebbe wanted him in Morocco',
       **{'from': '1950-02-07T12:00', 'to': '1950-05-01T00:00'}),
  dict(text='Reb Michoel Lipsker arrives in Meknes, and opens a yeshiva there', **{'from': '1950-05-01T00:00', 'to': '1950-06-05T00:00'}),
  dict(text='Yud Shevat: the Rebbe accepts the nesius with the maamar Basi Legani', **{'from': '1951-01-17T00:00', 'to': '1951-01-24T00:00'}),
  dict(text='Reb Shlomo Matusof, the first shliach the Rebbe chooses himself, goes from Marseille to Casablanca. There he builds Oholei Yosef Yitzchak, '
            'a network of Chabad schools in over seventy towns across Morocco', **{'from': '1951-01-24T00:00', 'to': '1951-03-01T00:00'}),
  dict(text="The Rebbe founds Tzeirei Agudas Chabad and N'shei uBnos Chabad", **{'from': '1952-01-01T00:00', 'to': '1952-06-01T00:00'}),
 ],
 # (6f's last picture, New York harbour, at its own zoom (6.272 on this map, as on m1929); then the whole of it)
 # (FRANCE a little south of its middle: Reb Michoel Lipsker's line from Paris ran over its F)
 # ('world' far enough west for New York's name, which is left of its dot from 6f on, to be wholly on the picture)
 # (straight out over New York first, to where the main map is sharp, then out to the whole of it: going for the whole at once,
 #  the camera slid east while still close in, New York went off the picture and the coast came up blurred)
 'views': {'harbor0': (-76.70, 38.215, -65.70, 42.930, 6.272), 'nyout': (-74.5, 40.2, -73.5, 41.2, 1.25), 'world': (-91.1, 20.5, 37.5, 60.0, 0.536)},
 'camera': [('1947-06-16T10:28', 'harbor0'), ('1948-02-01T00:00', 'nyout', 1.0, 2.5), ('1949-04-15T00:00', 'world', 1.0, 3.0)],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY], 'importance': [NY],
}
