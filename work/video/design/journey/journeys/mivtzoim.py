# Film piece 6h ("mivtzoim"): from 5712 (June 1952, where 6g ends) to the end of the Six-Day War (10 June 1967), as one
# continuous shot: the timeline's 68 (data/history-lives.json), word for word: Mivtza Tefillin (24 Iyar 5727, 3 Jun 1967).
# It opens on 6g's last picture (the steady view from New York to Eretz Yisroel, the two shluchim's lines in blue, drawn again
# here as they stand there) and stays there: the years to 1967 with the year alone on the date, then the caption.
# It ends on 10 June 1967, the last day of the war: 6i goes on from there on the map with the borders after the war (m1967w;
# CShapes has Israel with Sinai, Gaza, Yehuda and Shomron and the Golan from 10 June 1967 to 25 May 1979). The borders change
# in that join's blend, with the year alone on the date. (Until Dec 16 this piece ran on to 1969 on the 1 June 1967 borders.)
# The map: m1967, the same Mercator as 6c-6g (lon_0=-25, k=0.25), from 140 W to 60 E, with the borders of June 1967 (CShapes,
# work/history/cshapes_sets.py C1967=1967-06-01, its units after 1950 from data/history-borders-cshapes-late.geojson): the
# borders change from 6g's 1950 ones in the join's blend at the start (Africa's states, independent by 1967, in the same colour
# their land had in 1950, so only lines change).
import math
NY, KFAR = 'New York', 'Kfar Chabad'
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
TINT = {'United Kingdom': '#dfe6d4', 'Éire': '#d8e8d0', 'Ireland': '#d8e8d0', 'Francoist Spain': '#f0e2c4', 'Estado Novo': '#e2dcea',
        'French Fourth Republic': '#f0e0cc', 'French Fifth Republic': '#f0e0cc',
        'French Africa': '#f0e6d2', **{c: '#f0e6d2' for c in ('Morocco', 'Algeria', 'Tunisia', 'Mauritania', 'Mali', 'Niger', 'Chad', 'Senegal', 'Guinea',
                                                              'Burkina Faso (Upper Volta)', "Cote D'Ivoire", 'Benin', 'Togo', 'Cameroon', 'Central African Republic')},
        'German Federal Republic': '#c9d7ec', 'German Democratic Republic': '#d9d2e4', 'Poland': '#f1d0c2', 'Union of Soviet Socialist Republics': '#b9d2ac',
        'Czechoslovakia': '#e2d4ea', 'Second Republic of Austria': '#efe0b4', 'Hungary': '#e6d8c4', 'Republic of Italy': '#d6e4d0',
        'Socialist Federal Republic of Yugoslavia': '#efd9cf', 'Kingdom of Greece': '#d3e0ef', 'Republic of Turkey': '#dccbe8',
        'Kingdom of Egypt': '#f0dcc4', 'Egypt': '#f0dcc4', 'Gaza': '#f0dcc4',
        'British Africa': '#e9e2c4', 'Sudan': '#e9e2c4', 'Kingdom of Romania': '#e6dcef', 'Romania': '#e6dcef', "People's Republic of Bulgaria": '#f0d6c0',
        'Kingdom of Belgium': '#e4e4d2', 'Netherlands': '#e4e4d2', 'Luxembourg': '#e4e4d2', 'Albania': '#ead8d8', 'Syria': '#e2dcea', 'Lebanon': '#ecd6d6',
        'Kingdom of Saudi Arabia': '#efe4d0', 'Italian Africa': '#ece4d4', 'Libya': '#ece4d4', 'Swiss Confederation': '#ecd6d6',
        'Kingdom of Iraq': '#e9e2c4', 'Iraq': '#e9e2c4', 'Israel': '#d6e3f0', 'Kingdom of Jordan': '#e6d8c4', 'West Bank': '#e6d8c4', 'Denmark': '#efd9cf',
        'Kingdom of Sweden': '#d3e0ef', 'Kingdom of Norway': '#e6dcef', 'Republic of Finland': '#e4e4d2', 'Republic of Iceland': '#d3e0ef',
        'Canada': '#e6dbe2', 'British Colonial Empire': '#e6dbe2'}
SHLIACH = '#2d5f8a'
JOURNEY = {
 'canvas': 'm1967', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (as 6g: Canada unnamed; the small countries unnamed, the middle-sized ones in the small type)
 'labels_hide': ['CANADA', 'JORDAN', 'BELGIUM', 'NETHERLANDS', 'SWITZERLAND', 'AUSTRIA', 'DENMARK', 'ALBANIA', 'HUNGARY', 'CZECHOSLOVAKIA', 'LEBANON', 'PORTUGAL'],
 'labels_small': ['WEST GERMANY', 'EAST GERMANY', 'POLAND', 'ROMANIA', 'YUGOSLAVIA', 'BULGARIA', 'GREECE', 'TUNISIA', 'SYRIA', 'NORWAY', 'FINLAND',
                  'IRELAND'],
 'sides': {'Casablanca': 1, 'Meknes': 0, 'Paris': 3},
 'country_alts': False,
 # (UNITED STATES in the middle of the country, Kansas, for the United States view; on two lines, so that from 6g's view it is
 #  wholly off the picture: on one line it stood half on the left edge there all the while, and was left off for the whole clip)
 'rename': {'UNITED STATES': 'UNITED\nSTATES'},
 'label_xy': {'MOROCCO': (-6.3, 30.4), 'FRANCE': (2.4, 46.4), 'WEST GERMANY': (11.2, 49.6), 'TUNISIA': (9.5, 34.0), 'UNITED\nSTATES': (-98.5, 39.3)},   # (by its name as renamed)
 'tint': TINT,
 'networks': {}, 'box': (-125, 25, 42, 55),
 'places': {NY: (-73.991, 40.771)},
 'named': [NY],
 'towns_add': [(KFAR, 34.853, 31.988, 1), ('Meknes', -5.555, 33.895, 1), ('Marseille', 5.37, 43.30, 1), ('Casablanca', -7.59, 33.57, 1)],
 'towns_hide': ['Yerushalayim', 'Tel Aviv'],
 'start': '1952-06-01T00:00',
 'carry': {'clip': 'nesius', 'trip': None, 'hold': 2.0, 'fade': 2.0},
 'hq': [('1952-06-01T00:00', NY)],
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
 'end': '1967-06-10T00:00',
 # (the dates: the year alone, and the day for Mivtza Tefillin's caption; from 5 June the year alone again, so the date stands
 #  still through the join into 6i)
 'full_dates': [('1967-06-01T00:00', '1967-06-05T00:00')],
 'holds': [('1952-06-01T00:00', 2.0)],
 'spans': [('1952-06-01T00:00', '1967-06-02T00:00', 8.0), ('1967-06-02T00:00', '1967-06-04T00:00', 5.5),
           ('1967-06-04T00:00', '1967-06-10T00:00', 1.0)],
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 1.0,
 'captions': [
  dict(text='Two days before the Six-Day War, the Rebbe launches Mivtza Tefillin', **{'from': '1967-06-02T00:00', 'to': '1967-06-04T00:00'}),
 ],
 # (6g's last picture, 'world' there: the same map scale, the same zoom)
 'views': {'world0': (-91.1, 20.5, 37.5, 60.0, 0.536)},
 'camera': [('1952-06-01T00:00', 'world0')],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY], 'importance': [NY],
}
