# Film piece 6m ("stroke"): 26 December 1991 to 27 April 1992: the timeline's 84 (the stroke at the Ohel, 27 Adar I 5752),
# word for word. The borders of 26 December 1991 (CShapes C1991D: Ukraine, Armenia, Azerbaijan, the Russian Federation, and
# Macedonia from 20 November) come in in the join from 6l, UKRAINE with them. The next piece starts on 27 April 1992
# (Slovenia, Croatia and Bosnia).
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
 'canvas': 'm1991d', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (as 6g: Canada unnamed; the small countries unnamed, the middle-sized ones in the small type)
 'labels_hide': ['LITHUANIA', 'LATVIA', 'ESTONIA', 'MOLDOVA', 'MACEDONIA', 'SLOVENIA', 'CROATIA', 'BOSNIA', 'CZECH REPUBLIC', 'SLOVAKIA', 'MONTENEGRO', 'KOSOVO', 'CANADA', 'JORDAN', 'BELGIUM', 'NETHERLANDS', 'SWITZERLAND', 'AUSTRIA', 'DENMARK', 'ALBANIA', 'HUNGARY', 'CZECHOSLOVAKIA', 'LEBANON', 'PORTUGAL'],
 'labels_small': ['BELARUS', 'UKRAINE', 'SERBIA', 'GERMANY', 'POLAND', 'ROMANIA', 'YUGOSLAVIA', 'BULGARIA', 'GREECE', 'TUNISIA', 'SYRIA', 'NORWAY', 'FINLAND',
                  'IRELAND'],
 'sides': {'Casablanca': 1, 'Meknes': 0, 'Paris': 3, KFAR: 1},   # (Kfar Chabad left of its dot, as from 6g, also after the United States)
 'country_alts': False,
 # (UNITED STATES in the middle of the country, Kansas, for the United States view; on two lines, so that from 6g's view it is
 #  wholly off the picture: on one line it stood half on the left edge there all the while, and was left off for the whole clip)
 'rename': {'UNITED STATES': 'UNITED\nSTATES'},
 'label_xy': {'MOROCCO': (-6.3, 30.4), 'FRANCE': (2.4, 46.4), 'GERMANY': (10.5, 50.0), 'TUNISIA': (9.5, 34.0), 'LIBYA': (14.5, 28.0), 'UNITED\nSTATES': (-98.5, 39.3)},   # (by its name as renamed)
 'tint': TINT,
 'networks': {}, 'box': (-125, 25, 42, 55),
 'places': {NY: (-73.991, 40.771)},
 'named': [NY],
 'towns_add': [(KFAR, 34.853, 31.988, 1), ('Meknes', -5.555, 33.895, 1), ('Marseille', 5.37, 43.30, 1), ('Casablanca', -7.59, 33.57, 1)],
 'towns_hide': ['Yerushalayim', 'Tel Aviv'],
 'start': '1991-12-26T00:00',
 'carry': {'clip': 'p1991a', 'trip': None, 'hold': 2.0, 'fade': 2.0, 'add': ['UKRAINE']},   # (names that come in with the join)
 'hq': [('1991-12-26T00:00', NY)],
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
 'end': '1992-04-27T00:00',
 'full_dates': [('1992-03-02T00:00', '1992-03-03T00:00')],
 'holds': [('1991-12-26T00:00', 1.6)],
 'spans': [('1991-12-26T00:00', '1992-03-02T12:00', 2.0),
           ('1992-03-02T12:00', '1992-03-02T16:30', 5.5),
           ('1992-03-02T16:30', '1992-04-27T00:00', 1.5)],
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 1.0,
 'captions': [
  dict(text='The Rebbe has a stroke at the Ohel',
       **{'from': '1992-03-02T12:00', 'to': '1992-03-02T16:30'}),
 ],
 # (the piece before's last picture, 'world0' (6g's 'world': the same map scale, the same zoom))
 'views': {'world0': (-91.1, 20.5, 37.5, 60.0, 0.536)},
 'camera': [('1991-12-26T00:00', 'world0')],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY], 'importance': [NY],
}
