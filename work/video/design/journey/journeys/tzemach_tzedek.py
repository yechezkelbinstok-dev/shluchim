# The Tzemach Tzedek, 1827-1866: the film's third piece, one continuous shot on the w1813 map, as the Mitteler Rebbe's.
# It opens on mitteler_rebbe's last picture, Tes Kislev 5588 at Niezhin: the Mitteler Rebbe's last journey and his grey dot
# there go as a trip's line goes ('carry'), and the Tzemach Tzedek's dot comes in at Lubavitch, where he lives.
# Only the journeys that matter (the owner, Dec 15, of the Mitteler Rebbe: "The only travels that should be shown are
# necessary ones"): the journey of 1843 to Peterburg, to the government's asifas harabbonim, and home.
# Captions: the approved timeline (data/history-lives.json, entries 29-33), word for word, the asifa's four steps among them.
# Places and days:
#   3 Sivan 5589 (4 June 1829): he accepts the nesius (the approved timeline, from Chabadpedia).
#   2 Iyar 5594 (11 May 1834): the Rebbe Maharash born in Lubavitch.
#   1843: called to the asifa; leaves Lubavitch after Shavuos 5603 (the approved timeline: Chabadpedia), first to his mother's
#   kever in Liozna (chabad.org, "The 1843 Battle Over Jewish Education": "Before traveling to St Petersburg, the Tzemach
#   Tzedek stopped at the grave of his mother"). The day he left and the way there are not known: the date shows only the
#   month, and the way is the shortest on the 1820s roads by Liozna. Home: leaves Peterburg Tuesday 26 Av 5603 (22 Aug 1843),
#   "after a brief stop in the city of Pskov" (chabad.org; jewish-history.com: "lodged in Pskov"), home in Lubavitch Thursday
#   5 Elul (31 Aug). The two weekdays fall on those days, so the days are new style. His days at Pskov are not known: here he
#   comes there before Shabbos, 30 Av, and goes on on Sunday, 1 Elul.
#   20 Cheshvan 5621 (5 Nov 1860): the Rebbe Rashab born in Lubavitch.
#   13 Nissan 5626 (29 March 1866): histalkus in Lubavitch, where he is buried.
# Not known, so worked out (the date then shows only the year, or the month): the day he left for Peterburg and the day he
# came there, his days at Pskov, the hours of every leg, the roads (see 'networks').
# Inputs to build first (in the work folder): as mitteler_rebbe, and mitteler_rebbe built, with
# CLIP=mitteler_rebbe node lastnames.js (out/mitteler_rebbe_clip.json and _lastnames.json, for 'carry').
LIOZNA, VITEBSK = (30.797, 55.024), (30.205, 55.19)

