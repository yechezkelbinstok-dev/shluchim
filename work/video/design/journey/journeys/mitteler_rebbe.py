# The Mitteler Rebbe, 1813-1827 (journeys/mit.py until Dec 15): the film's second piece, as one continuous shot on the w1813 map (w1745 made wider, to reach
# Karlsbad; the same projection, so it goes on from the Alter Rebbe's last picture without a cut). Its borders: the Alter
# Rebbe's map as it stood at the end of 1812, then from the Congress of Vienna (9 June 1815) CShapes Europe (dated_clio.py).
# It opens on alter_rebbe's last picture, 24 Teves 5573: the Alter Rebbe's last trip and his grey dot at Haditch go as a trip's line
# goes ('carry'), and the Mitteler Rebbe's dot comes in at Kremenchug, where the news reached him.
# Captions: the approved timeline (data/history-lives.json, entries 23-28), word for word but for the spelling of Niezhin, as
# the map has it; one more of ours (Haditch for Rosh Hashana 5588; the owner, Dec 14: "full permission to put captions that
# you choose in").
# Only the journeys that matter (the owner, Dec 15): the move to Lubavitch in 1813, the arrest of 1825 and the last journey of
# 1827. His some thirty trips to say maamarim (the table of his journeys in the introduction to his Igros Kodesh, p. 20) and
# the journey to the doctors in Königsberg and Karlsbad in 1825 are not drawn.
# Places and days (data/history-records.json and the stays in data/history-lives.json, from the Igros Kodesh of the Mitteler
# Rebbe, its introduction and notes):
#   1813: in Kremenchug until the summer (letter 6: "until the middle of the summer"); after Shavuos, by Haditch, where he goes
#   to his father's kever, to Shklov (the editor's note; Shklov, July), then from town to town; settles in Lubavitch on
#   Ches-Yud Elul 5573 (the approved timeline).
#   The arrest: after Sukkos, 28 Tishrei 5586, taken to Vitebsk; released 10 Kislev (20 Nov 1825). The way there by Liozna, on
#   the stand-in roads (no road between them in the 1820s atlas: roads_extra/make_standin_roads.py).
#   1827: Shklov, Homel; to Haditch for the Yamim Noraim (Rosh Hashana 22 Sep 1827); on the way home, at Niezhin, ill until
#   Kislev; histalkus 9 Kislev 5588 (28 Nov 1827).
# Not known, so worked out (the date then shows only the year, or the month): the days of every trip but the arrest and
# release, the hours of every trip, the roads (see 'networks').
# Inputs to build first (in the work folder): dated_clio.py REPO w1813; journey/pale_dated.py w1813 <repo>/data/history-pale-provinces-1897.geojson;
# and alter_rebbe built (out/alter_rebbe_clip.json, for 'carry').
T = lambda d: d + 'T08:00'
A = lambda d: d + 'T16:00'

