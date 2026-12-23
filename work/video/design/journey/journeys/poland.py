# The Frierdiker Rebbe from Riga to New York, Elul 5690 - 9 Adar II 5700 (Sep 1930 - 19 Mar 1940), as one continuous shot: the
# film's piece 6c. It opens on rr1930's last picture (Riga, Elul 5690) and replaces pl1939, whose war part it takes over as
# the owner approved it (Dec 13-14), with "Warsaw" in the captions (Warsaw on the map).
# Timeline: 54 (the Rebbe and Rebbetzin to Paris, 9 Mar 1933: a caption only, as frierdiker_rebbe does for Berlin), 55 (to
# Poland: three steps), 56 (the war and the rescue), 57 (New York).
# 1933 (veyadata route poland): he left Riga Tuesday 10 Tammuz 5693 (4 Jul 1933), in Warsaw Wednesday morning 11 Tammuz, at
# the yeshiva 11-12 Tammuz; in Marienbad Friday 13 Tammuz at 11:30; left Marienbad Monday, Erev Rosh Chodesh Elul (21 Aug),
# straight to Warsaw, there Tuesday 30 Av (22 Aug); the family from Riga 21 Elul (12 Sep). The train from Riga by Dvinsk and
# Vilna as in 1928 (frierdiker_rebbe; its hours as then, Riga at 1, Warsaw at 7). Warsaw - Marienbad is not recorded: drawn
# by Katowice, Oderberg (Bohumin), Prague and Pilsen, the line of the day (the Rebbetzin went home from Marienbad by Prague);
# the hours of the trains there are ours. 1935: in Otvotsk from the start of Tammuz 5695, his first letter from there 2 Jul.
# 1939-40: as pl1939 (veyadata route rescue; sources there).
import datetime as _dt
def _even(a, b, sec, n):   # a span cut into n equal pieces (from, to, seconds)
    A, B = _dt.datetime.fromisoformat(a), _dt.datetime.fromisoformat(b); c = [A + (B - A) * k / n for k in range(n + 1)]
    return [(c[k].isoformat(timespec='minutes'), c[k + 1].isoformat(timespec='minutes'), sec / n) for k in range(n)]
def _paced(a, b, path='out/zones1939_pace.json'):
    """the war at the pace zones1939.py works out (as pl1939): pieces of half a day (from, to, seconds)"""
    import json, os
    if not os.path.exists(path): return _even(a, b, 14.0, 12)
    P_ = json.load(open(path)); d0 = _dt.datetime.fromisoformat(P_['day0']); sp = P_['sec_per_day']; st = P_['step']
    A, B = _dt.datetime.fromisoformat(a), _dt.datetime.fromisoformat(b); out = []; t = A
    while t < B:
        k = int((t - d0).total_seconds() / 86400 / st); u = min(B, d0 + _dt.timedelta(days=(k + 1) * st))
        out.append((t.isoformat(timespec='minutes'), u.isoformat(timespec='minutes'), sp[min(k, len(sp) - 1)] * (u - t).total_seconds() / 86400)); t = u
    return out
