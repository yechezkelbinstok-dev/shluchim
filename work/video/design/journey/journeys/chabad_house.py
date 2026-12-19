# Film piece 6i ("chabad_house"): from the end of the Six-Day War (10 June 1967, where 6h ends) to May 1979, as one continuous
# shot: the timeline's 69-74 (data/history-lives.json), each caption word for word:
#   69 Mivtza Chanukah and Assaf HaRofeh (Chanukah 5728), 70 the first Chabad House, near UCLA (Adar-Nissan 5729, March 1969),
#   71 Nachalat Har Chabad in Kiryat Malachi (5729, 1969), 72 the mivtzoim after Maalot (Sivan 5734), 73 the shluchim to Eretz
#   Yisroel of 5736 (11 Shevat, two captions), 74 the heart attack on Shemini Atzeres 5738 and Rosh Chodesh Kislev (two captions).
# It opens on 6h's last picture (the steady view from New York to Eretz Yisroel, the two shluchim's lines in blue, drawn again
# here as they stand there). Before the Chabad House near UCLA it goes west to the United States, Los Angeles to New York, and
# before Nachalat Har Chabad back to that view, where it stays to the end. (Out to Los Angeles and Eretz Yisroel in one
# picture, from further out, Europe's names crowded each other, and eight had to fade at the start; going across, they slide
# off and on with the map.)
# The map: m1967w, m1967 (the same Mercator as 6c-6h) with the borders of 11 June 1967 (CShapes, cshapes_sets.py
# C1967W=1967-06-11): Israel with Sinai, Gaza, Yehuda and Shomron and the Golan, as CShapes has it from 10 June 1967 to 25 May
# 1979. They come in in the join's blend from 6h (10 June 1967, the year alone on the date). The piece ends on 26 May 1979, when
# CShapes gives Sinai back to Egypt (the peace treaty's first handover); the next piece goes on from there on those borders.
# Not marked: Assaf HaRofeh (Tzrifin), Kiryat Malachi, Maalot, Yerushalayim and Tzfas. From this far out all are within a few
# pixels of Kfar Chabad, whose dot and name are there from 6g; the captions name them.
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
 'canvas': 'm1967w', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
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
 'start': '1967-06-10T00:00',
 'carry': {'clip': 'mivtzoim', 'trip': None, 'hold': 2.0, 'fade': 2.0},
 'hq': [('1967-06-10T00:00', NY)],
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
 'end': '1979-05-26T00:00',
 # (the dates: the year alone between the captions; the month for Chanukah 5728's, the Chabad House's (the timeline has no day),
 #  the mivtzoim's (Sivan 5734) and the second 5736 caption ("over the next years"); the day for Yud-Aleph Shevat and for the
 #  two of 5738, the night of Shemini Atzeres (after sunset on 3 October: 22 Tishrei) and Rosh Chodesh Kislev)
 'full_dates': [('1976-01-13T00:00', '1976-01-14T00:00'), ('1977-10-03T19:00', '1977-11-11T23:59')],
 'month_only': [('1967-12-20T00:00', '1968-01-06T00:00'), ('1969-02-25T00:00', '1969-04-05T00:00'), ('1974-05-22T00:00', '1974-06-21T00:00'),
                ('1976-01-14T00:00', '1976-02-01T00:00')],
 'holds': [('1967-06-10T00:00', 1.6)],
 'spans': [('1967-06-10T00:00', '1967-12-25T00:00', 2.5), ('1967-12-25T00:00', '1968-01-03T00:00', 9.0),
           ('1968-01-03T00:00', '1969-03-01T00:00', 4.0), ('1969-03-01T00:00', '1969-03-31T00:00', 9.5),
           ('1969-03-31T00:00', '1969-06-01T00:00', 4.0), ('1969-06-01T00:00', '1969-09-01T00:00', 5.5),
           ('1969-09-01T00:00', '1974-05-24T00:00', 4.0), ('1974-05-24T00:00', '1974-06-18T00:00', 10.0),
           ('1974-06-18T00:00', '1976-01-13T06:00', 3.0), ('1976-01-13T06:00', '1976-01-13T15:00', 7.5),
           ('1976-01-13T15:00', '1976-01-14T00:00', 0.5), ('1976-01-14T00:00', '1976-01-31T00:00', 8.0),
           ('1976-01-31T00:00', '1977-10-03T20:00', 3.0), ('1977-10-03T20:00', '1977-10-03T23:30', 9.5),
           ('1977-10-03T23:30', '1977-11-11T09:00', 2.5), ('1977-11-11T09:00', '1977-11-11T15:30', 7.5),
           ('1977-11-11T15:30', '1979-05-26T00:00', 3.0)],
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 1.0,
 'captions': [
  dict(text='Chanukah 5728: the Rebbe launches Mivtza Chanukah. That first year, chassidim light the menorah with soldiers wounded in the Six-Day War, '
            'at Assaf HaRofeh hospital', **{'from': '1967-12-25T00:00', 'to': '1968-01-03T00:00'}),
  dict(text="Near UCLA in Los Angeles, Shlomo Cunin, the Rebbe's shliach to California, opens the world's first Chabad House. The Rebbe says it "
            'should be the model for the whole world', **{'from': '1969-03-01T00:00', 'to': '1969-03-31T00:00'}),
  dict(text='Nachalat Har Chabad is founded in Kiryat Malachi for olim from Russia', **{'from': '1969-06-01T00:00', 'to': '1969-09-01T00:00'}),
  dict(text='After the terror attack in Maalot, alongside Mivtza Tefillin the Rebbe launches Mivtza Mezuzah, Mivtza Torah, Mivtza Bayis Malei '
            'Seforim and Mivtza Tzedakah', **{'from': '1974-05-24T00:00', 'to': '1974-06-18T00:00'}),
  dict(text='The Rebbe sends 22 young shluchim to Eretz Yisroel, eleven to Yerushalayim and eleven to Tzfas', **{'from': '1976-01-13T06:00', 'to': '1976-01-13T15:00'}),
  dict(text='Over the next years, they and the shluchim sent after them spread across the whole country, opening yeshivos, schools and Chabad Houses',
       **{'from': '1976-01-14T00:00', 'to': '1976-01-31T00:00'}),
  dict(text='Shemini Atzeres: during hakafos, the Rebbe has a severe heart attack. He refuses to go to the hospital, and for more than a month he is '
            'treated in his room in 770', **{'from': '1977-10-03T20:00', 'to': '1977-10-03T23:30'}),
  dict(text='Rosh Chodesh Kislev: the Rebbe goes home for the first time since the heart attack. Chassidim dance in 770 all night',
       **{'from': '1977-11-11T09:00', 'to': '1977-11-11T15:30'}),
 ],
 # (6h's last picture ('world0', 6g's 'world': the same map scale, the same zoom); the United States for the Chabad House, Los
 #  Angeles to New York, as close as the map is sharp; then 'world0' again to the end)
 'views': {'world0': (-91.1, 20.5, 37.5, 60.0, 0.536), 'usa': (-126.0, 25.0, -64.0, 50.5, 1.17)},
 'camera': [('1967-06-10T00:00', 'world0'), ('1969-02-12T00:00', 'usa', 1.0, 2.6), ('1969-05-22T00:00', 'world0', 1.0, 2.6)],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY], 'importance': [NY],
}
