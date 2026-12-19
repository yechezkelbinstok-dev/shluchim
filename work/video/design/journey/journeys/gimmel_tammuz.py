# Film piece 6o ("gimmel_tammuz"): 1 January 1993 to 3 June 2006: the timeline's 85-87 word for word: the second stroke
# (27 Adar 5754), Gimmel Tammuz 5754, and Berel Lazar Chief Rabbi of Russia (5760). The borders of 1 January 1993 (CShapes
# C1993: the Czech Republic and Slovakia, both unnamed as Czechoslovakia was) come in in the join from 6n. The next piece
# starts on 3 June 2006 (Montenegro). His dot stays at New York (770) after Gimmel Tammuz.
import math
NY, KFAR, LA = 'New York', 'Kfar Chabad', 'Los Angeles'
PARIS, MEKNES, MARSEILLE, CASA = (2.352, 48.857), (-5.555, 33.895), (5.37, 43.30), (-7.59, 33.57)
def _bow(a, b, bow, n=14):
    """as nesius.py: points along a gentle bow from a to b (lon, lat)"""
    c = math.cos(math.radians((a[1] + b[1]) / 2)); ax, ay, bx, by = a[0] * c, a[1], b[0] * c, b[1]
    dx, dy = bx - ax, by - ay; nx, ny = -dy, dx; out = []
    for k in range(1, n):
        t = k / n; h = 4 * t * (1 - t) * bow
        out.append((round((ax + dx * t + nx * h) / c, 3), round(ay + dy * t + ny * h, 3)))
    return out
# (6g's colours, for the same countries under their 1967 names; Africa's new states in the colour their land had under France,
#  Italy and Britain in 1950, so the join's blend changes only lines)
TINT = {'Bulgaria': '#f0d6c0', 'Belarus (Byelorussia)': '#d9d2e4', 'Estonia': '#e4e4d2', 'Republic of Latvia': '#d3e0ef', 'Republic of Lithuania': '#efe0b4', 'Moldova': '#f0d6c0', 'Georgia': '#e2d4ea', 'Russian Federation': '#b9d2ac', 'Ukraine': '#efe4b8',
        'Macedonia (FYROM/North Macedonia)': '#e6d8c4', 'Federal Republic of Yugoslavia': '#efd9cf', 'Slovenia': '#e4e4d2', 'Croatia': '#d3e0ef', 'Bosnia-Herzegovina': '#efe0b4',
        'Czech Republic': '#e2d4ea', 'Slovakia': '#d3e0ef', 'Kingdom of Serbia': '#efd9cf', 'Kingdom of Montenegro': '#d6e4d0', 'Kosovo': '#e4e4d2',
        'United Kingdom': '#dfe6d4', 'Éire': '#d8e8d0', 'Ireland': '#d8e8d0', 'Francoist Spain': '#f0e2c4', 'Estado Novo': '#e2dcea',
        'French Fourth Republic': '#f0e0cc', 'French Fifth Republic': '#f0e0cc',
        'French Africa': '#f0e6d2', **{c: '#f0e6d2' for c in ('Morocco', 'Algeria', 'Tunisia', 'Mauritania', 'Mali', 'Niger', 'Chad', 'Senegal', 'Guinea',
                                                              'Burkina Faso (Upper Volta)', "Cote D'Ivoire", 'Benin', 'Togo', 'Cameroon', 'Central African Republic')},
        'German Federal Republic': '#c9d7ec', 'Germany': '#c9d7ec', 'German Democratic Republic': '#d9d2e4', 'Poland': '#f1d0c2', 'Union of Soviet Socialist Republics': '#b9d2ac',
        'Czechoslovakia': '#e2d4ea', 'Second Republic of Austria': '#efe0b4', 'Hungary': '#e6d8c4', 'Republic of Italy': '#d6e4d0',
        'Socialist Federal Republic of Yugoslavia': '#efd9cf', 'Kingdom of Greece': '#d3e0ef', 'Hellenic Republic': '#d3e0ef', 'Kingdom of Spain': '#f0e2c4', 'Portuguese Republic': '#e2dcea', 'Republic of Turkey': '#dccbe8',
        'Kingdom of Egypt': '#f0dcc4', 'Egypt': '#f0dcc4', 'Gaza': '#f0dcc4',
        'British Africa': '#e9e2c4', 'Sudan': '#e9e2c4', 'Kingdom of Romania': '#e6dcef', 'Romania': '#e6dcef', "People's Republic of Bulgaria": '#f0d6c0',
        'Kingdom of Belgium': '#e4e4d2', 'Netherlands': '#e4e4d2', 'Luxembourg': '#e4e4d2', 'Albania': '#ead8d8', 'Syria': '#e2dcea', 'Lebanon': '#ecd6d6',
        'Kingdom of Saudi Arabia': '#efe4d0', 'Italian Africa': '#ece4d4', 'Libya': '#ece4d4', 'Swiss Confederation': '#ecd6d6',
        'Kingdom of Iraq': '#e9e2c4', 'Iraq': '#e9e2c4', 'Israel': '#d6e3f0', 'Kingdom of Jordan': '#e6d8c4', 'West Bank': '#e6d8c4', 'Denmark': '#efd9cf',
        'Kingdom of Sweden': '#d3e0ef', 'Kingdom of Norway': '#e6dcef', 'Republic of Finland': '#e4e4d2', 'Republic of Iceland': '#d3e0ef',
        'Canada': '#e6dbe2', 'British Colonial Empire': '#e6dbe2'}