RAIL = {'rail': [('../ne_roads/rail_ru.geojson', 1.0), ('../ne_roads/rail_eu.geojson', 1.0), ('../ne_roads/rail_n.geojson', 1.0)]}
GLIDE = '1931-08-01T00:00'   # (the names at the foot of rr1930's last picture go to the middle of their countries, out of sight)
WAR = '1939-08-31T12:00'    # (the eve of the war: Germany's colour and name change here, the camera close on Otvotsk since 1935)
# the colours of rr1930 (il1929common's TINT and rr1930's own), under this map's names, so nothing changes at the join; the war's
# (pl1939, the owner, Dec 13) for Germany from the eve of the war ('tint_at'), the occupied lands and the Protectorate
TINT = {'Germany': '#c9d7ec', 'Nazi Germany': '#c9d7ec', 'Danzig': '#c9d7ec', 'Poland': '#f1d0c2', 'General Government': '#f1d0c2',
        'Lithuania': '#e8dcc0', 'Latvia': '#d8e2c8', 'Estonia': '#e6d8c4', 'Soviet Union': '#b9d2ac', 'Union of Soviet Socialist Republics': '#b9d2ac',
        'Czechoslovakia': '#e2d4ea', 'Slovakia': '#e2d4ea', 'Austria': '#efe0b4', 'Hungary': '#e6d8c4', 'Kingdom of Hungary': '#e6d8c4',
        'Italy': '#d6e4d0', 'Yugoslavia': '#efd9cf', 'Greece': '#d3e0ef', 'Turkey': '#dccbe8', 'France': '#f0e0cc', 'French Third Republic': '#f0e0cc',
        'Romania': '#e6dcef', 'Bulgaria': '#f0d6c0', 'Belgium': '#e4e4d2', 'Netherlands': '#e4e4d2', 'Luxembourg': '#e4e4d2', 'Albania': '#ead8d8',
        'Switzerland': '#ecd6d6', 'United Kingdom': '#dfe6d4', 'Ireland': '#d8e8d0', 'Spain': '#f0e2c4', 'Francoist Spain': '#f0e2c4',
        'Portugal': '#e2dcea', 'Estado Novo': '#e2dcea', 'French Africa': '#f0e6d2', 'Norway': '#e6dcef', 'Kingdom of Norway': '#e6dcef',
        'Sweden': '#d3e0ef', 'Denmark': '#efd9cf', 'Finland': '#e4e4d2', 'Iceland': '#d3e0ef', 'Kingdom of Iceland': '#d3e0ef',
        'occupied:Germany': '#bcc6d8', 'Protectorate of Bohemia and Moravia': '#bcc6d8', 'Canada': '#e6dbe2', 'Dominion of Canada': '#e6dbe2'}
