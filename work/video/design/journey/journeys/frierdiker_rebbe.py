# The Frierdiker Rebbe in Russia, 1920-1929: the film's sixth piece, one continuous shot on the w1813 map, as the pieces before.
# It opens on rashab's last picture, Beis Nissan 5680 in Rostov ('carry'), and ends in Riga on 22 Tammuz 5689 (30 Jul 1929),
# the day he sets out for Eretz Yisroel (rr1930 starts there).
# Only the journeys that matter (the owner, Dec 15: "The only travels that should be shown are necessary ones"): the move to
# Leningrad (1924), the exile to Kostroma and the way home (1927), and the way out of Russia to Riga (1927). Not shown: his
# trips inside Russia (Moskva, Malachovka, the visit to the ohel in Rostov before Rosh Hashana 5688) and from Riga (Berlin, the
# spas, and Warsaw for the Rebbe's wedding in 1928: the owner, Dec 18, "There is no need to show the Friedrich Rebbe going to
# Warsaw for the wedding"): his dot stays where he lives.
# The Rebbe's own moves, with his own dot and line ('others'; the owner, Dec 18: "you should show them moving to Berlin ... You
# know you should show the Rebbe as well as the Friedrich Rebbe"): Leningrad to Riga, five days after the Frierdiker Rebbe, and
# with the Rebbetzin from Riga to Berlin. His trips (Malachovka, Berlin to study in 1928, Warsaw for the wedding) are not shown.
# Captions: the approved timeline (data/history-lives.json, entries 45-51), word for word, with the steps of 47 and 48.
# Borders: the map's own until the end of 1922, then CShapes' 1929 (dated_1920s.py: on 30 Dec 1922, with the camera close on
# Rostov, where no line moves). Names of countries are this clip's (labels_add); the map's old names are all hidden.
# Days and how he travelled (data/veyadata: routes arrest1927, exit, wedding; residences res03-res05; events e032, e1105):
#   8 Nissan 5680 (27 Mar 1920), the last day of the shiva: his first maamar as Rebbe.
#   Sivan 5684 (June 1924): Rostov to Leningrad, about a week before Shavuos (the family two weeks later). Only the month is
#     shown. The line is not recorded: drawn by the main line of the day, by Kharkov, Kursk, Orel and Tula to Moskva, and the
#     Nikolaev railway to Leningrad. The days on the way (3-5 June) are ours.
#   15 Sivan 5687 (15 Jun 1927): arrested at home and taken to Spalerka, in Leningrad. 20 Sivan: the death sentence changed.
#   Sunday 3 Tammuz (3 Jul): out of Spalerka at 2; the train for Kostroma at 7:30 in the evening, about 24 hours (he: "the next
#     day, Monday 4 Tammuz"). The line is not recorded: drawn by Bologoye, Rybinsk and Yaroslavl, the shortest of the day.
#   Tuesday 12 Tammuz: told he is free; Wednesday 13 Tammuz, at 12:30, the certificate.
#   Thursday 14 Tammuz in the morning, the train from Kostroma; home in Leningrad Friday 15 Tammuz (hours ours).
#   Thursday 24 Tishrei 5688 (20 Oct 1927): the train from Leningrad, by Pskov and Ostrov, over the border that night (Ritupe, the
#     Latvian border station); in Riga Friday 25 Tishrei. On from Ritupe by Rezekne and Krustpils (the line of the day; inferred).
#     The hours are ours.
#   The Rebbe (veyadata route ramam): in Leningrad from 1925 (zichron livnei yisroel, weak) to the autumn of 1927; on Tuesday 29
#     Tishrei 5688 (25 Oct 1927) he telegraphs that he leaves that morning, by Pskov, Ostrov (the passport: over the border on
#     the 25th) and Ritupe, to Riga (the hours ours). His dot comes onto the map under the Frierdiker Rebbe's as that one comes
#     home to Leningrad from Kostroma (15 Jul 1927), so nothing of it comes in on the picture.
#   The wedding, Tuesday 14 Kislev 5689 (27 Nov 1928), in Warsaw: a caption only.
#   Monday 10 Shevat 5689 (21 Jan 1929): the Rebbe and Rebbetzin move by train from Riga to Berlin. The line is not recorded:
#     drawn by the main line of the day, by Mitau, Shavli and Tilsit to Königsberg and on by the Ostbahn, through the Corridor,
#     to Berlin (inferred; the hours ours).
# Inputs to build first (in the work folder): rashab built, with CLIP=rashab node lastnames.js; out/w1813.json with the 1920s
# borders (python3 -I dated_1920s.py w1813, after dated_clio.py).
RAIL = {'rail': [('../ne_roads/rail_ru.geojson', 1.0), ('../ne_roads/rail_eu.geojson', 1.0), ('../ne_roads/rail_n.geojson', 1.0)]}
JOURNEY = {
 'canvas': 'w1813', 'north_up': True, 'sharp': 1.25, 'simplify': 0.4, 'smooth': 2,
 # (the colours of the pieces before, and for the new countries those of the 1929 maps, il1929common's)
 # (the German states in Germany's colour (Prussia's on this map) and the Italian ones in Italy's: one country each in these
 #  years; journey.py auto_tint gives every other country a colour of its own, no two neighbours alike (the owner, Dec 19))
 'tint_same': {'Kingdom of Prussia': ['Anhalt-Bernberg', 'Anhalt-Dessau', 'Baden', 'Bremen', 'Brunswick', 'Frankfurt', 'Hesse-Darmstadt', 'Hesse-Homburg', 'Hesse-Kassel', 'Hohenzollern-Hechingen', 'Hohenzollern-Sigmaringen', 'Holy Roman Empire Minor States', 'Kingdom of Bavaria', 'Kingdom of Hanover', 'Kingdom of Saxony', 'Kingdom of Württemberg', 'Lippe-Detmold', 'Mecklenburg-Schwerin', 'Mecklenburg-Strelitz', 'Nassau', 'Oldenburg', 'Reuss', 'Saxe-Coburg-Saalfeld', 'Saxe-Gotha-Altenberg', 'Saxe-Hildburgchausen', 'Saxe-Meiningen', 'Saxe-Weimar', 'Schaumburg Lippe', 'Waldeck'],
               'Kingdom of Italy': ['Kingdom of Sardinia', 'Kingdom of Naples', 'Papal States', 'Parma', 'Modena', 'Lucca', 'Massa', 'Republic of Genoa', 'Republic of Venice']},
 'tint': {'Russian Empire': '#b9d2ac', 'Polish-Lithuanian Commonwealth': '#f1d0c2', 'Duchy of Warsaw': '#f1d0c2', 'Austria': '#efe0b4',
          'Kingdom of Prussia': '#c9d7ec', 'Duchy of Courland': '#e4e4d2', 'Kingdom of Sweden': '#d3e0ef', 'Principality of Moldavia': '#e2d4ea',
          'Ottoman Empire': '#dccbe8', 'Crimean Khanate': '#e6d8c4', 'Kingdom of Saxony': '#e6dcef', 'Kingdom of Bavaria': '#f1d0c2',
          'Free City of Krakow': '#e4e4d2',
          'Second Polish Republic': '#f1d0c2', 'Free City of Danzig': '#c9d7ec', 'Republic of Lithuania': '#e8dcc0', 'Republic of Latvia': '#d8e2c8',
          'Estonia': '#e6d8c4', 'Republic of Finland': '#e4e4d2', 'Czechoslovakia': '#e2d4ea', 'Kingdom of Hungary': '#e6d8c4',
          'Kingdom of Romania': '#e6dcef', 'Kingdom of Yugoslavia': '#efd9cf', 'Kingdom of Bulgaria': '#f0d6c0', 'Kingdom of Italy': '#d6e4d0',
          'Kingdom of Norway': '#e6dcef', 'Denmark': '#efd9cf', 'Kingdom of Belgium': '#e4e4d2', 'Netherlands': '#e4e4d2', 'Luxembourg': '#e4e4d2',
          'United Kingdom': '#dfe6d4'},
 'networks': RAIL, 'box': (18, 44, 46, 61),
 'places': {'Rostov': (39.72, 47.23), 'Kharkov': (36.23, 49.99), 'Kursk': (36.19, 51.73), 'Orel': (36.07, 52.97), 'Tula': (37.62, 54.19),
            'Moscow': (37.62, 55.75), 'Tver': (35.9, 56.86), 'Bologoye': (34.05, 57.88), 'Leningrad': (30.315, 59.939),
            'Rybinsk': (38.83, 58.05), 'Yaroslavl': (39.89, 57.63), 'Kostroma': (40.926, 57.768),
            'Pskov': (28.33, 57.82), 'Ostrov': (28.354, 57.344), 'Ritupe': (28.072, 57.154), 'Rezekne': (27.333, 56.51), 'Krustpils': (25.86, 56.51),
            'Riga': (24.11, 56.95)},
 'towns_add': [('Yekaterinoslav', 35.04, 48.46, 1)],
 'unlabelled': ['Kharkov', 'Kursk', 'Orel', 'Tula', 'Moscow', 'Tver', 'Bologoye', 'Rybinsk', 'Yaroslavl', 'Pskov', 'Ostrov', 'Ritupe', 'Rezekne',
                'Krustpils'],
 'through': ['Kharkov', 'Moscow'],
 'rename': {'Petersburg': 'Leningrad'},
 'start': '1920-03-21T12:00',
 # (the film's join: rashab's last picture, close on Rostov)
 'carry': {'clip': 'rashab', 'hold': 0.6, 'fade': 1.2},
 'full_dates': [('1920-03-20T23:00', '1920-03-28T19:00'), ('1927-06-14T23:00', '1927-07-16T00:00'), ('1927-10-19T23:00', '1927-10-22T00:00'),
                ('1928-11-24T23:00', '1928-12-01T00:00'), ('1929-01-20T23:00', '1929-01-22T00:00'), ('1929-07-29T23:00', '1929-07-31T00:00')],
 # (the month only for the move of 1924, its day not known: from 1 Sivan, the month the timeline gives)
 'month_only': [('1924-06-03T00:00', '1924-06-20T00:00')],
 'legs': [
  # (by Taganrog and the Donets line to Kharkov, as the Kursk-Kharkov-Azov railway ran; the hours on the way are ours)
  dict(a='Rostov', b='Kharkov', trip='1924', mode='rail', dep='1924-06-03T12:00', arr='1924-06-04T02:00'),
  dict(a='Kharkov', b='Moscow', trip='1924', mode='rail', via=['Kursk', 'Orel', 'Tula'], dep='1924-06-04T02:00', arr='1924-06-04T18:00'),
  dict(a='Moscow', b='Leningrad', trip='1924', mode='rail', via=['Tver', 'Bologoye'], dep='1924-06-04T20:00', arr='1924-06-05T10:00'),
  # (on his way as the Gimmel Tammuz caption comes up, the caption running on after he is there: the owner, Dec 19, "do it
  #  instead like the journey to kostroma AS HE FUCKING MOVES TO THERE don't wait till after the caption is there for a bit")
  dict(a='Leningrad', b='Kostroma', mode='rail', via=['Bologoye', 'Rybinsk', 'Yaroslavl'], dep='1927-07-03T19:30', arr='1927-07-04T21:00', ride=3.0, ease=True),
  dict(a='Kostroma', b='Leningrad', mode='rail', via=['Yaroslavl', 'Rybinsk', 'Bologoye'], dep='1927-07-14T08:00', arr='1927-07-15T09:00', ride=4.5, ease=True),
  # (on his way half a second after the expulsion caption comes up: the owner, Dec 19, "start the journey a bit after the
  #  caption appears rather than waiting so long")
  dict(a='Leningrad', b='Riga', mode='rail', via=['Pskov', 'Ostrov', 'Ritupe', 'Rezekne', 'Krustpils'], dep='1927-10-20T15:00', arr='1927-10-21T10:00', ride=3.0, ease=True),
 ],
 # (the Rebbe's own way, so he does not just appear (the owner, Dec 19, "there's like no fucking proper movement of the Rebbe
 #  like he just appears in Warsaw... Where was he till then? Where in Ukraine ... did he come from?"). Chabad.org's timeline of
 #  the Rebbe: in Yekaterinoslav, where his father is Rav, until after Sukkos 5688; then with his mother to Kursk and on to
 #  Leningrad; to Riga five days after the Frierdiker Rebbe (veyadata); to Berlin to study before Pesach 1928; the wedding in
 #  Warsaw, 14 Kislev 5689; with the Rebbetzin from Riga to Berlin, 10 Shevat 5689. The days of the Berlin trip of 1928, of the
 #  trip to Warsaw and of the way back to Riga are not recorded (ours: mid-March, the week before the wedding, mid-December)
 'others': [dict(places={'Yekaterinoslav': (35.04, 48.46), 'Kharkov': (36.23, 49.99), 'Kursk': (36.19, 51.73), 'Orel': (36.07, 52.97),
                         'Tula': (37.62, 54.19), 'Moscow': (37.62, 55.75), 'Tver': (35.9, 56.86), 'Bologoye': (34.05, 57.88), 'Leningrad': (30.315, 59.939),
                         'Pskov': (28.33, 57.82), 'Ostrov': (28.354, 57.344), 'Ritupe': (28.072, 57.154), 'Rezekne': (27.333, 56.51),
                         'Krustpils': (25.86, 56.51), 'Riga': (24.11, 56.95)},
                 legs=[dict(a='Yekaterinoslav', b='Leningrad', mode='rail', via=['Kharkov', 'Kursk', 'Orel', 'Tula', 'Moscow', 'Tver', 'Bologoye'],
                            dep='1927-10-19T10:00', arr='1927-10-21T08:00'),
                       # (on the Frierdiker Rebbe's line to Riga: his dot along it, no second line over it)
                       dict(a='Leningrad', b='Riga', mode='rail', via=['Pskov', 'Ostrov', 'Ritupe', 'Rezekne', 'Krustpils'], dep='1927-10-25T08:00', arr='1927-10-26T03:00')],
                 # (the line of his ride to Riga drawn as he goes, and gone with the rest once he is there)
                 line_until='1927-10-26T12:00', **{'from': '1920-03-21T00:00', 'until': '1928-03-14T00:00'}),
            dict(places={'Riga': (24.11, 56.95), 'Mitau': (23.72, 56.65), 'Shavli': (23.316, 55.934), 'Tauroggen': (22.29, 55.25), 'Tilsit': (21.88, 55.08),
                         'Konigsberg': (20.51, 54.71), 'Elbing': (19.40, 54.16), 'Marienburg': (19.03, 54.04), 'Dirschau': (18.78, 54.09),
                         'Konitz': (17.56, 53.70), 'Schneidemuhl': (16.74, 53.15), 'Kustrin': (14.63, 52.59), 'Berlin': (13.405, 52.52),
                         'Posen': (16.93, 52.41), 'Warsaw': (21.01, 52.23), 'Vilna': (25.28, 54.69), 'Dvinsk': (26.53, 55.87)},
                 legs=[dict(a='Riga', b='Berlin', mode='rail', via=['Mitau', 'Shavli', 'Tauroggen', 'Tilsit', 'Konigsberg', 'Elbing', 'Marienburg',
                                                                    'Dirschau', 'Konitz', 'Schneidemuhl', 'Kustrin'], dep='1928-03-14T12:00', arr='1928-03-15T08:00'),
                       dict(a='Berlin', b='Warsaw', mode='rail', via=['Kustrin', 'Posen'], dep='1928-11-23T08:00', arr='1928-11-23T20:00'),
                       dict(a='Warsaw', b='Riga', mode='rail', via=['Vilna', 'Dvinsk'], dep='1928-12-12T08:00', arr='1928-12-13T08:00'),
                       dict(a='Riga', b='Berlin', mode='rail', via=['Mitau', 'Shavli', 'Tauroggen', 'Tilsit', 'Konigsberg', 'Elbing', 'Marienburg',
                                                                    'Dirschau', 'Konitz', 'Schneidemuhl', 'Kustrin'], dep='1929-01-21T12:00', arr='1929-01-22T08:00')],
                 line_until='1929-03-01T00:00', **{'from': '1928-03-14T00:00'})],
 'end': '1929-07-30T06:00',
 'route_fade': (0.6, 0.8), 'fade_last': True,
 'heb_sunset': True,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.0,
 'spans': [('1920-03-21T12:00', '1920-03-27T06:00', 1.4), ('1920-03-27T06:00', '1920-03-27T18:00', 8.0),
           ('1920-03-27T18:00', '1923-01-02T00:00', 1.0), ('1923-01-02T00:00', '1924-06-03T12:00', 3.6),
           ('1924-06-05T10:00', '1924-06-06T00:00', 0.6), ('1924-06-06T00:00', '1927-06-15T00:00', 3.0),
           # (the captions at about three words a second, as in the pieces before: the owner, Dec 18, "Why do they go by so fast?")
           ('1927-06-15T00:00', '1927-06-15T12:00', 10.0), ('1927-06-15T12:00', '1927-06-16T00:00', 6.3),
           ('1927-06-16T00:00', '1927-06-20T06:00', 0.6), ('1927-06-20T06:00', '1927-06-20T18:00', 6.2),
           ('1927-06-20T18:00', '1927-07-03T06:00', 3.4), ('1927-07-03T06:00', '1927-07-03T19:30', 0.3),
           ('1927-07-04T21:00', '1927-07-06T12:00', 2.6), ('1927-07-06T12:00', '1927-07-12T06:00', 1.4), ('1927-07-12T06:00', '1927-07-13T18:00', 12.5),
           ('1927-07-13T18:00', '1927-07-14T08:00', 3.2),
           ('1927-07-15T09:00', '1927-07-15T21:00', 2.6), ('1927-07-15T21:00', '1927-10-19T12:00', 3.2),
           ('1927-10-19T12:00', '1927-10-20T15:00', 0.5),
           ('1927-10-21T10:00', '1927-10-22T00:00', 2.0), ('1927-10-22T00:00', '1927-10-25T08:00', 0.6),
           ('1927-10-25T08:00', '1927-10-26T03:00', 2.6), ('1927-10-26T03:00', '1928-03-14T00:00', 1.6), ('1928-03-14T00:00', '1928-03-16T12:00', 2.0),
           ('1928-03-16T12:00', '1928-11-23T00:00', 1.2),
           # (the Rebbe's rides to Warsaw for the wedding and back to Riga after it, each a second of its own: drawn in a
           #  fifteenth of a second, the lines just appeared)
           ('1928-11-23T00:00', '1928-11-23T08:00', 0.2), ('1928-11-23T08:00', '1928-11-23T20:00', 1.0), ('1928-11-23T20:00', '1928-11-27T06:00', 0.6),
           ('1928-11-27T06:00', '1928-11-27T22:00', 4.6), ('1928-11-27T22:00', '1928-12-12T08:00', 1.6),
           ('1928-12-12T08:00', '1928-12-13T08:00', 1.2), ('1928-12-13T08:00', '1929-01-21T12:00', 2.4),
           ('1929-01-21T12:00', '1929-01-22T08:00', 3.4), ('1929-01-22T08:00', '1929-07-30T06:00', 2.8)],
 'holds': [('1920-03-21T12:00', 1.2), ('1920-03-27T12:00', 3.4), ('1924-06-03T12:00', 0.4), ('1927-06-15T06:00', 1.0),
           ('1927-07-12T12:00', 2.0), 
           ('1929-01-21T12:00', 0.4), ('1929-07-30T06:00', 2.0)],
 'captions': [
  dict(text='In his tzavaah, the Rebbe Rashab names his only son to succeed him, and the Frierdiker Rebbe takes on the nesius in Rostov. On the last day of the shiva he says his first maamar as Rebbe', **{'from': '1920-03-27T06:00', 'to': '1920-03-27T18:00'}),
  dict(text='The Frierdiker Rebbe moves from Rostov to Leningrad', **{'from': '1924-06-03T12:00', 'to': '1924-06-05T10:00'}),
  dict(text='For years the Frierdiker Rebbe has been sending chassidim all over the Soviet Union to keep chadarim, yeshivos and mikvaos going, at the risk of their lives. The GPU arrests him in Leningrad', **{'from': '1927-06-15T00:00', 'to': '1927-06-15T12:00'}),
  dict(text='In the Spalerka prison, after hours of interrogation, a GPU agent tells him he will be shot within 24 hours', **{'from': '1927-06-15T12:00', 'to': '1927-06-16T00:00'}),
  dict(text='The death sentence is lifted, and changed to ten years of exile in a prison camp in the far north', **{'from': '1927-06-20T06:00', 'to': '1927-06-20T18:00'}),
  dict(text='Gimmel Tammuz: the sentence is changed again, to three years of exile in Kostroma, and he leaves Spalerka', **{'from': '1927-07-03T06:00', 'to': '1927-07-06T12:00'}),
  dict(text='Yud-Beis Tammuz, his birthday: when he comes to report to the GPU in Kostroma, as he must every week, he is told the order has come to free him. Because of a local holiday, he is formally released only the next day, Yud-Gimmel Tammuz', **{'from': '1927-07-12T06:00', 'to': '1927-07-13T18:00'}),
  dict(text='He comes home to Leningrad', **{'from': '1927-07-15T09:30', 'to': '1927-07-15T21:00'}),
  dict(text='The Soviets expel the Frierdiker Rebbe, and he leaves for Riga', **{'from': '1927-10-19T12:00', 'to': '1927-10-21T10:00'}),
  dict(text='Five days later, the Rebbe follows him to Riga', **{'from': '1927-10-25T08:00', 'to': '1927-10-26T03:00'}),
  dict(text='The Rebbe goes to Berlin to study', **{'from': '1928-03-14T00:00', 'to': '1928-03-16T12:00'}),
  dict(text='The Rebbe marries Rebbetzin Chaya Mushka, the Frierdiker Rebbe’s daughter, in Warsaw', **{'from': '1928-11-27T06:00', 'to': '1928-11-27T22:00'}),
  dict(text='The Rebbe and Rebbetzin move to Berlin', **{'from': '1929-01-21T12:00', 'to': '1929-01-22T08:00'}),
 ],
 # (1924: out to the whole way from Rostov to Leningrad before he sets out, and still there while he goes, under the caption,
 #  which comes up as the train leaves; in on Leningrad once he is there. The owner, Dec 18: the line went leg by leg in the
 #  middle of the journey, the caption came before the journey, the ride took too long and the camera was too close. The map
 #  ends just east of Rostov: 'move24' is as far out as it lets the camera go, at its east edge, Leningrad at the top of the
 #  picture and Rostov at the bottom right, clear of the caption, and his dot may go that near the edges ('safe_at'), so the
 #  camera stands still all the way. 1927 the same way (the owner, Dec 18, "Maybe it should be the same for other places
 #  too"): out to the whole way to Kostroma before the Gimmel Tammuz caption, which runs on over the ride; in on Kostroma once
 #  he is there; out again before he leaves, in on Leningrad as he comes to it; out to Leningrad and Riga before the
 #  expulsion caption, which runs on over the ride; in on Riga once he is there, a little after the
 #  caption has gone. The 1927 moves a third quicker than usual, each between two captions, never under one. Dvinsk, Shavel and Memel stand under that caption in the wide view, so are left off from then on; with
 #  the view higher, to keep them under the picture, Riga came below his dot's safe box and the camera slid down under the
 #  caption)
 'views': {'rostov': (38.3, 46.9, 41.0, 48.1, 2.5), 'move24': (24.52, 53.84, 24.54, 53.86, 0.42),
           'len': (29.3, 59.35, 31.4, 60.45, 2.0), 'kos': (29.8, 57.2, 41.6, 60.2), 'kosc': (40.0, 57.35, 41.8, 58.2, 2.2),
           'exit': (23.4, 56.2, 31.0, 60.3), 'riga': (23.2, 56.5, 25.0, 57.4, 2.2),
           # (out to Riga and Berlin both for the Rebbe's move, and back in on Riga, where rr1930 starts)
           'berlin29': (11.8, 51.4, 25.6, 57.6)},
 'camera': [('1920-03-21T12:00', 'rostov'), ('1923-01-02T00:00', 'move24', 0.0, 4.0),
            ('1924-06-05T10:00', 'len', 0.0, 3.0),
            ('1927-07-03T06:00', 'kos', 1.0, 1.5), ('1927-07-06T12:00', 'kosc', 0.0, 1.5), ('1927-07-13T18:00', 'kos', 0.0, 1.5), ('1927-07-15T09:00', 'len', 1.0, 1.5),
            ('1927-10-19T12:00', 'move24', 1.0, 1.5),
            # (in to Leningrad and Riga once the expulsion caption has gone, before the Rebbe's own ride there: in the wide view
            #  Leningrad's name stood cut off at the top of the picture all through it)
            ('1927-10-21T12:00', 'exit', 0.0, 1.5), ('1927-10-26T06:00', 'riga', 0.0),   # (out wide enough for the Rebbe's way up from Yekaterinoslav too, in on Riga once he is there)
            ('1928-03-10T00:00', 'berlin29', 1.0, 1.7), ('1929-01-22T08:00', 'riga', 0.0, 1.7)],
 'cut_min': 20,
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 3.0, 'fit': (0.8, 0.78),
 'safe_at': [('1920-04-01T00:00', '1924-06-06T00:00', (0.08, 0.05, 0.93, 0.96)),
             # (and on the way out to Riga, by Rezekne, a little lower than the usual box, so the camera does not slide under the caption)
             ('1927-10-19T12:00', '1927-10-21T15:00', (0.16, 0.19, 0.84, 0.87))],
 'country_middle': False, 'labels_tight': ['LITHUANIA'],
 # (and Mitau, a town of no part in the story, by Riga: on its last picture it went on into rr1930, which opens on that picture,
 #  and there it had to fade out on the picture, its name in the way of Riga's as the camera pulls out for the trip south)
 'towns_hide': ['Stockholm', 'Mitau'],
 # (the map's own names are those of 1815 and of its regions: none of them stands in the 1920s)
 'labels_small': ['CZECHOSLOVAKIA'],
 'labels_hide': ['RUSSIAN EMPIRE', 'PRUSSIA', 'AUSTRIA', 'LITHUANIA', 'WHITE RUSSIA', 'COURLAND', 'VOLHYNIA', 'PODOLIA', 'UKRAINE', 'GALICIA'],
 # (the countries' names, each clear of his routes; SOVIET UNION moved only while it is off the picture, to the middle of the Soviet land
 #  each view shows: east of the 1924 line, north of the Kostroma line, east of the line to Riga, and in White Russia)
 # (the owner, Dec 18, saw the name go by "almost out of frame" before the expulsion: it moves once now, while the whole glide is
 #  off the picture (checked frame by frame, movecheck.py), with the camera in on Leningrad, to one spot below the Kostroma line,
 #  the same on the way there and back and on the way to Riga. GERMANY goes from East Prussia to west of Berlin while the
 #  camera is in on Riga, for the Rebbe's move to Berlin, which shows the two; LITHUANIA a little east and closer set, so the
 #  line to Berlin, by Tauroggen, is clear of it)
 # (SOVIET UNION, not USSR: the owner, Dec 18, "USSR should rather be Soviet Union", as every later piece has it. Three times
 #  as long, so further east in 1924, clear of the line through Orel and Tula and of the right edge)
 'labels_add': [('SOVIET UNION', 41.0, 52.3, '1922-12-30T12:00', [('1927-01-01T00:00', 33.5, 57.4)]),
                # (POLAND and LATVIA in the middle of their land in the wide view of 1924, and GERMANY in Germany's own middle,
                #  not East Prussia's; each to its later spot while the camera is in on Leningrad: the owner, Dec 19, "Poland at
                #  top of country weirdly, Latvia too, a ton of countries don't even show name like Germany and others")
                ('POLAND', 23.34, 51.41, '1920-01-01T00:00', [('1925-06-01T00:00', 21.6, 53.05)]),
                # (Dec 19: LATVIA at one spot for the whole piece, north-east of Riga, clear of every line into Riga and of the
                #  names, and in the middle of the part of Latvia on each picture: nameplan.py. It was left off from 1927 on,
                #  the lines to Riga running through its letters; rr1930 starts with it here too)
                ('LATVIA', 25.997, 57.419, '1920-01-01T00:00'),
                ('CZECHOSLOVAKIA', 14.43, 49.89, '1920-01-01T00:00'), ('SWEDEN', 14.46, 57.32, '1920-01-01T00:00'),
                ('LITHUANIA', 24.5, 55.3, '1920-01-01T00:00'), ('ESTONIA', 26.0, 58.75, '1920-01-01T00:00'),
                ('GERMANY', 11.6, 52.11, '1920-01-01T00:00', [('1928-06-01T00:00', 11.9, 52.9)]), ('FINLAND', 29.6, 60.55, '1920-01-01T00:00')],
 'key': ['Rostov', 'Leningrad', 'Kostroma', 'Riga'],
 # (the Chabad capital, drawn biggest: Rostov, then Leningrad from when he settles there, then Riga)
 'hq': [('1920-03-21T00:00', 'Rostov'), ('1924-06-05T10:00', 'Leningrad'), ('1927-10-21T10:00', 'Riga')],
 'importance': ['Rostov', 'Leningrad', 'Kostroma', 'Riga'],
 'tiers': {'Lubavitch': 'mid', 'Liozna': 'mid', 'Vitebsk': 'mid', 'Liadi': 'mid', 'Moscow': 'mid', 'Leningrad': 'mid'},
}