SHLIACH = '#2d5f8a'
JOURNEY = {
 'canvas': 'm1993', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (as 6g: Canada unnamed; the small countries unnamed, the middle-sized ones in the small type)
 'labels_hide': ['LITHUANIA', 'LATVIA', 'ESTONIA', 'MOLDOVA', 'MACEDONIA', 'SLOVENIA', 'CROATIA', 'BOSNIA', 'CZECH REPUBLIC', 'SLOVAKIA', 'MONTENEGRO', 'KOSOVO', 'CANADA', 'JORDAN', 'BELGIUM', 'NETHERLANDS', 'SWITZERLAND', 'AUSTRIA', 'DENMARK', 'ALBANIA', 'HUNGARY', 'CZECHOSLOVAKIA', 'LEBANON', 'PORTUGAL'],
 'labels_small': ['BELARUS', 'UKRAINE', 'SERBIA', 'GERMANY', 'POLAND', 'ROMANIA', 'YUGOSLAVIA', 'BULGARIA', 'GREECE', 'TUNISIA', 'SYRIA', 'NORWAY', 'FINLAND',
                  'IRELAND'],
 'sides': {'Casablanca': 1, 'Meknes': 0, 'Paris': 3, KFAR: 1},   # (Kfar Chabad left of its dot, as from 6g, also after the United States)
 'country_alts': False,
 # (UNITED STATES in the middle of the country, Kansas, for the United States view; on two lines, so that from 6g's view it is
 #  wholly off the picture: on one line it stood half on the left edge there all the while, and was left off for the whole clip)
 'rename': {'UNITED STATES': 'UNITED\nSTATES'},
 # (what is left of Yugoslavia from 1992, then Serbia, named a little north of its middle, near Belgrade: at the middle it
 # met BULGARIA)
 'label_xy': {'YUGOSLAVIA': (20.6, 44.3), 'SERBIA': (20.6, 44.3), 'MOROCCO': (-6.3, 30.4), 'FRANCE': (2.4, 46.4), 'GERMANY': (10.5, 50.0), 'TUNISIA': (9.5, 34.0), 'LIBYA': (14.5, 28.0), 'UNITED\nSTATES': (-98.5, 39.3)},   # (by its name as renamed)
 'tint': TINT,
 'networks': {}, 'box': (-125, 25, 42, 55),
 'places': {NY: (-73.991, 40.771)},
 'named': [NY],
 'towns_add': [(KFAR, 34.853, 31.988, 1), ('Meknes', -5.555, 33.895, 1), ('Marseille', 5.37, 43.30, 1), ('Casablanca', -7.59, 33.57, 1)],
 'towns_hide': ['Yerushalayim', 'Tel Aviv'],
 'start': '1993-01-01T00:00',
 'carry': {'clip': 'p1992', 'trip': None, 'hold': 2.0, 'fade': 2.0, 'add': []},   # (names that come in with the join)
 'hq': [('1993-01-01T00:00', NY)],
 'heb_sunset': True,
 'legs': [],
 # (6g's two lines, as they stand at its end)
 # (the two shluchim as a dot each in the shluchim's blue, at the town he went to, from when he is there: no line from where he
 #  set out (the owner, Dec 19, of the lines to Morocco: "DITCH THE FUCKING LINES ... REPRESENT THEM WITH SOME OTHER WAY LIKE
 #  DOT"); in 1950-51 (nesius) each dot grows in on its town as he arrives, with the caption ('grow', seconds)
 'others': [dict(legs=[dict(a='Meknes', b='Meknes', mode='stay', dep='1950-05-01T00:00', arr='1950-05-01T00:00')],
                 places={'Meknes': MEKNES}, col=SHLIACH, grow=0.8, **{'from': '1950-05-01T00:00'}),
            dict(legs=[dict(a='Casablanca', b='Casablanca', mode='stay', dep='1951-02-04T00:00', arr='1951-02-04T00:00')],
                 places={'Casablanca': CASA}, col=SHLIACH, grow=0.8, **{'from': '1951-02-04T00:00'})],
 'end': '2006-06-03T00:00',
 'full_dates': [('1994-03-10T00:00', '1994-03-11T00:00'), ('1994-06-12T00:00', '1994-06-13T00:00')],
 'holds': [('1993-01-01T00:00', 1.6)],
 'spans': [('1993-01-01T00:00', '1994-03-10T12:00', 2.0),
           ('1994-03-10T12:00', '1994-03-10T16:00', 4.5),
           ('1994-03-10T16:00', '1994-06-12T02:00', 2.0),
           ('1994-06-12T02:00', '1994-06-12T16:00', 8.0),
           ('1994-06-12T16:00', '2000-06-01T00:00', 3.0),
           ('2000-06-01T00:00', '2000-08-01T00:00', 9.0),
           ('2000-08-01T00:00', '2006-06-03T00:00', 2.5)],
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 1.0,
 'captions': [
  dict(text='The Rebbe has a second stroke',
       **{'from': '1994-03-10T12:00', 'to': '1994-03-10T16:00'}),
  dict(text='Gimmel Tammuz: histalkus of the Rebbe. He is buried at the Ohel, beside the Frierdiker Rebbe',
       **{'from': '1994-06-12T02:00', 'to': '1994-06-12T16:00'}),
  dict(text="5760: Berel Lazar, the Rebbe's shliach to Russia, becomes Chief Rabbi of Russia",
       **{'from': '2000-06-01T00:00', 'to': '2000-08-01T00:00'}),
 ],
 # (the piece before's last picture, 'world0' (6g's 'world': the same map scale, the same zoom))
 'views': {'world0': (-91.1, 20.5, 37.5, 60.0, 0.536)},
 'camera': [('1993-01-01T00:00', 'world0')],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY], 'importance': [NY],
}