# (the lines of the time, Dec 19, the owner: "all possible places you can use accurate to the time roads and stuff u do it":
#  Berlin to Paris in 1933 by the Nord Express's way, Hannover, Cologne, Aachen, Liege, Namur, Maubeuge and Saint-Quentin; Warsaw
#  to Berlin in 1939 by Kutno, Posen and Frankfurt on the Oder, the main line of the time, not the shortest way over today's)
NORD = [(9.738, 52.376), (6.958, 50.942), (6.083, 50.776), (5.567, 50.633), (4.867, 50.465), (3.973, 50.278), (3.287, 49.847)]
POSEN = [(19.357, 52.231), (16.925, 52.406), (14.551, 52.342)]
JOURNEY = {
 'canvas': 'w1939', 'north_up': True, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (as pl1939; Poland's sharp map only from 4.3, so the opening view, rr1930's last (4.06 here), and the trip of 1933 (about
 # 2.7) are on the Europe map alone)
 'layers': [('w1939eu', (1.0, 1.4)), ('m1930us', (1.6, 2.4)), ('w1939pl', (4.3, 5.2)), ('w1939ny', (12.0, 16.0))],
 # The film's one shot goes on from rr1930's last picture: the same projection (Mercator about 25 W), another map, so the
 # camera is the same and morph_join.py only blends the one look into the other while it holds still
 'carry': {'clip': 'rr1930', 'hold': 2.0, 'fade': 2.0},
 # (towns of that last picture this map has not, at rr1930's size classes)
 # (Oslo left off: as the camera comes up over Riga its name stood in the top corner, just over the date; it has no part here)
 'towns_hide': ['Oslo'],
 'towns_add': [('Dvinsk', 26.54, 55.87, 2), ('Pskov', 28.33, 57.82, 2), ('Memel', 21.13, 55.71, 3), ('Leipzig', 12.369, 51.34, 2),
               ('Minsk', 27.567, 53.9, 2)],
 # (the Chabad capital of the time drawn biggest: Riga, as rr1930 ends; Warsaw once he settles there; Otvotsk, with the yeshiva,
 # from 1935; New York from mid-Atlantic, below)
 # (New York the capital from mid-Atlantic, while it and Otvotsk are both off the picture, so it is big when he comes to it, as
 # Liadi in 1801: the owner, Dec 18, "It should ... turn big off frame")
 'hq': [('1930-09-08T00:00', 'Riga'), ('1933-08-22T08:00', 'Warsaw'), ('1935-07-02T11:00', 'Otvotsk'), ('1940-03-11T12:00', 'New York')],
 'tint': TINT,
 # (Germany's war colour from the day Hitler comes to power, 30 Jan 1933, as the caption tells of it, not from the eve of the war:
 #  the owner, Dec 19, "Why does German color suddenly change ... Maybe to change when Nazis take over"; Danzig from the war, when
 #  it is annexed)
 'tint_at': {'Germany': [('1933-01-30T12:00', '#8e9cb6')], 'Nazi Germany': [('1933-01-30T12:00', '#8e9cb6')], 'Danzig': [(WAR, '#8e9cb6')]},
 # the country names of the later views as pl1939 has them (GERMANY, POLAND and SOVIET UNION: 'labels_add')
 'label_xy': {'WHITE RUSSIA': (28.69, 54.08),

              'FINLAND': (25.5, 61.3), 'NORWAY': (8.8, 60.8),
              'IRELAND': (-8.2, 53.0), 'UNITED KINGDOM': (-1.6, 52.6)},
 # (the map's regions, VOLHYNIA and PODOLIA, left off: at the trip of 1933 VOLHYNIA's A stood on the Soviet border, and a little
 #  west it met NAZI-OCCUPIED POLAND in 1939 and was left off anyway)
 'labels_hide': ['UNITED STATES', 'CANADA', 'LATVIA', 'LITHUANIA', 'SWEDEN', 'ESTONIA', 'GERMANY', 'POLAND', 'SOVIET UNION',
                 'VOLHYNIA', 'PODOLIA'],
 # (Germany named so until the eve of the war, then Nazi Germany (the owner, Dec 13), the change off the picture; Poland until
 # Warsaw falls, then Nazi-occupied Poland, as pl1939)
 # (GERMANY, POLAND and SOVIET UNION where rr1930 leaves them, at the foot of its last picture, in the middle of the part of
 # each on it. The camera then comes up over Riga, so they slide off the foot of the picture, and there, out of sight, they
 # go to the middle of each country as the trip of 1933 shows it (the owner, Dec 16, of that picture: "Why can't you just
 # get the names right": POLAND stood in the north of Poland, by the line from Riga; SOVIET UNION's S stood in Poland; GERMANY
 # in the north of Germany); SOVIET UNION in two lines, as one line it had no room between the border and the right edge)
 'labels_until': {'GERMANY': '1933-01-30T12:00'},
 # (LATVIA and LITHUANIA where rr1930 leaves them, in the middle of each; in 1937, the camera close on Otvotsk, to where
 # they keep clear of the war's lines and names at its views further out: LATVIA in Latgale, as Riga is near the top of the
 # picture then, its name on the right, LITHUANIA east of the line from Berlin to Riga of Dec 1939, Lithuania with Vilna
 # from Oct 1939)
 'labels_add': [('LATVIA', 25.65, 57.15, '1930-09-08T00:00', [('1937-01-01T00:00', 26.1, 56.6)]),
                ('LITHUANIA', 23.95, 55.25, '1930-09-08T00:00', [('1937-01-01T00:00', 24.7, 55.45)]),
                # (SWEDEN and ESTONIA where rr1930 leaves them, its last picture now reaching 59 N; in 1937 to where pl1939
                #  had them for the views of 1939-40, further north)
                ('SWEDEN', 14.33, 57.03, '1930-09-08T00:00', [('1937-01-01T00:00', 15.0, 59.4)]),
                ('ESTONIA', 26.0, 58.75, '1930-09-08T00:00', [('1937-01-01T00:00', 26.0, 58.3)]),
                ('GERMANY', 11.6, 53.25, '1930-09-08T00:00', [(GLIDE, 10.2, 51.7)], WAR),
                # (POLAND under Otvotsk's name at the trip of 1933, in the middle of the country, clear of the lines to Warsaw; far enough
                #  south to be off the picture as the camera stands close over Otvotsk, 1935-39: a little further north it was
                #  under the caption there, and left off the whole time)
                # (in 1937, the camera close on Otvotsk and POLAND off the foot of the picture, to just under where
                #  NAZI-OCCUPIED POLAND comes: its second line, POLAND, stands on this one, so as Warsaw falls only NAZI-
                #  OCCUPIED comes in over the same word (16.25 px over it at the war's zoom, 3.57: 4.55 px of the map))
                ('POLAND', 21.4, 53.08, '1930-09-08T00:00', [(GLIDE, 22.3, 50.88), ('1937-01-01T00:00', 21.78, 50.959)], '1939-09-28T12:00'),
                ('SOVIET UNION', 29.0, 53.15, '1930-09-08T00:00', [], GLIDE),
                ('SOVIET\nUNION', 30.1, 52.3, GLIDE),
                ('NAZI GERMANY', 12.6, 51.45, '1933-01-30T12:00'),   # (named so with its colour, from Hitler's coming to power)
                # (in what becomes the General Government, between Otvotsk's name over it and the caption under it, from the
                #  start: it had come in further west (20.9, 51.3) and glided here on 26 Oct, on the picture as the camera
                #  pulled out to the north)
                ('NAZI-OCCUPIED\nPOLAND', 21.78, 51.09, '1939-09-28T12:00'),
                ('NAZI-OCCUPIED\nCZECHIA', 15.05, 49.85, '1939-08-31T18:00')],
 'labels_tight': ['LITHUANIA'],
 'labels_slide': ['NAZI-OCCUPIED\nCZECHIA'],
 'labels_small': ['DENMARK'],
 'zones': {'bin': 'zones1939_d', 'layer': 'w1939pl', 'day0': '1939-08-31', 'land': ['Poland'],
           'occ': {1: 'Germany', 2: 'Soviet Union', 3: 'Germany', 4: 'Soviet Union', 5: 'Soviet Union', 6: 'Germany'},
           'fade_out': {3: '1939-10-26', 4: '1939-10-28', 2: '1939-11-01', 5: '1939-11-02', 6: '1939-11-21'},
           'whole': {'Protectorate of Bohemia and Moravia': '1939-03-15'}},
 'networks': RAIL, 'box': (1.5, 47, 32, 62),
 'places': {'Riga': (24.105, 56.949), 'Krustpils': (25.86, 56.51), 'Dvinsk': (26.54, 55.87), 'Vilna': (25.28, 54.687), 'Grodno': (23.83, 53.68),
            'Bialystok': (23.16, 53.13), 'Warsaw': (21.012, 52.23), 'Otvotsk': (21.26, 52.105),
            'Katowice': (19.02, 50.26), 'Oderberg': (18.357, 49.904), 'Prague': (14.42, 50.087), 'Pilsen': (13.378, 49.747), 'Marienbad': (12.70, 49.96),
            'Berlin': (13.405, 52.52), 'Königsberg': (20.511, 54.71), 'Tilsit': (21.88, 55.08), 'Shavel': (23.32, 55.93), 'Mitau': (23.72, 56.65),
            'Stockholm': (18.069, 59.329), 'Göteborg': (11.974, 57.709), 'Bergen': (5.322, 60.391), 'New York': (-73.991, 40.771),
            'Paris': (2.352, 48.857)},
 # (the Rebbe's dot: in Berlin, as rr1930 ends, and to Paris with the Rebbetzin on 9 March 1933 (the caption), the line going
 # once they are there and the dot staying, as the Frierdiker Rebbe's own lines go once he has moved; the owner, Dec 18: "you
 # should show them moving to Berlin or whatever. Same when they move to other places. You know you should show the Rebbe as
 # well as the Frierdiker Rebbe". The train's hours are ours, the day is the caption's. The camera out west to Paris for it
 # ('paris33'), and back for the Frierdiker Rebbe's move to Warsaw; the network's box west to Paris)
 'others': [dict(legs=[dict(a='Berlin', b='Paris', mode='rail', via=NORD, dep='1933-03-09T07:00', arr='1933-03-09T17:00')],
                 line_until='1933-04-20T00:00', **{'from': '1930-09-08T08:00'})],
 'unlabelled': ['Krustpils', 'Grodno', 'Bialystok', 'Katowice', 'Oderberg', 'Prague', 'Pilsen', 'Königsberg', 'Tilsit', 'Shavel', 'Mitau'],
 'through': ['Bergen'],
 # (Berlin and Marienbad in the towns' type, as on rr1930's last picture, where they are the map's own towns)
 'small': ['Berlin', 'Marienbad'],
 # (Berlin named in the wide views too, the Rebbe's dot there to 9 March 1933: as a stop of 1939 it was named only from
 #  about as close as the camera comes then, so in 1932 his dot stood in Berlin unnamed, Dec 23)
 'stops_any_zoom': ['Berlin'],
 'start': '1930-09-08T08:00',
 'legs': [
  dict(a='Riga', b='Warsaw', mode='rail', via=['Krustpils', 'Dvinsk', 'Vilna', 'Grodno', 'Bialystok'], dep='1933-07-04T13:00', arr='1933-07-05T07:00', trip='1933'),
  dict(a='Warsaw', b='Marienbad', mode='rail', via=['Katowice', 'Oderberg', 'Prague', 'Pilsen'], dep='1933-07-06T18:00', arr='1933-07-07T11:30', trip='1933'),
  dict(a='Marienbad', b='Warsaw', mode='rail', back_of=[1], dep='1933-08-21T14:00', arr='1933-08-22T08:00', trip='1933'),
  dict(a='Warsaw', b='Otvotsk', mode='car', dep='1935-07-02T10:00', arr='1935-07-02T11:00', trip='1935'),
  # (the war as pl1939: the drive at the invasion's own pace; the escape's line stays drawn to the end, the clip's last trip)
  dict(a='Otvotsk', b='Warsaw', mode='car', dep='1939-09-04T15:00', arr='1939-09-05T15:00', paced=True, trip='war'),
  dict(a='Warsaw', b='Berlin', mode='rail', via=POSEN, dep='1939-12-14T20:00', arr='1939-12-15T14:00', trip='war'),
  dict(a='Berlin', b='Riga', mode='rail', via=['Königsberg', 'Tilsit', 'Shavel', 'Mitau'], dep='1939-12-16T19:00', arr='1939-12-17T19:00', trip='war'),
  dict(a='Riga', b='Stockholm', mode='air', bow=0.12, lane=True, dep='1940-03-04T10:00', arr='1940-03-04T13:00', trip='war'),
  # (the night train from Stockholm, in Göteborg at 7 in the morning, straight to the port; the Drottningholm sailed Thursday
  # 27 Adar I (7 Mar) at 11, anchored off Bergen Friday 28 Adar I and left midday Shabbos, docked in New York Monday 8 Adar II
  # (18 Mar; he came off it Tuesday 9 Adar II, and wrote that day "באנו צלחה לנמל נויארק רבתי", so the line comes in on the
  # 19th, as below): veyadata, route rescue, from his letters. The hours of the train's leaving and of Bergen are ours.
  # The ship's track is not recorded: drawn the shortest way through the water on this map's own coast (searoute.py, a few km
  # off it where there is room), round the Skaw, along the Norwegian coast inside the islands into Bergen, out again west and
  # north of Scotland, and in by the Ambrose Channel and the Narrows; before, straight lines between points that ran over the
  # tip of Norway, Jæren, Karmøy and the islands off Bergen (the owner, Dec 19: "The boat path legit goes over Nordic land"))
  dict(a='Stockholm', b='Göteborg', mode='rail', dep='1940-03-05T22:00', arr='1940-03-06T07:00', trip='war'),
  dict(a='Göteborg', b='Bergen', mode='sea', via=[(11.891, 57.691), (11.857, 57.691), (11.823, 57.691), (11.801, 57.679), (11.734, 57.679), (11.655, 57.655),
       (9.668, 57.877), (6.9, 57.88), (6.45, 58.05), (5.591, 58.547), (5.423, 58.763), (5.12, 59.192), (4.884, 60.342), (4.906, 60.459), (4.985, 60.47), (5.097, 60.381),
       (5.12, 60.386), (5.142, 60.392), (5.165, 60.398), (5.187, 60.403), (5.21, 60.409), (5.232, 60.409), (5.243, 60.403), (5.277, 60.398)],
       dep='1940-03-07T11:00', arr='1940-03-08T12:00', trip='war'),
  dict(a='Bergen', b='New York', mode='sea', secs=8, via=[(5.277, 60.398), (5.243, 60.403), (5.21, 60.409), (5.187, 60.403), (5.165, 60.403), (5.142, 60.392),
       (5.12, 60.386), (5.086, 60.386), (4.985, 60.47), (3.0, 60.3), (0.5, 60.0), (-4.0, 59.6), (-10.0, 59.2), (-20.0, 57.6), (-30.0, 54.8), (-40.0, 51.0),
       (-50.0, 46.6), (-60.0, 42.9), (-68.0, 40.9), (-73.3, 40.38), (-73.982, 40.551), (-74.014, 40.576), (-74.042, 40.598), (-74.048, 40.612), (-74.046, 40.632), (-74.036, 40.668), (-74.006, 40.765)],
       dep='1940-03-09T13:00', arr='1940-03-19T09:00', trip='war'),
 ],
 # (each trip's line goes once he is there, as in frierdiker_rebbe: the 1933 journeys before the camera closes in on Otvotsk;
 # the war's stays, the clip's last trip)
 'route_fade': (0.6, 0.8),
 # (on rr1930's picture while the one map gives way to the other, then the years in Riga)
 # (in New York on Tuesday 9 Adar II 5700, 19 March 1940, in the morning: his letter that day, "ביום הזה, בשלישי לסדר צו,
 # בתשיעי לחדש אדר שני באנו צלחה לנמל נויארק רבתי"; it had been the 18th, as pl1939)
 # (the invasion caption, 19 words, and the rescue's, 35, each held longer: the owner, Dec 18, "why do they go by so fast?")
 'holds': [('1930-09-08T08:00', 2.4), ('1939-08-31T18:00', 2.0), ('1939-12-14T20:00', 3.3), ('1940-03-19T09:00', 1.0)],
 # (the Riga years, 1930 to 1933, quicker: the owner, Dec 19, on the picture standing still there; 7 s and a 3.4 s hold before)
 'spans': [('1930-09-08T09:00', '1933-03-09T06:00', 4.6),
           ('1933-03-09T06:00', '1933-03-09T18:00', 4.4),       # Paris (caption)
           ('1933-03-09T18:00', '1933-07-04T06:00', 4.0),       # (the camera back from Paris)
           ('1933-07-04T06:00', '1933-07-04T13:00', 1.6),       # the caption, in Riga
           ('1933-07-05T07:00', '1933-07-06T18:00', 1.0),       # Warsaw, the yeshiva
           ('1933-07-07T11:30', '1933-08-21T14:00', 2.2),       # Marienbad
           ('1933-08-22T08:00', '1933-09-13T00:00', 4.6),       # Warsaw; the family three weeks later (caption)
           ('1933-09-13T00:00', '1935-07-02T06:00', 3.6),       # the camera in to Otvotsk
           ('1935-07-02T06:00', '1935-07-02T10:00', 1.6),       # (caption)
           ('1935-07-02T11:00', '1935-07-03T12:00', 2.8),       # (caption)
           ('1935-07-03T12:00', '1939-08-31T18:00', 3.2),       # Otvotsk, the years to the war
           ] + _paced('1939-08-31T18:00', '1939-10-13T18:00') + [
           ('1939-10-13T18:00', '1939-12-14T06:00', 3.0),       # the camera out to the north
           ('1939-12-19T00:00', '1940-03-04T00:00', 2.6)],      # Riga; the camera out over the Baltic
 'clock_smooth': 0.6,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.5,
 'heb_sunset': True,
 'month_only': [('1930-09-08T00:00', '1930-10-01T00:00'), ('1933-07-08T00:00', '1933-08-20T00:00')],
 'full_dates': [('1933-03-08T23:00', '1933-03-10T00:00'), ('1933-07-03T23:00', '1933-07-08T00:00'), ('1933-08-20T23:00', '1933-09-14T00:00'),
                ('1935-07-01T23:00', '1935-07-04T00:00'), ('1939-08-30T23:00', '1940-03-20T00:00')],
 # (each caption up only as long as it takes to read, as rr1930: the Warsaw bombing caption was up 19 s for 29 words)
 'cap_read': (2.8, 1.5, 3.5),
 'captions': [
  dict(text='After Hitler ימ״ש comes to power, the Rebbe and Rebbetzin move to Paris', **{'from': '1933-03-09T06:00', 'to': '1933-03-09T18:00'}),
  dict(text='After years of requests from the chassidim in Poland, the Frierdiker Rebbe leaves Riga to move there', **{'from': '1933-07-04T06:00', 'to': '1933-07-08T00:00'}),
  dict(text='He settles in Warsaw. Three weeks later his family joins him from Riga', **{'from': '1933-08-22T08:00', 'to': '1933-09-13T00:00'}),
  dict(text='He moves to Otvotsk, near Warsaw, and brings Tomchei Tmimim there with him', **{'from': '1935-07-02T06:00', 'to': '1935-07-03T12:00'}),
  # (the war: pl1939's, approved by the owner Dec 13, ending before the camera moves)
  dict(text='The Nazis invade Poland, and the war begins. Days later the Frierdiker Rebbe moves from Otvotsk to nearby Warsaw', **{'from': '1939-08-31T18:00', 'to': '1939-09-05T18:00'}),
  dict(text='Nazi bombing sets the house he is in on fire, and he escapes to another part of the city. He stays in Warsaw through the siege and the bombing', **{'from': '1939-09-13T00:00', 'to': '1939-10-13T18:00'}),
  dict(text='After a huge rescue effort by chassidim in America, reaching the highest levels of the U.S. government, the Frierdiker Rebbe and his family are brought out of Nazi-occupied Warsaw. Three days later they reach Riga', **{'from': '1939-12-14T12:00', 'to': '1939-12-19T00:00'}),
  # (Sweden, not Stockholm or Göteborg: the owner, Dec 19, "he doesn't go by boat from stockholm so the caption is misleading"; "I don't want Gothenburg in there maybe just overall just say Sweden to cover both")
  dict(text='He flies from Riga to Sweden, and sails from there for New York', **{'from': '1940-03-04T06:00', 'to': '1940-03-09T12:00'}),
  dict(text='The Frierdiker Rebbe arrives in New York', **{'from': '1940-03-19T09:00', 'to': '1940-03-20T00:00'}),
 ],
 # 'rr': rr1930's last picture (its camera there, 20.343 E 56.13 N at 3.25, as the box it shows), its zoom on this map given
 # outright (the same km to the pixel: 3.25 / 0.8); 'trip': Riga, Warsaw and Marienbad, centred lower than its box (at 48.6 N ESTONIA's name stood just over the top edge as the camera came to rest, cut off; at 49.2 N
 # Marienbad's name stood on the caption), its zoom given: further out Berlin, named on rr1930's last picture, is past the
 # zoom his stop there in 1939 is named at (2.6), and went as the camera opened out; 'otvotsk' a little north of the box
 # round Warsaw and Otvotsk (51.7 to 52.6 N), so POLAND, just under the foot of the picture, is off it the whole time
 'views': {'rr': (9.716, 52.78, 30.97, 59.428, 4.0625), 'riga': (9.716, 53.48, 30.97, 60.01, 4.0625), 'trip': (11.6, 48.36, 26.0, 57.16, 2.75), 'paris33': (6.2, 49.4, 8.2, 50.4, 3.62),
           'otvotsk': (20.0, 51.82, 22.3, 52.70), 'poland': (14.3, 48.9, 27.2, 55.4), 'north': (12.2, 49.6, 26.0, 57.8), 'baltic': (4.0, 55.6, 25.5, 61.2),
           'atlantic': (-77.0, 38.5, 10.0, 62.5), 'harbor': (-75.6, 39.2, -66.8, 42.0)},
 # ('paris33': Berlin to Paris, for the Rebbe's move of 1933; the Frierdiker Rebbe's dot, in Riga, left off the picture
 #  for it ('safe_at'): held in, the camera stayed on Riga and Paris stood at the very left edge, the Rebbe's dot going off it;
 #  out far enough for both, LATVIA's name, by Riga, was under Riga's and left off. Centred on 7.2 E 49.9 N, its zoom given:
 #  the one picture of those tried where no town's name stands cut off at its edges (Warsaw, Königsberg, Otvotsk and Kovno
 #  each did at one or another, and so were left off from the start, fading))
 # (out from rr1930's last picture to the trip of 1933 while the years in Riga go by, so the camera is still under the first
 #  caption: on rr1930's picture POLAND and SOVIET UNION stand where it goes. First up a little, Riga to the middle of the
 #  picture, so the names at its foot go off it and can move to the middle of their countries out of sight: 'labels_add')
 'camera': [('1930-09-08T08:00', 'rr'), ('1931-06-15T00:00', 'riga', 1.0), ('1933-03-09T06:00', 'paris33', 1.0), ('1933-03-09T18:00', 'trip', 0.0), ('1934-08-07T00:00', 'otvotsk'),
            # (out to the whole of Poland before the invasion, in the years before the war while no caption is up, and the move
            #  to Warsaw seen inside that wide picture: the owner, Dec 19, "why is it zoomed in at all when Nazis invade")
            ('1939-08-31T12:00', 'poland', 1.0), ('1939-11-13T00:00', 'north'), ('1940-01-25T00:00', 'baltic'),
            ('1940-03-09T20:00', 'atlantic', 0.1, 3.0), ('1940-03-19T03:00', 'harbor', 0.8, 3.0)],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 # (in Riga until the trip of 1933 his dot may stand near the top of the picture: held to the usual box, the camera came
 #  down to it and went back once he left, under the caption)
 'safe_at': [('1930-09-08T00:00', '1933-07-05T07:00', (0.16, 0.08, 0.84, 0.79)), ('1931-07-01T00:00', '1933-06-15T00:00', (-9, -9, 10, 10))],
 'key': ['Warsaw', 'Riga', 'New York', 'Berlin', 'Otvotsk', 'Stockholm', 'Göteborg', 'Marienbad'],
 'importance': ['Warsaw', 'Riga', 'New York', 'Berlin', 'Stockholm', 'Göteborg', 'Otvotsk', 'Marienbad'],
  # (Warsaw's name upper left: clear of every line to it, from Riga (north-east), Marienbad (south-west), Otvotsk (south-east)
 #  and to Berlin (west, a little south); upper right the line from Riga ran through it)
 'sides': {'Poznan': 2, 'Warsaw': 3, 'Otvotsk': 4},
}
