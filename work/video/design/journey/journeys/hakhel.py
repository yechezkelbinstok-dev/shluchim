# Film piece 6j ("hakhel"): from 26 May 1979 (where 6i ends: CShapes gives Sinai back to Egypt) to 3 October 1990 (Germany
# one again), as one continuous shot on the steady view from New York to Eretz Yisroel: the timeline's 75-82
# (data/history-lives.json), each caption word for word: 75 the menorah across from the White House (Chanukah 5740), 76 the
# Lag BaOmer parades (5740), 77 Tzivos Hashem (5741), 78 the seforim taken from the library (winter 5745), 79 Sunday dollars
# (11 Nissan 5746), 80 Hei Teves (5747), 81 the first worldwide Kinus HaShluchim (Shabbos Mevorchim Kislev 5748), 82 Chof-Beis
# Shevat (5748).
# The map: m1979, m1967's with the borders of 26 May 1979 (cshapes_sets.py C1979=1979-05-26): Sinai Egypt's again, the
# Spanish Sahara Morocco's and Mauritania's (from 1976; CShapes moves Mauritania's part to Morocco on 5 Aug 1979, not drawn
# here). They come in in the join's blend from 6i (the year alone on the date). Greece, Spain and Portugal have new names in
# CShapes after 1967 (Hellenic Republic, Kingdom of Spain, Portuguese Republic): the same colours under the new names.
# It ends on 3 October 1990, when the two Germanies become one: the next piece starts there on a set of that day.
# Not marked: Washington (the White House). From this far out it is a few pixels from New York.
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
TINT = {'United Kingdom': '#dfe6d4', 'Éire': '#d8e8d0', 'Ireland': '#d8e8d0', 'Francoist Spain': '#f0e2c4', 'Estado Novo': '#e2dcea',
        'French Fourth Republic': '#f0e0cc', 'French Fifth Republic': '#f0e0cc',
        'French Africa': '#f0e6d2', **{c: '#f0e6d2' for c in ('Morocco', 'Algeria', 'Tunisia', 'Mauritania', 'Mali', 'Niger', 'Chad', 'Senegal', 'Guinea',
                                                              'Burkina Faso (Upper Volta)', "Cote D'Ivoire", 'Benin', 'Togo', 'Cameroon', 'Central African Republic')},
        'German Federal Republic': '#c9d7ec', 'German Democratic Republic': '#d9d2e4', 'Poland': '#f1d0c2', 'Union of Soviet Socialist Republics': '#b9d2ac',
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
 'canvas': 'm1979', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (as 6g: Canada unnamed; the small countries unnamed, the middle-sized ones in the small type)
 'labels_hide': ['CANADA', 'JORDAN', 'BELGIUM', 'NETHERLANDS', 'SWITZERLAND', 'AUSTRIA', 'DENMARK', 'ALBANIA', 'HUNGARY', 'CZECHOSLOVAKIA', 'LEBANON', 'PORTUGAL'],
 'labels_small': ['WEST GERMANY', 'EAST GERMANY', 'POLAND', 'ROMANIA', 'YUGOSLAVIA', 'BULGARIA', 'GREECE', 'TUNISIA', 'SYRIA', 'NORWAY', 'FINLAND',
                  'IRELAND'],
 'sides': {'Casablanca': 1, 'Meknes': 0, 'Paris': 3, KFAR: 1},   # (Kfar Chabad left of its dot, as from 6g, also after the United States)
 'country_alts': False,
 # (UNITED STATES in the middle of the country, Kansas, for the United States view; on two lines, so that from 6g's view it is
 #  wholly off the picture: on one line it stood half on the left edge there all the while, and was left off for the whole clip)
 'rename': {'UNITED STATES': 'UNITED\nSTATES'},
 'label_xy': {'MOROCCO': (-6.3, 30.4), 'FRANCE': (2.4, 46.4), 'WEST GERMANY': (11.2, 49.6), 'TUNISIA': (9.5, 34.0), 'LIBYA': (14.5, 28.0), 'UNITED\nSTATES': (-98.5, 39.3)},   # (by its name as renamed)
 'tint': TINT,
 'networks': {}, 'box': (-125, 25, 42, 55),
 'places': {NY: (-73.991, 40.771)},
 'named': [NY],
 'towns_add': [(KFAR, 34.853, 31.988, 1), ('Meknes', -5.555, 33.895, 1), ('Marseille', 5.37, 43.30, 1), ('Casablanca', -7.59, 33.57, 1)],
 'towns_hide': ['Yerushalayim', 'Tel Aviv'],
 'start': '1979-05-26T00:00',
 'carry': {'clip': 'chabad_house', 'trip': None, 'hold': 2.0, 'fade': 2.0},
 'hq': [('1979-05-26T00:00', NY)],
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
 'end': '1990-10-03T00:00',
 # (the dates: the year alone between the captions and for Tzivos Hashem's (5741) and the seforim's (winter 5745); the month for
 #  Chanukah 5740's; the day for the other five)
 'full_dates': [('1980-05-04T00:00', '1980-05-05T00:00'), ('1986-04-20T00:00', '1986-04-21T00:00'), ('1987-01-06T00:00', '1987-01-07T00:00'),
                ('1987-11-21T00:00', '1987-11-22T00:00'), ('1988-02-10T00:00', '1988-02-11T00:00')],
 'month_only': [('1979-12-10T00:00', '1979-12-20T00:00')],
 'holds': [('1979-05-26T00:00', 1.6)],
 'spans': [('1979-05-26T00:00', '1979-12-15T00:00', 2.5), ('1979-12-15T00:00', '1979-12-19T00:00', 7.0),
           ('1979-12-19T00:00', '1980-05-04T08:00', 2.5), ('1980-05-04T08:00', '1980-05-04T17:00', 5.5),
           ('1980-05-04T17:00', '1981-01-15T00:00', 2.5), ('1981-01-15T00:00', '1981-06-15T00:00', 4.5),
           ('1981-06-15T00:00', '1984-10-25T00:00', 3.5), ('1984-10-25T00:00', '1984-12-15T00:00', 10.0),
           ('1984-12-15T00:00', '1986-04-20T08:00', 2.5), ('1986-04-20T08:00', '1986-04-20T17:00', 10.0),
           ('1986-04-20T17:00', '1987-01-06T08:00', 2.0), ('1987-01-06T08:00', '1987-01-06T15:00', 8.5),
           ('1987-01-06T15:00', '1987-11-21T08:00', 2.0), ('1987-11-21T08:00', '1987-11-21T15:00', 8.0),
           ('1987-11-21T15:00', '1988-02-10T08:00', 2.0), ('1988-02-10T08:00', '1988-02-10T15:00', 5.5),
           ('1988-02-10T15:00', '1990-10-03T00:00', 3.0)],
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 1.0,
 'captions': [
  dict(text='Chanukah 5740: President Carter takes part in the lighting of a public menorah across from the White House',
       **{'from': '1979-12-15T00:00', 'to': '1979-12-19T00:00'}),
  dict(text="At the Rebbe's call, Lag BaOmer parades are held around the world", **{'from': '1980-05-04T08:00', 'to': '1980-05-04T17:00'}),
  dict(text='The Rebbe founds Tzivos Hashem', **{'from': '1981-01-15T00:00', 'to': '1981-06-15T00:00'}),
  dict(text="Seforim start disappearing from the Frierdiker Rebbe's library in 770. It turns out his grandson has been taking them to sell, "
            'and Agudas Chassidei Chabad takes him to court', **{'from': '1984-10-25T00:00', 'to': '1984-12-15T00:00'}),
  dict(text='Yud-Aleph Nissan, his birthday: the Rebbe begins Sunday dollars. Every Sunday he stands for hours as thousands pass by, giving '
            'each a dollar for tzedakah and a bracha', **{'from': '1986-04-20T08:00', 'to': '1986-04-20T17:00'}),
  dict(text='Hei Teves, Didan Notzach: the court rules the library belongs to Agudas Chassidei Chabad. Chassidim dance in 770 for seven days',
       **{'from': '1987-01-06T08:00', 'to': '1987-01-06T15:00'}),
  dict(text='5748, the year of Hakhel: the first worldwide Kinus HaShluchim brings shluchim from all over the world to 770',
       **{'from': '1987-11-21T08:00', 'to': '1987-11-21T15:00'}),
  dict(text='Chof-Beis Shevat: histalkus of Rebbetzin Chaya Mushka', **{'from': '1988-02-10T08:00', 'to': '1988-02-10T15:00'}),
 ],
 # (6i's last picture, 'world0' (6g's 'world': the same map scale, the same zoom), to the end)
 'views': {'world0': (-91.1, 20.5, 37.5, 60.0, 0.536)},
 'camera': [('1979-05-26T00:00', 'world0')],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY], 'importance': [NY],
}
