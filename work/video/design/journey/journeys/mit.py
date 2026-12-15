# The Mitteler Rebbe, 1813-1827: the film's second piece, as one continuous shot on the w1813 map (w1745 made wider, to reach
# Karlsbad; the same projection, so it goes on from the Alter Rebbe's last picture without a cut). Its borders: the Alter
# Rebbe's map as it stood at the end of 1812, then from the Congress of Vienna (9 June 1815) CShapes Europe (dated_clio.py).
# It opens on alter_rebbe's last picture, 24 Teves 5573: the Alter Rebbe's last trip and his grey dot at Haditch go as a trip's line
# goes ('carry'), and the Mitteler Rebbe's dot comes in at Kremenchug, where the news reached him.
# Captions: the approved timeline (data/history-lives.json, entries 23-28), word for word but for the spelling of Niezhin, as
# the map has it; four more of ours (the trips to say maamarim; Königsberg and Karlsbad; Reb Akiva Eiger in Posen; Haditch for
# Rosh Hashana 5588; the owner, Dec 14: "full permission to put captions that you choose in").
# Places and days (data/history-records.json and the stays in data/history-lives.json, from the Igros Kodesh of the Mitteler
# Rebbe, its introduction and notes):
#   1813: in Kremenchug until the summer (letter 6: "until the middle of the summer"); after Shavuos, by Haditch, where he goes
#   to his father's kever, to Shklov (the editor's note; Shklov, July), then from town to town; settles in Lubavitch on
#   Ches-Yud Elul 5573 (the approved timeline).
#   1814-1827: his trips to say maamarim, from the table of his journeys in the introduction (p. 20), by month: Beshenkovitch
#   (19 Cheshvan 5575, a letter from there), Bichov and Rogatchov (Adar 5575), Minsk (Elul 5576), Rogatchov and Bichov (Av 5577),
#   Liepli and Kremenchug (Sivan and Tammuz 5578), Bichov (Kislev 5579), Bobruisk (Shevat 5579), Shklov and Vitebsk (Iyar-Av
#   5579), Nevel and Velizh (Cheshvan 5580), Bichov and Vitebsk (5581), Bobruisk, Shklov and Nevel (5582), Bichov and Homel
#   (Iyar 5583), Bobruisk (Teves 5584), Vitebsk and Homel (5584), Shklov (5585), Homel (Kislev 5586), Shklov, Vitebsk and
#   Rogatchov (5586), Shklov and Homel (5587). (Surazh, Sivan 5584, left out: which Surazh is not known.)
#   1825: after Shavuos (6 Sivan, 23 May) from Lubavitch to Königsberg, to the doctors, by Borisov (a maamar there, Sivan); on
#   1 Tammuz at Friemark (not identified: no stop of its own), then Posen (Reb Akiva Eiger: letter 57); 8 Tammuz at Kreinstadt
#   by Glogau; on by Dresden to Karlsbad, 14 Tammuz; from there to Teplitz, and home towards Elul; Liozna (a maamar, Elul).
#   The arrest: after Sukkos, 28 Tishrei 5586, taken to Vitebsk; released 10 Kislev (20 Nov 1825).
#   1827: Shklov, Homel; to Haditch for the Yamim Noraim (Rosh Hashana 22 Sep 1827); on the way home, at Niezhin, ill until
#   Kislev; histalkus 9 Kislev 5588 (28 Nov 1827).
# Not known, so worked out (the date then shows only the year, or the month): the days of every trip but the arrest and
# release; the order of two towns in one month; the hours of every trip; the roads (see 'networks').
# Inputs to build first (in the work folder): dated_clio.py REPO w1813; journey/pale_dated.py w1813 <repo>/data/history-pale-provinces-1897.geojson;
# and alter_rebbe built (out/alter_rebbe_clip.json, for 'carry').
T = lambda d: d + 'T08:00'
A = lambda d: d + 'T16:00'
def trip(name, stops, days):
    """Lubavitch and back through stops: days = [(dep, arr), ...] for each leg, in order"""
    path = ['Lubavitch'] + stops + ['Lubavitch']
    return [dict(a=a, b=b, mode='wagon', trip=name, dep=T(d0), arr=A(d1)) for (a, b), (d0, d1) in zip(zip(path, path[1:]), days)]