JOURNEY = {
 'canvas': 'w1813', 'north_up': True, 'sharp': 1.25, 'simplify': 0.4, 'smooth': 2,
 # (the camera kept to the map's height when this piece was made: w1813 grew 400 px south later, extend_south.py)
 'clamp_h': 2656,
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
                        ('../roads/gare_carr.geojson', 1.3),
                        # (stand-ins where the atlas has none: Lubavitch to Vitebsk by Liozna, roads_extra/make_standin_roads.py)
                        ('roads_extra/lubavitch_liozna.geojson', 1.0), ('roads_extra/vitebsk_liozna.geojson', 1.0)]}, 'box': (11, 46, 45, 61), 'road_max': 1.45,
 'places': {'Kremenchug': (33.42, 49.07), 'Haditch': (33.99, 50.37), 'Shklov': (30.287, 54.213), 'Lubavitch': (30.956, 54.833),
            'Vitebsk': (30.205, 55.19), 'Homel': (30.98, 52.43), 'Niezhin': (31.89, 51.05)},
 'start': '1812-12-27T12:00',
 # (the films's join: alter_rebbe's last trip, the flight of 1812 and the way to Haditch, and his dot there, as alter_rebbe leaves them)
 'carry': {'clip': 'alter_rebbe', 'trip': '1812', 'hold': 0.6, 'fade': 1.2},
 'full_dates': [('1812-12-27T00:00', '1812-12-27T13:00'), ('1813-09-12T12:00', '1813-09-14T12:00'), ('1825-10-09T12:00', '1825-10-12T00:00'),
                ('1825-11-19T12:00', '1825-11-22T00:00'), ('1827-11-27T12:00', '1827-12-01T00:00')],
 # (the months, where the days are not known: Sivan 5573 to its end, no 'Tammuz' or 'July' for a moment as he nears Shklov;
 # in 1827 up to Tes Kislev, with no year between Cheshvan and the full date)
 'month_only': [('1813-06-01T00:00', '1813-06-28T12:00'), ('1827-09-01T00:00', '1827-11-27T12:00')],
 'legs': [
  # 1813: Kremenchug to Lubavitch
  dict(a='Kremenchug', b='Haditch', mode='wagon', trip='1813', dep=T('1813-06-07'), arr=A('1813-06-10')),
  dict(a='Haditch', b='Shklov', mode='wagon', trip='1813', dep=T('1813-06-13'), arr=A('1813-07-01')),
  dict(a='Shklov', b='Lubavitch', mode='wagon', trip='1813', dep=T('1813-09-10'), arr='1813-09-13T12:00'),
  # (only the journeys that matter: the owner, Dec 15, "The only travels that should be shown are necessary ones, like the
  # fleeing of Napoleon or when he dies in Niezhin on the way back from Haditch": the move to Lubavitch in 1813, the arrest of
  # 1825 and the last journey of 1827; the some thirty trips to say maamarim and the journey to the doctors abroad in 1825 out)
  # the arrest: taken to Vitebsk after Sukkos, 28 Tishrei 5586; released on Yud Kislev
  dict(a='Lubavitch', b='Vitebsk', mode='wagon', trip='1825v', dep='1825-10-10T09:00', arr='1825-10-11T16:00'),
  dict(a='Vitebsk', b='Lubavitch', mode='wagon', trip='1825v', dep='1825-11-21T08:00', arr='1825-11-22T16:00'),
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
 # (quicker than the Alter Rebbe's clip)
 'stay': (0.15, 0.08), 'speed': 420, 'cam_speed': 450, 'passes': 8, 'ramp': 0.4, 'run_floor': 0.7, 'tail': 3.0,
 # (the long stays with a caption up: as long as it takes to read it)
 # (the fast captions held or ridden longer, to about 3.3 words a second: the owner, Dec 18, "why do they go by so fast?")
 'spans': [('1812-12-28T12:00', '1813-06-01T00:00', 4.0), ('1813-06-01T00:00', '1813-06-07T08:00', 2.6), ('1813-07-01T16:00', '1813-09-10T08:00', 1.6), ('1813-09-13T12:00', '1813-09-13T13:00', 1.4), ('1813-09-13T13:00', '1813-09-13T17:30', 1.0),
           ('1813-09-14T12:00', '1821-01-01T00:00', 2.4), ('1821-01-01T00:00', '1821-05-01T08:00', 3.4), ('1821-05-01T08:00', '1825-08-30T16:00', 2.4),
           ('1825-08-30T16:00', '1825-09-02T08:00', 8.8), ('1825-11-22T16:00', '1827-07-01T08:00', 2.4),
           ('1825-10-11T16:00', '1825-11-19T12:00', 4.0), ('1827-09-15T16:00', '1827-10-16T08:00', 1.8), ('1827-10-20T16:00', '1827-11-27T12:00', 1.6),
           # (Shklov and Homel on the way to Haditch, passed through without a stop: the owner, Dec 19, "the stops along the way
           #  when he goes to haditch for rush hashana no need to stop the video for them")
           ('1827-07-03T16:00', '1827-07-28T08:00', 0.12), ('1827-08-01T16:00', '1827-09-05T08:00', 0.12)],
 # (24 Teves held while the Alter Rebbe's last trip goes and the Mitteler Rebbe's dot comes in, the date as the clip before left it)
 'holds': [('1812-12-27T12:00', 2.2), ('1813-09-13T13:00', 1.2), ('1825-10-10T09:00', 2.0), ('1825-11-20T12:00', 2.8),
           ('1827-09-15T16:00', 3.0), ('1827-11-28T12:00', 4.6)],
 'captions': [
  dict(text='The Mitteler Rebbe accepts the nesius in Kremenchug', **{'from': '1812-12-28T12:00', 'to': '1813-06-01T00:00'}),
  dict(text='The Mitteler Rebbe leaves Kremenchug for White Russia', **{'from': '1813-06-01T06:00', 'to': '1813-06-07T08:00'}),
  dict(text='The Mitteler Rebbe settles in Lubavitch', **{'from': '1813-09-13T13:00', 'to': '1813-09-13T17:30'}),
  dict(text='The Mitteler Rebbe establishes a Chabad community in Chevron', **{'from': '1821-01-01T00:00', 'to': '1821-05-01T08:00'}),
  dict(text="An informer from Vitebsk sends the government false accusations against the Mitteler Rebbe: that he keeps tzedakah money for himself, and that he helps the Ottoman Empire, Russia's enemy", **{'from': '1825-08-30T16:00', 'to': '1825-09-02T08:00'}),
  dict(text='The Mitteler Rebbe is taken from Lubavitch to Vitebsk, to the governor of the province, and held there under guard while he is questioned', **{'from': '1825-10-10T00:00', 'to': '1825-11-19T12:00'}),
  dict(text='Yud Kislev: the Mitteler Rebbe is released', **{'from': '1825-11-19T18:00', 'to': '1825-11-21T08:00'}),
  # (ours: "Beis Rebbi", in the introduction, p. 38)
  dict(text="The Mitteler Rebbe goes to the Alter Rebbe's ohel in Haditch for Rosh Hashana", **{'from': '1827-09-15T16:00', 'to': '1827-10-16T08:00'}),
  dict(text="Tes Kislev: on the way back, histalkus of the Mitteler Rebbe in Niezhin, on his 54th birthday. He is buried there", **{'from': '1827-11-27T18:00', 'to': '1827-12-01T00:00'}),
 ],
 # (no further out than 1.0, where the map's smaller towns are named: the towns named on the picture as the Alter Rebbe's clip
 # ends are named on into this one, and a name may not go while it is on the picture; so the camera goes along with him on the
 # journey of 1813, Kremenchug to Lubavitch in one move from when he sets out, after the caption that says so, rather than
 # pulling back over the whole of it; the Vitebsk view from the informer's caption on; in 1827 two views, Lubavitch to Homel,
 # then Homel to Haditch and Niezhin, the second move done as he comes to Haditch, before its caption)
 'views': {'end': (33.0, 49.3, 37.4, 51.7), 'kremen': (31.6, 48.52, 35.6, 50.92),
           'lub': (29.4, 54.5, 31.8, 55.7, 2.0),
           'vitebsk': (29.4, 54.34, 31.8, 55.54, 2.2), 'l1': (29.6, 51.68, 33.0, 54.88), 'l2': (30.6, 50.2, 34.4, 53.0)},
 # (l1 a little south of where it was, 51.8 to 55.0: there RUSSIAN EMPIRE, now shown over the close views of Lubavitch, stood
 #  half over the top edge for two seconds as the camera settled in 1827, and so was left off for all its time on the picture.
 #  Now it goes out over the top while the camera is still moving)
 'camera': [('1812-12-27T12:00', 'end'), ('1813-01-20T00:00', 'kremen'), ('1813-06-07T08:00', 'lub', 0.0),
            ('1825-08-31T00:00', 'vitebsk'), ('1827-06-15T00:00', 'l1'), ('1827-09-15T16:00', 'l2', 1.0)],
 # (a name stands cut off at an edge for at most a third of a second before the page leaves it off: Homel, just under the
 # bottom of the home view, showed the tops of its letters for just over half a second as the camera slowed)
 'cut_min': 20,
 # (in the home view his dot may go lower, to 0.88 of the picture, no caption up then: Bobruisk and Rogatchov stand just
 # under the usual 0.79, and the camera dipped some 90 px for each trip there, bringing Homel's name up into the picture)
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 3.0, 'fit': (0.8, 0.78),
 'country_middle': False,
 # (the sides the Alter Rebbe's clip has them on as it ends: Haditch above to the left (off the road of 1813, east-west through
 # it), Niezhin, Homel and Bratslav right; Haditch changes sides once off the picture, in 1814, so the line of 1827 from Homel
 # comes in clear of its name; Niezhin right all along, off the line of 1827 that runs north and south through it (on the
 # left, from 1814 until Dec 15, its name stood against the line). Vitebsk above to the left)
 'sides': {'Haditch': [('1812-12-27T00:00', 3), ('1814-01-01T00:00', 0)], 'Niezhin': 0,
           # (Homel right: the road runs north and south through it; named as the Alter Rebbe's clip leaves it, then, from when
           # it is off the picture in 1813, no name until his first trip there, 1823: just under the home view, it peeked in
           # each time the camera moved, and its name would only stand cut off there)
          'Homel': [('1812-12-27T00:00', 0), ('1813-08-05T00:00', -1), ('1826-06-01T00:00', 0)], 'Breslov': 0, 'Vitebsk': 3,
          # (Kremenchug to the left: the road of 1813 leaves it to the north-east, through a name on the right)
          'Kremenchug': 1},
 # (as on alter_rebbe's last picture: RUSSIAN EMPIRE north of Moskva, off this clip's views, until the journey west of 1825, when it
 # comes over Lithuania; the T'chum's name in the middle of its part on the picture)
 # (Lutzk: on this clip only at the bottom left corner of l1, in 1827, half under the edge as the camera stands there)
 'towns_hide': ['Lutzk'],
 'labels_hide': ['RUSSIAN EMPIRE'],
 # (Dec 19: in the middle of the part of the empire on each picture, moved only while both spots are off it: east of the
 #  Dnieper by Zolotonosha (clear of the road to Haditch) while the camera is at Kremenchug; east of Velizh, toward Bely, on the pictures of Lubavitch and
 #  Vitebsk (going out at the top as the camera turns south, just before the next comes in at the bottom); west of Kiev, below the
 #  T'chum's name and clear of the road, for the last trip, to Haditch and Niezhin. Before, it stood off every picture of this piece)
 'labels_add': [('RUSSIAN EMPIRE', 32.067, 49.887, '1812-12-27T00:00', [], '1813-06-19T15:00'),
                # (each one's second of coming in or going out while it is off the picture)
                ('RUSSIAN EMPIRE', 33.799, 55.321, '1813-06-19T21:00', [], '1827-09-07T15:40'),
                ('RUSSIAN EMPIRE', 30.332, 50.277, '1827-07-31T15:00'),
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
 'importance': ['Lubavitch', 'Haditch', 'Niezhin', 'Kremenchug', 'Shklov', 'Vitebsk', 'Liozna'],
 # (the sizes, as in alter_rebbe: bold for Haditch, the Alter Rebbe's ohel; Kremenchug the regular size, as alter_rebbe ends with it
 #  (in the middle size it came in larger at the join, Dec 15); the middle size for Liozna and
 #  Liadi, the capitals before, Vitebsk, where he is held and questioned in 1825-26, and Lubavitch before it is the capital; the
 #  regular size for the towns he goes to say maamarim, the towns of the trip to the doctors, and Niezhin, where he passes away)
 'tiers': {'Lubavitch': 'mid', 'Liozna': 'mid', 'Vitebsk': 'mid', 'Liadi': 'mid', 'Moscow': 'mid'},
 'small': ['Niezhin', 'Homel', 'Shklov', 'Kremenchug'],
}