JOURNEY = {
 'canvas': 'w1813', 'north_up': True, 'sharp': 1.25, 'simplify': 0.4, 'smooth': 2,
 # (the camera kept to the map's height when this piece was made: w1813 grew 400 px south later, extend_south.py)
 'clamp_h': 2656,
 # (the Kingdom of Poland, 1815 to the Germans' coming in 1915: Russia's, the Tsar its king, but its own kingdom with its own
 #  laws, outside the T'chum; in Russia's colour a shade lighter, with its own border and name (the owner, Dec 16))
 'own': [('1815-06-09', 'Duchy of Warsaw', 'Russian Empire', 'Kingdom of Poland', None)],
 'tint': {'Russian Empire': '#b9d2ac', 'Kingdom of Poland': '#d3e3c6', 'Polish-Lithuanian Commonwealth': '#f1d0c2', 'Duchy of Warsaw': '#f1d0c2', 'Austria': '#efe0b4',
          'Kingdom of Prussia': '#c9d7ec', 'Duchy of Courland': '#e4e4d2', 'Kingdom of Sweden': '#e6dcef', 'Principality of Moldavia': '#e2d4ea',
          'Ottoman Empire': '#dccbe8', 'Crimean Khanate': '#e6d8c4',
          'Kingdom of Saxony': '#e6dcef', 'Kingdom of Bavaria': '#f1d0c2', 'Free City of Krakow': '#e4e4d2'},
 # The roads: as in mitteler_rebbe, the 1820s atlas of the Russian Empire (GARE), the shortest way on them; where it has none
 # (Lubavitch to Liozna and on to Vitebsk) the stand-ins of roads_extra/make_standin_roads.py.
 'networks': {'wagon': [('../roads/gare_main.geojson', 1.0), ('../roads/gare_prov.geojson', 1.05), ('../roads/gare_dist.geojson', 1.1),
                        ('../roads/gare_carr.geojson', 1.3),
                        ('roads_extra/lubavitch_liozna.geojson', 1.0), ('roads_extra/vitebsk_liozna.geojson', 1.0)]},
 'box': (22, 50, 40, 61), 'road_max': 1.45,
 # (the atlas's roads join in Vitebsk and Liozna, which he passes: journey.py 'hubs')
 'hubs': [VITEBSK, LIOZNA],
 'places': {'Lubavitch': (30.956, 54.833), 'Peterburg': (30.315, 59.939), 'Pskov': (28.335, 57.814),
            'Niezhin': (31.89, 51.05),
            'Haditch': (33.99, 50.37)},
 # (Haditch, the Alter Rebbe's ohel, bold with its dot on mitteler_rebbe's last picture, and no town of the w1813 map's: named here
 # from the start, until it slides off as the camera goes north)
 'named': ['Haditch'],
 'start': '1827-11-28T12:00',
 # (the film's join: mitteler_rebbe's last trip, the journey of 1827, and his dot at Niezhin, as mitteler_rebbe leaves them)
 'carry': {'clip': 'mitteler_rebbe', 'trip': '1827', 'hold': 0.6, 'fade': 1.2},
 'full_dates': [('1827-11-27T12:00', '1827-11-28T13:00'), ('1829-06-03T23:00', '1829-06-04T19:00'), ('1834-05-10T23:00', '1834-05-11T19:00'),
                ('1843-08-21T23:00', '1843-08-22T18:00'), ('1843-08-30T23:00', '1843-08-31T19:00'),
                ('1860-11-04T23:00', '1860-11-05T16:00'), ('1866-03-28T23:00', '1866-03-30T00:00')],
 # (the months, where the days are not known: from the call to the asifa to his coming home, but for the day he leaves
 # Peterburg; and Elul 5603, as the government gives in)
 'month_only': [('1843-05-31T00:00', '1843-08-21T23:00'), ('1843-08-22T18:00', '1843-08-30T23:00'), ('1843-08-31T19:00', '1843-10-01T00:00')],
 'legs': [
  # 1843: to the asifa in Peterburg, by his mother's kever in Liozna, and home by Pskov
  # (by Liozna and Vitebsk, as points on the way, not stops: the stand-in road from Liozna ends in Vitebsk, and the atlas's
  # roads begin some km out of it, so only a route that goes into Vitebsk joins the two; without it the way to Peterburg went
  # south from Liozna to Orsha and up to Vitebsk, and the way home round by Orsha)
  # (the caption that calls him there starts as he sets out (the owner, Dec 16, "shouldn't the start of it be as he's going to
  # peterburg?"), and the way there at the plain pace, the caption running on after he is there: the owner, Dec 19, "the route
  # there takes too long ... part of the caption can just play once he's there ... Should be normal speed")
  dict(a='Lubavitch', b='Peterburg', mode='wagon', trip='1843a', via=[LIOZNA, VITEBSK], dep='1843-06-06T08:00', arr='1843-06-15T16:00'),
  dict(a='Peterburg', b='Pskov', mode='wagon', trip='1843b', dep='1843-08-22T08:00', arr='1843-08-25T14:00'),
  dict(a='Pskov', b='Lubavitch', mode='wagon', trip='1843b', via=[VITEBSK, LIOZNA], dep='1843-08-27T08:00', arr='1843-08-31T16:00'),
 ],
 # (on to the histalkus, Yud-Gimmel Nissan)
 'end': '1866-03-29T12:00',
 'route_fade': (0.6, 0.8),
 # (the last journey's line goes too, as every other: it is 1843, and the clip goes on to 1866)
 'fade_last': True,
 'heb_sunset': True,
 'stay': (0.15, 0.08), 'speed': 420, 'cam_speed': 450, 'passes': 8, 'ramp': 0.4, 'run_floor': 0.7, 'tail': 3.0,
 # (the long stretches between the captions, and the captions themselves: as long as it takes to read them)
 'spans': [('1827-11-28T12:00', '1829-06-04T06:00', 5.4), ('1829-06-04T06:00', '1829-06-04T18:00', 1.0),
           ('1829-06-04T18:00', '1834-05-11T06:00', 2.6), ('1834-05-11T06:00', '1834-05-11T18:00', 1.0),
           ('1834-05-11T18:00', '1843-06-01T00:00', 3.0), ('1843-06-01T00:00', '1843-06-06T08:00', 2.4),
           ('1843-06-15T16:00', '1843-06-20T00:00', 7.9), ('1843-06-20T00:00', '1843-07-25T00:00', 10.0),
           ('1843-07-25T00:00', '1843-08-20T00:00', 10.0), ('1843-08-20T00:00', '1843-08-22T08:00', 1.0),
           ('1843-08-31T16:00', '1843-09-25T00:00', 3.0),
           ('1843-09-25T00:00', '1860-11-05T06:00', 3.6), ('1860-11-05T06:00', '1860-11-05T15:00', 1.0),
           ('1860-11-05T15:00', '1866-03-29T06:00', 2.6)],
 # (Tes Kislev held while the Mitteler Rebbe's last journey goes and the Tzemach Tzedek's dot comes in; then each caption's day)
 # (the fast captions held or ridden longer, to about 3.3 words a second: the owner, Dec 18, "why do they go by so fast?")
 'holds': [('1827-11-28T12:00', 2.2), ('1829-06-04T12:00', 3.0), ('1834-05-11T12:00', 3.2), ('1843-08-22T08:00', 1.2),
           ('1843-08-31T16:00', 1.2), ('1860-11-05T10:00', 3.2), ('1866-03-29T12:00', 4.6)],
 'captions': [
  dict(text='After a year and a half of refusing, the Tzemach Tzedek accepts the nesius', **{'from': '1829-06-04T06:00', 'to': '1829-06-04T18:00'}),
  dict(text='The Rebbe Maharash is born in Lubavitch, the seventh son of the Tzemach Tzedek', **{'from': '1834-05-11T06:00', 'to': '1834-05-11T18:00'}),
  dict(text='The government calls the Tzemach Tzedek to the asifas harabbonim in Peterburg. Pushed by the Maskilim, it wants the rabbonim to sign its "tikkunim": secular studies for Jewish children, and a ban on learning Chassidus', **{'from': '1843-06-06T08:00', 'to': '1843-06-20T00:00'}),
  dict(text='For the three months of the asifa he refuses to sign. He is put under house arrest 22 times, each time held a few days and let go, and the asifa goes on', **{'from': '1843-06-20T00:00', 'to': '1843-07-25T00:00'}),
  # (the answer to the minister left out: the owner, Dec 16, "that's ridiculous take that out unnecessary"; and the gezeiros
  # dropped at the end of the asifa, in Peterburg, before he leaves on 26 Av: the owner, Dec 16, "When the gezeira is dropped
  # shouldn't that be still in Peterburg". The asifa ran from May to August 1843 (chabad.org, "The 1843 Battle Over Jewish
  # Education"); the day of its outcome is not given)
  dict(text='Yidden across Russia fast and daven for him, and in the end the government gives in. The ban on Chassidus is dropped, and the decree forcing secular studies on Jewish children is cancelled', **{'from': '1843-07-25T00:00', 'to': '1843-08-20T00:00'}),
  dict(text='The Rebbe Rashab is born in Lubavitch to the Rebbe Maharash and Rebbetzin Rivkah', **{'from': '1860-11-05T06:00', 'to': '1860-11-05T15:00'}),
  dict(text='Yud-Gimmel Nissan: histalkus of the Tzemach Tzedek in Lubavitch, where he is buried', **{'from': '1866-03-29T06:00', 'to': '1866-03-30T00:00'}),
 ],
 # (the camera: from mitteler_rebbe's last picture to Lubavitch in the year and a half before the first caption; out to the
 # way to Peterburg before he sets out, so it holds still under the caption that calls him there as he goes; in on Peterburg
 # once he is there, before its captions; out again as he leaves, and in on Lubavitch as he comes home)
 'views': {'end': (30.6, 50.2, 34.4, 53.0), 'lub': (29.4, 54.5, 31.8, 55.7, 2.0),
           # ('way' from 53.0 to 60.6 N: the caption that calls him there, three lines, is on as he goes, so Lubavitch stays above it
           # and Peterburg far enough from the top that the camera does not drift up under the caption as he comes)
           'way': (27.8, 53.0, 32.4, 60.6), 'pbclose': (29.4, 59.3, 31.3, 60.5, 2.0)},
 'camera': [('1827-11-28T12:00', 'end'), ('1828-02-01T00:00', 'lub'),
            ('1843-06-06T08:00', 'way', 1.0), ('1843-06-15T16:00', 'pbclose', 0.0),
            ('1843-08-22T08:00', 'way', 0.0), ('1843-08-31T16:00', 'lub', 0.0)],
 # (his dot may stand off the picture at first: at the join the picture is mitteler_rebbe's last, at Niezhin, and his dot is
 # in Lubavitch, far north of it; held to the usual box, the camera lurched north and back as the line went, Dec 15)
 'safe_at': [('1827-11-28T00:00', '1828-08-01T00:00', (-3, -3, 4, 4))],
 'cut_min': 20,
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 3.0, 'fit': (0.8, 0.78),
 'country_middle': False,
 # (the sides mitteler_rebbe has them on as it ends, carried; Niezhin right, as there)
 'sides': {'Niezhin': 0, 'Haditch': 0},
 # (as on mitteler_rebbe's last picture: RUSSIAN EMPIRE at one spot north of Moskva; the T'chum's name in the middle of its part
 # on the picture)
 # (Stockholm, cut off at the picture's edge and under the date as the camera opens out for the way to Peterburg: left off)
 # (Minsk, no place of his: it stood on the last picture at the bottom left, and came over into maharash, whose captions run
 #  over it; it would have had to fade there)
 'towns_hide': ['Stockholm', 'Minsk'],
 'labels_hide': ['RUSSIAN EMPIRE'],
 # (RUSSIAN EMPIRE east of Lubavitch, toward Smolensk, at the top right of the close picture of Lubavitch that runs from the
 #  Tzemach Tzedek's last years through maharash to rashab's first: the owner, Dec 18, "why do I never see the words Russian
 #  Empire, like, ever?" Where it stood, past Moscow's way, it was never on these pictures. A little east of where it first
#  went, so the 1843 road to Peterburg passes west of it, not through its first letters)
 # (Dec 19: from the first picture, where mitteler_rebbe leaves it, west of Kiev, until the camera has left it; then this spot,
 #  each coming in and going out off the picture)
 'labels_add': [('RUSSIAN EMPIRE', 30.332, 50.277, '1827-11-28T00:00', [], '1827-12-09T09:00'),
                ('RUSSIAN EMPIRE', 33.55, 55.83, '1827-12-11T21:00'),
                ('T’CHUM HAMOSHAV', 30.1, 51.2, '1827-11-28T00:00'),
                # (the Kingdom of Poland's name in the part of it on the picture, north-west of Warsaw)
                ('KINGDOM OF\nPOLAND', 20.4, 52.85, '1827-11-28T00:00')],
 'pale': 'out/w1813_pale.json', 'labels_style': {'T’CHUM HAMOSHAV': 'pale'},
 'pale_fixed': True,
 'key': ['Lubavitch', 'Haditch'],
 # (the Chabad capital, drawn biggest: Lubavitch, as at the end of mitteler_rebbe)
 'hq': [('1827-11-28T00:00', 'Lubavitch')],
 'importance': ['Lubavitch', 'Peterburg', 'Pskov', 'Haditch', 'Niezhin'],
 # (the sizes as in mitteler_rebbe; Peterburg the middle size, as in alter_rebbe)
 'tiers': {'Lubavitch': 'mid', 'Liozna': 'mid', 'Vitebsk': 'mid', 'Liadi': 'mid', 'Moscow': 'mid', 'Kremenchug': 'mid', 'Peterburg': 'mid'},
 # (Pskov, a short stop on the way home, small too: the owner, Dec 16, "The fuck is pskov and why is it marked big???")
 'small': ['Niezhin', 'Homel', 'Shklov', 'Pskov'],
}