JOURNEY = {
 'canvas': 'w1813', 'north_up': True, 'sharp': 1.25, 'simplify': 0.4, 'smooth': 2,
 'tint': {'Russian Empire': '#b9d2ac', 'Polish-Lithuanian Commonwealth': '#f1d0c2', 'Duchy of Warsaw': '#f1d0c2', 'Austria': '#efe0b4',
          'Kingdom of Prussia': '#c9d7ec', 'Duchy of Courland': '#e4e4d2', 'Kingdom of Sweden': '#e6dcef', 'Principality of Moldavia': '#e2d4ea',
          'Ottoman Empire': '#dccbe8', 'Crimean Khanate': '#e6d8c4',
          # (new in these years: Saxony and Bavaria, Prussia's and Austria's neighbours on the way to Karlsbad, and Cracow)
          'Kingdom of Saxony': '#e6dcef', 'Kingdom of Bavaria': '#f1d0c2', 'Free City of Krakow': '#e4e4d2'},
 # The roads (the owner, Dec 15: "Are you properly using the roads of the time???"): every trip along the roads of the 1820s
 # atlas of the Russian Empire (Imperiia, Harvard: GARE_roads, main, provincial and district post roads and carriage roads;
 # fetched from services1.arcgis.com/qN3V93cYGMKQCOxL/arcgis/rest/services/GARE_roads, kept out of the repo for size; the post
 # roads alone are in data/roads_1820s), the shortest way on them. Which road he took is not known. Where the atlas has no
 # road between two towns, or only a long way round (it has none from Lubavitch to Vitebsk, Liozna, Nevel or Velizh), and
 # outside the Russian Empire (Prussia, Saxony, Bohemia: not in the atlas), a plain line ('road_max').
 'networks': {'road': [('../ne_roads/roads1812.geojson', 1.0)],
              'wagon': [('../roads/gare_main.geojson', 1.0), ('../roads/gare_prov.geojson', 1.05), ('../roads/gare_dist.geojson', 1.1),
                        ('../roads/gare_carr.geojson', 1.3)]}, 'box': (11, 46, 45, 61), 'road_max': 1.45,
 'places': {'Kremenchug': (33.42, 49.07), 'Haditch': (33.99, 50.37), 'Shklov': (30.287, 54.213), 'Lubavitch': (30.956, 54.833),
            'Beshenkovitch': (29.45, 55.05), 'Bichov': (30.246, 53.521), 'Rogatchov': (30.0494, 53.0889), 'Minsk': (27.56, 53.9),
            'Liepli': (28.6957, 54.8833), 'Bobruisk': (29.22, 53.14), 'Vitebsk': (30.205, 55.19), 'Nevel': (29.92, 56.02),
            'Velizh': (31.2, 55.61), 'Homel': (30.98, 52.43), 'Borisov': (28.5, 54.23), 'Königsberg': (20.51, 54.71),
            'Posen': (16.93, 52.41), 'Karlsbad': (12.871, 50.231), 'Teplitz': (13.83, 50.64), 'Liozna': (30.797, 55.024),
            'Niezhin': (31.89, 51.05),
            # (points the plain lines bend through: no places of his, never named; Kreinstadt by Glogau, and Dresden)
            'w-gl': (16.08, 51.66), 'w-dr': (13.74, 51.05)},
 'start': '1812-12-27T12:00',
 # (the films's join: alter_rebbe's last trip, the flight of 1812 and the way to Haditch, and his dot there, as alter_rebbe leaves them)
 'carry': {'clip': 'alter_rebbe', 'trip': '1812', 'hold': 0.6, 'fade': 1.2},
 'full_dates': [('1812-12-27T00:00', '1812-12-27T13:00'), ('1813-09-12T12:00', '1813-09-14T12:00'), ('1825-10-09T12:00', '1825-10-12T00:00'),
                ('1825-11-19T12:00', '1825-11-22T00:00'), ('1827-11-27T12:00', '1827-12-01T00:00')],
 # (the months, where the days are not known: Sivan 5573 to its end, no 'Tammuz' or 'July' for a moment as he nears Shklov;
 # in 1827 up to Tes Kislev, with no year between Cheshvan and the full date)
 'month_only': [('1813-06-05T00:00', '1813-06-28T12:00'), ('1825-05-24T00:00', '1825-09-02T12:00'), ('1827-09-01T00:00', '1827-11-27T12:00')],
 'legs': [
  # 1813: Kremenchug to Lubavitch
  dict(a='Kremenchug', b='Haditch', mode='wagon', trip='1813', dep=T('1813-06-07'), arr=A('1813-06-10')),
  dict(a='Haditch', b='Shklov', mode='wagon', trip='1813', dep=T('1813-06-13'), arr=A('1813-07-01')),
  dict(a='Shklov', b='Lubavitch', mode='wagon', trip='1813', dep=T('1813-09-10'), arr='1813-09-13T12:00'),
  # 1814-1825: from Lubavitch to the towns, to say maamarim
  *trip('1814', ['Beshenkovitch'], [('1814-10-28', '1814-10-30'), ('1814-11-06', '1814-11-08')]),
  *trip('1815', ['Bichov', 'Rogatchov'], [('1815-03-01', '1815-03-04'), ('1815-03-12', '1815-03-13'), ('1815-03-22', '1815-03-27')]),
  *trip('1816', ['Minsk'], [('1816-09-01', '1816-09-05'), ('1816-09-20', '1816-09-25')]),
  *trip('1817', ['Rogatchov', 'Bichov'], [('1817-08-01', '1817-08-05'), ('1817-08-15', '1817-08-16'), ('1817-08-25', '1817-08-28')]),
  *trip('1818a', ['Liepli'], [('1818-06-01', '1818-06-04'), ('1818-06-15', '1818-06-18')]),
  *trip('1818b', ['Kremenchug'], [('1818-07-01', '1818-07-12'), ('1818-07-25', '1818-08-06')]),
  *trip('1818c', ['Bichov'], [('1818-12-01', '1818-12-03'), ('1818-12-15', '1818-12-17')]),
  *trip('1819a', ['Bobruisk'], [('1819-02-01', '1819-02-05'), ('1819-02-18', '1819-02-22')]),
  *trip('1819b', ['Shklov'], [('1819-05-01', '1819-05-03'), ('1819-05-15', '1819-05-17')]),
  *trip('1819c', ['Vitebsk'], [('1819-07-25', '1819-07-27'), ('1819-08-20', '1819-08-22')]),
  *trip('1819d', ['Nevel', 'Velizh'], [('1819-11-01', '1819-11-04'), ('1819-11-15', '1819-11-17'), ('1819-11-28', '1819-11-30')]),
  *trip('1821a', ['Bichov'], [('1821-05-01', '1821-05-03'), ('1821-05-15', '1821-05-17')]),
  *trip('1821b', ['Vitebsk'], [('1821-08-01', '1821-08-02'), ('1821-08-20', '1821-08-21')]),
  *trip('1822a', ['Bobruisk'], [('1822-01-01', '1822-01-05'), ('1822-01-18', '1822-01-22')]),
  *trip('1822b', ['Shklov'], [('1822-03-01', '1822-03-03'), ('1822-03-15', '1822-03-17')]),
  *trip('1822c', ['Nevel'], [('1822-08-01', '1822-08-04'), ('1822-08-18', '1822-08-21')]),
  *trip('1823a', ['Bichov', 'Homel'], [('1823-05-01', '1823-05-03'), ('1823-05-10', '1823-05-14'), ('1823-05-25', '1823-06-01')]),
  *trip('1823b', ['Bobruisk'], [('1823-12-01', '1823-12-05'), ('1823-12-28', '1824-01-01')]),
  *trip('1824a', ['Vitebsk'], [('1824-05-01', '1824-05-02'), ('1824-05-15', '1824-05-16')]),
  *trip('1824b', ['Homel'], [('1824-06-01', '1824-06-06'), ('1824-06-20', '1824-06-26')]),
  *trip('1825a', ['Shklov'], [('1825-03-01', '1825-03-03'), ('1825-03-15', '1825-03-17')]),
  # 1825: to Königsberg and Karlsbad, and home
  dict(a='Lubavitch', b='Borisov', mode='wagon', trip='1825k', dep=T('1825-05-25'), arr=A('1825-05-27')),
  dict(a='Borisov', b='Königsberg', mode='wagon', trip='1825k', dep=T('1825-05-29'), arr=A('1825-06-09')),
  dict(a='Königsberg', b='Posen', mode='wagon', trip='1825k', dep=T('1825-06-13'), arr=A('1825-06-20')),
  dict(a='Posen', b='Karlsbad', mode='wagon', trip='1825k', via=['w-gl', 'w-dr'], dep=T('1825-06-21'), arr=A('1825-06-30')),
  dict(a='Karlsbad', b='Teplitz', mode='wagon', trip='1825k', dep=T('1825-08-04'), arr=A('1825-08-05')),
  dict(a='Teplitz', b='Lubavitch', mode='wagon', trip='1825k', dep=T('1825-08-12'), arr=A('1825-08-30')),
  *trip('1825l', ['Liozna'], [('1825-09-02', '1825-09-03'), ('1825-09-07', '1825-09-08')]),
  # the arrest: taken to Vitebsk after Sukkos, 28 Tishrei 5586; released on Yud Kislev
  dict(a='Lubavitch', b='Vitebsk', mode='wagon', trip='1825v', dep='1825-10-10T09:00', arr='1825-10-11T16:00'),
  dict(a='Vitebsk', b='Lubavitch', mode='wagon', trip='1825v', dep='1825-11-21T08:00', arr='1825-11-22T16:00'),
  *trip('1825h', ['Homel'], [('1825-12-01', '1825-12-06'), ('1825-12-20', '1825-12-26')]),
  *trip('1826a', ['Shklov', 'Vitebsk'], [('1826-02-01', '1826-02-03'), ('1826-02-08', '1826-02-10'), ('1826-02-15', '1826-02-16')]),
  *trip('1826b', ['Rogatchov'], [('1826-03-05', '1826-03-09'), ('1826-03-20', '1826-03-24')]),
  *trip('1827a', ['Shklov'], [('1827-03-01', '1827-03-03'), ('1827-03-20', '1827-03-22')]),
  # 1827: his last journey
  dict(a='Lubavitch', b='Shklov', mode='wagon', trip='1827', dep=T('1827-07-01'), arr=A('1827-07-03')),
  dict(a='Shklov', b='Homel', mode='wagon', trip='1827', dep=T('1827-07-28'), arr=A('1827-08-01')),
  dict(a='Homel', b='Haditch', mode='wagon', trip='1827', dep=T('1827-09-05'), arr=A('1827-09-15')),
  dict(a='Haditch', b='Niezhin', mode='wagon', trip='1827', dep=T('1827-10-16'), arr=A('1827-10-20')),
 ],
 # (on past his coming to Niezhin, where he is buried: to the histalkus, Tes Kislev)
 'end': '1827-11-28T12:00',
 'route_fade': (0.6, 0.8),
 'heb_sunset': True,
 # (quicker than the Alter Rebbe's clip: some thirty short trips out of Lubavitch and back, each a few seconds)
 'stay': (0.15, 0.08), 'speed': 420, 'cam_speed': 450, 'passes': 8, 'ramp': 0.4, 'run_floor': 0.7, 'tail': 3.0,
 # (the long stays with a caption up: as long as it takes to read it)
 'spans': [('1812-12-28T12:00', '1813-06-01T00:00', 4.0), ('1813-07-01T16:00', '1813-09-10T08:00', 1.6),
           ('1814-10-01T00:00', '1814-10-28T08:00', 3.4), ('1821-01-01T00:00', '1821-05-01T08:00', 3.4),
           ('1825-05-20T00:00', '1825-05-25T08:00', 2.4), ('1825-08-30T16:00', '1825-09-02T08:00', 6.6),
           ('1825-10-11T16:00', '1825-11-19T12:00', 4.0), ('1827-10-20T16:00', '1827-11-27T12:00', 1.6)],
 # (24 Teves held while the Alter Rebbe's last trip goes and the Mitteler Rebbe's dot comes in, the date as the clip before left it)
 'holds': [('1812-12-27T12:00', 2.2), ('1813-09-13T12:00', 3.0), ('1825-06-11T12:00', 2.4), ('1825-06-20T16:00', 2.6), ('1825-10-10T09:00', 2.0), ('1825-11-20T12:00', 2.8),
           ('1827-09-15T16:00', 3.0), ('1827-11-28T12:00', 4.6)],
 'captions': [
  dict(text='The Mitteler Rebbe accepts the nesius in Kremenchug', **{'from': '1812-12-28T12:00', 'to': '1813-06-01T00:00'}),
  dict(text='The Mitteler Rebbe leaves Kremenchug for White Russia, saying maamarim in town after town', **{'from': '1813-06-05T00:00', 'to': '1813-07-01T16:00'}),
  dict(text='Ches-Yud Elul: the Mitteler Rebbe settles in Lubavitch', **{'from': '1813-09-12T18:00', 'to': '1813-09-13T20:00'}),
  # (ours: the trips, which the map shows for years after)
  dict(text='From Lubavitch, he travels from town to town to say maamarim', **{'from': '1814-10-01T00:00', 'to': '1814-11-08T16:00'}),
  dict(text='The Mitteler Rebbe establishes a Chabad community in Chevron', **{'from': '1821-01-01T00:00', 'to': '1821-05-01T08:00'}),
  # (ours: letters 57-58 and the editor's notes)
  # (in two, each on one line: on two, the caption's text stood over Rogatchov's name at the bottom of the picture)
  dict(text='Unwell, the Mitteler Rebbe travels to Königsberg to see doctors', **{'from': '1825-05-20T00:00', 'to': '1825-06-09T16:00'}),
  dict(text='The doctors send him on to Karlsbad, to take the waters', **{'from': '1825-06-09T16:00', 'to': '1825-06-13T08:00'}),
  dict(text='In Posen, he visits the gaon Reb Akiva Eiger', **{'from': '1825-06-20T12:00', 'to': '1825-06-21T08:00'}),
  dict(text="An informer from Vitebsk sends the government false accusations against the Mitteler Rebbe: that he keeps tzedakah money for himself, and that he helps the Ottoman Empire, Russia's enemy", **{'from': '1825-08-30T16:00', 'to': '1825-09-02T08:00'}),
  dict(text='The Mitteler Rebbe is taken from Lubavitch to Vitebsk, to the governor of the province, and held there under guard while he is questioned', **{'from': '1825-10-10T00:00', 'to': '1825-11-19T12:00'}),
  dict(text='Yud Kislev: the Mitteler Rebbe is released', **{'from': '1825-11-19T18:00', 'to': '1825-11-21T08:00'}),
  # (ours: "Beis Rebbi", in the introduction, p. 38)
  dict(text="The Mitteler Rebbe goes to the Alter Rebbe's ohel in Haditch for Rosh Hashana", **{'from': '1827-09-05T08:00', 'to': '1827-10-16T08:00'}),
  dict(text="Tes Kislev: histalkus of the Mitteler Rebbe in Niezhin, on his 54th birthday, on the way back from the Alter Rebbe's ohel. He is buried in Niezhin", **{'from': '1827-11-27T18:00', 'to': '1827-12-01T00:00'}),
 ],
 # (no further out than 1.0, where the map's smaller towns are named: the towns named on the picture as the Alter Rebbe's clip
 # ends are named on into this one, and a name may not go while it is on the picture; so the camera goes along with him on the
 # long journeys, Kremenchug to Lubavitch, 1818 and 1825, rather than pulling back over the whole of each; from Kremenchug to
 # Lubavitch in one move, through his stop at Haditch: standing there, the names at the bottom of the picture stood under the
 # caption, and were lost from the start. 'home' a little closer than the map is sharpest, so that Bobruisk and Rogatchov stand clear above the caption, Homel just
 # off the picture below it; before it, to 1815, close in on Lubavitch, so the towns named as the Alter Rebbe's clip ends go off
 # the picture before the camera comes to rest under a caption;
 # 'lit' as close as the map allows, so the line west to Borisov passes clear of Shklov's name; in 1827 two views, Lubavitch to
 # Homel, then Homel to Haditch and Niezhin, so neither Liozna at the top nor Haditch at the bottom stands at the edge or under
 # the last caption; the Vitebsk view from the informer's caption on, three lines high: Shklov's name just above it, Bichov just
 # off the bottom of the picture)
 'views': {'end': (33.0, 49.3, 37.4, 51.7), 'kremen': (31.6, 48.52, 35.6, 50.92),
           'home': (27.1, 52.933, 32.3, 56.523, 1.35), 'homec': (27.1, 52.890, 32.3, 56.480, 1.35), 'lub': (29.4, 54.5, 31.8, 55.7, 2.0), 'lit': (21.0, 52.6, 31.4, 56.0), 'west': (12.4, 49.6, 21.0, 55.2, 1.0),
           'vitebsk': (29.4, 54.34, 31.8, 55.54, 2.2), 'l1': (29.6, 51.8, 33.0, 55.0), 'l2': (30.6, 50.2, 34.4, 53.0)},
 'camera': [('1812-12-27T12:00', 'end'), ('1813-01-20T00:00', 'kremen'), ('1813-06-14T00:00', 'lub'), ('1815-02-01T00:00', 'home'),
            ('1818-07-06T00:00', 'kremen'), ('1818-07-31T00:00', 'home'), ('1820-06-01T00:00', 'homec'), ('1821-06-15T00:00', 'home'),
            ('1825-05-12T00:00', 'lit'), ('1825-06-11T00:00', 'west'), ('1825-08-15T00:00', 'lit'),
            ('1825-08-31T00:00', 'vitebsk'), ('1825-11-25T00:00', 'home'), ('1827-07-20T00:00', 'l1'), ('1827-09-08T00:00', 'l2')],
 # (a name stands cut off at an edge for at most a third of a second before the page leaves it off: Homel, just under the
 # bottom of the home view, showed the tops of its letters for just over half a second as the camera slowed)
 'cut_min': 20,
 # (in the home view his dot may go lower, to 0.88 of the picture, no caption up then: Bobruisk and Rogatchov stand just
 # under the usual 0.79, and the camera dipped some 90 px for each trip there, bringing Homel's name up into the picture)
 'safe_at': [('1815-02-15T00:00', '1820-12-25T00:00', (0.16, 0.19, 0.84, 0.88)), ('1821-05-05T00:00', '1825-05-20T00:00', (0.16, 0.19, 0.84, 0.88)),
             ('1825-12-01T00:00', '1827-07-15T00:00', (0.16, 0.19, 0.84, 0.88))],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 3.0, 'fit': (0.8, 0.78),
 'country_middle': False,
 # (the sides the Alter Rebbe's clip has them on as it ends: Haditch above to the left (off the road of 1813, east-west through it), Niezhin, Homel and Bratslav right; Haditch and Niezhin
 # change sides once off the picture, in 1814, so the lines of 1827, from Homel to Haditch and from there to Niezhin, come in clear
 # of their names. Vitebsk above to the left, off Beshenkovitch's dot and the lines to it; Beshenkovitch to the left, off Liozna's)
 'sides': {'Haditch': [('1812-12-27T00:00', 3), ('1814-01-01T00:00', 0)], 'Niezhin': [('1812-12-27T00:00', 0), ('1814-01-01T00:00', 1)],
           # (Homel right: the road runs north and south through it; named as the Alter Rebbe's clip leaves it, then, from when
           # it is off the picture in 1813, no name until his first trip there, 1823: just under the home view, it peeked in
           # each time the camera moved, and its name would only stand cut off there)
          'Homel': [('1812-12-27T00:00', 0), ('1813-08-05T00:00', -1), ('1823-04-20T00:00', 0)], 'Bratslav': 0, 'Vitebsk': 3, 'Beshenkovitch': 1, 'Liepli': 7,
           # (Borisov left of the line to Minsk of 1816, then, from the 1818 trip south, below, off the lines of 1825 to it and on
           # west and off Shklov's name; Bichov right of the lines to Rogatchov and Bobruisk, then, from the journey of 1825, left of those to Homel)
           # (on the roads (Dec 15): Rogatchov below, off the roads from Bichov (in from the north-east), to Bobruisk (west, at
           # the dot's height) and from Bichov to Homel (just east of it); above to the left it ran into Bobruisk's dot as the
           # camera pulled back for the trip to Kremenchug, and was left off for years. The map stands 12 px higher under the
           # Chevron caption ('homec'), which it would otherwise touch; Borisov above to the left, off the road through it to
           # Minsk, then below, off the line west of 1825)
           'Rogatchov': 7,
           'Borisov': [('1812-12-27T00:00', 3), ('1818-07-15T00:00', 7)], 'Bichov': [('1812-12-27T00:00', 0), ('1825-07-01T00:00', 1)]},
 # (as on alter_rebbe's last picture: RUSSIAN EMPIRE north of Moskva, off this clip's views, until the journey west of 1825, when it
 # comes over Lithuania; the T'chum's name in the middle of its part on the picture)
 'labels_hide': ['RUSSIAN EMPIRE'],
 'labels_add': [('RUSSIAN EMPIRE', 36.887, 56.223, '1812-12-27T00:00', [('1825-05-10T00:00', 25.6, 55.3), ('1825-09-05T00:00', 36.887, 56.223)]),
                # (the middle of the T'chum, as on alter_rebbe's last picture: Dec 15, "why is the tchum label weirdly on the side")
                ('T’CHUM HAMOSHAV', 30.1, 51.2, '1812-12-27T00:00'),
                ('DUCHY OF WARSAW', 20.6, 51.9, '1812-12-27T00:00', [], '1815-06-09T00:00')],
 'pale': 'out/w1813_pale.json', 'labels_style': {'T’CHUM HAMOSHAV': 'pale'},
 # (the name at one spot, the middle of the T'chum, going with the map: the owner, Dec 15: "It should be one place and stay there")
 'pale_fixed': True,
 # (the towns of the Alter Rebbe's flight, named on alter_rebbe's last picture: named here too until the camera leaves them)
 'town_at': {'Piena': ['1812-12-27T12:00'], 'Livni': ['1812-12-27T12:00'], 'Yeletz': ['1812-12-27T12:00'], 'Tambov': ['1812-12-27T12:00']},
 # (Niezhin as a town, as the Alter Rebbe's clip has it on the picture as this one starts)
 'key': ['Lubavitch', 'Haditch'],
 # (the Chabad capital, drawn biggest: Lubavitch, from when he settles there, Ches-Yud Elul 5573; Kremenchug, where he only
 # stays until the summer, an ordinary town: the owner, Dec 15, "the way Kremenchug just fucking goofily appears as a big city
 # makes no fucking sense")
 'hq': [('1813-09-13T12:00', 'Lubavitch')],
 'importance': ['Lubavitch', 'Haditch', 'Niezhin', 'Kremenchug', 'Shklov', 'Vitebsk', 'Karlsbad', 'Königsberg', 'Posen', 'Teplitz', 'Liozna'],
 # (the sizes, as in alter_rebbe: bold for Haditch, the Alter Rebbe's ohel; the middle size for Kremenchug once he leaves it, Liozna and
 #  Liadi, the capitals before, Vitebsk, where he is held and questioned in 1825-26, and Lubavitch before it is the capital; the
 #  regular size for the towns he goes to say maamarim, the towns of the trip to the doctors, and Niezhin, where he passes away)
 'tiers': {'Kremenchug': 'mid', 'Lubavitch': 'mid', 'Liozna': 'mid', 'Vitebsk': 'mid', 'Liadi': 'mid', 'Moskva': 'mid'},
 'small': ['Niezhin', 'Beshenkovitch', 'Bichov', 'Rogatchov', 'Minsk', 'Liepli', 'Bobruisk', 'Nevel', 'Velizh', 'Homel', 'Borisov',
           'Shklov', 'Königsberg', 'Posen', 'Karlsbad', 'Teplitz'],
}
