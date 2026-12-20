# The Rebbe Rashab, 1882-1920: the film's fifth piece, one continuous shot on the w1813 map, as the pieces before.
# It opens on maharash's last picture, Yud-Gimmel Tishrei 5643 in Lubavitch ('carry'; no line comes over).
# Only the journeys that matter (the owner, Dec 15: "The only travels that should be shown are necessary ones"): the move of
# 1915, from Lubavitch, as the German army comes near, by Orel to Rostov. His other trips (to the doctors abroad, to
# Peterburg and Moscow on public matters) are not of that kind.
# Captions: the approved timeline (data/history-lives.json, entries 37-43), word for word, with the steps of 39 and 42.
# The 1915 journey and its days, as in ru1915.py (veyadata route move1915: the Frierdiker Rebbe's own account, written in
# Rostov in Adar I 5676): Sunday 16 Cheshvan at 11 by wagon to Rudnia station, a slow train of about 29 hours to Orel (the next
# day at 7 in the evening); eight days in Orel; 20 Cheshvan the invitation from Rostov; Tuesday 25 Cheshvan the express to
# Rostov, there Wednesday 26 Cheshvan at 10. Hours not given are worked out (marked below).
# The summer of 1915: the German and Austrian advance, day by day, 10 July to 8 October (out/zones1915.bin from zones1915.py,
# made on the w1915 map, which has this map's projection and scale: drawn here shifted, with that map's 'Held by' areas and
# October front, 'fills_add'). Railways: Natural Earth (these lines date from the 1860s), as in ru1915.
# The map's borders are those of 1815; in the east they stand until 1914. Its PRUSSIA and AUSTRIA are named as in 1915:
# GERMAN EMPIRE, AUSTRIA-HUNGARY, where the w1915 map names them.
# Days:
#   1 Tishrei 5654 (11 Sep 1893): he fully accepts the nesius.
#   13 Elul 5657 (10 Sep 1897): the Frierdiker Rebbe's wedding in Lubavitch; 15 and 17 Elul: Tomchei Tmimim.
#   11 Nissan 5662 (18 Apr 1902): the Rebbe born in Nikolaev. 1909: Yekaterinoslav (only the year).
#   16-26 Cheshvan 5676 (24 Oct - 3 Nov 1915): Lubavitch to Rostov.
#   2 Nissan 5680 (21 Mar 1920): histalkus in Rostov.
# Inputs to build first (in the work folder): maharash built, with CLIP=maharash node lastnames.js; out/zones1915.bin
# (python3 -I zones1915.py) and out/w1915.json (the 1915 map).

JOURNEY = {
 'canvas': 'w1813', 'north_up': True, 'sharp': 1.25, 'simplify': 0.4, 'smooth': 2,
 # (the Kingdom of Poland, 1815 to the Germans' coming in 1915: Russia's, the Tsar its king, but its own kingdom with its own
 #  laws, outside the T'chum; in Russia's colour a shade lighter, with its own border and name (the owner, Dec 16))
 'own': [('1815-06-09', 'Duchy of Warsaw', 'Russian Empire', 'Kingdom of Poland', '1918-11-11')],
 # (the German states in Germany's colour (Prussia's on this map) and the Italian ones in Italy's: one country each in these
 #  years; journey.py auto_tint gives every other country a colour of its own, no two neighbours alike (the owner, Dec 19))
 'tint_same': {'Kingdom of Prussia': ['Anhalt-Bernberg', 'Anhalt-Dessau', 'Baden', 'Bremen', 'Brunswick', 'Frankfurt', 'Hesse-Darmstadt', 'Hesse-Homburg', 'Hesse-Kassel', 'Hohenzollern-Hechingen', 'Hohenzollern-Sigmaringen', 'Holy Roman Empire Minor States', 'Kingdom of Bavaria', 'Kingdom of Hanover', 'Kingdom of Saxony', 'Kingdom of Württemberg', 'Lippe-Detmold', 'Mecklenburg-Schwerin', 'Mecklenburg-Strelitz', 'Nassau', 'Oldenburg', 'Reuss', 'Saxe-Coburg-Saalfeld', 'Saxe-Gotha-Altenberg', 'Saxe-Hildburgchausen', 'Saxe-Meiningen', 'Saxe-Weimar', 'Schaumburg Lippe', 'Waldeck'],
               'Kingdom of Italy': ['Kingdom of Sardinia', 'Kingdom of Naples', 'Papal States', 'Parma', 'Modena', 'Lucca', 'Massa', 'Republic of Genoa', 'Republic of Venice']},
 'tint': {'Kingdom of Italy': '#d6e4d0', 'Russian Empire': '#b9d2ac', 'Kingdom of Poland': '#d3e3c6', 'Polish-Lithuanian Commonwealth': '#f1d0c2', 'Duchy of Warsaw': '#f1d0c2', 'Austria': '#efe0b4',
          'Kingdom of Prussia': '#c9d7ec', 'Duchy of Courland': '#e4e4d2', 'Kingdom of Sweden': '#e6dcef', 'Principality of Moldavia': '#e2d4ea',
          'Ottoman Empire': '#dccbe8', 'Crimean Khanate': '#e6d8c4',
          'Kingdom of Saxony': '#e6dcef', 'Kingdom of Bavaria': '#f1d0c2', 'Free City of Krakow': '#e4e4d2',
          'Held by Germany': '#c9d7ec', 'Held by Austria-Hungary': '#efe0b4', 'Held by Russia': '#b9d2ac'},
 # (the land the Germans and Austrians hold by October 1915, and its front, from the w1915 map)
 'fills_add': {'canvas': 'w1915', 'names': ['Held by Germany', 'Held by Austria-Hungary', 'Held by Russia'], 'lines': ['front', 'zone_lines'],
               # (only on Russia's own land as it was before the war, and no 'Held by Russia' over Russia itself: drawn again over
               #  Russia's colour, it showed as a darker strip cut off where the w1915 map ends (the owner, Dec 19))
               # (and the corner of Galicia Russia still holds, only on Austria's own land: the owner, Dec 19, "Show it just do it
               #  properly")
               'clip_to': {'Held by Germany': (['Russian Empire'], '1914-08-01'), 'Held by Austria-Hungary': (['Russian Empire'], '1914-08-01'),
                           'Held by Russia': (['Austria'], '1914-08-01')}},
 # (the war on the map only in 1915: it comes in as the camera is still on Lubavitch, far from the front, and goes once the
 #  camera is on Rostov, far from it again; the borders under it are those of before the war)
 'zones': {'bin': 'zones1915', 'style': 'occupied', 'canvas': 'w1915', 'show': [('1915-03-01T00:00', 0.6), ('1915-11-04T00:00', 0.6)], 'outside': True},
 'networks': {'rail': [('../ne_roads/rail_ru.geojson', 1.0)]}, 'box': (24, 44, 46, 58.5),
 'places': {'Lubavitch': (30.956, 54.833), 'Rudnia': (31.10, 54.94), 'Smolensk': (32.045, 54.782), 'Roslavl': (32.86, 53.95),
            'Bryansk': (34.36, 53.25), 'Orel': (36.07, 52.97), 'Kursk': (36.19, 51.73), 'Kharkov': (36.23, 49.99), 'Rostov': (39.72, 47.23)},
 'unlabelled': ['Rudnia', 'Smolensk', 'Roslavl', 'Bryansk', 'Kursk', 'Kharkov'],
 'through': ['Rudnia'],
 'start': '1882-09-26T12:00',
 # (the film's join: maharash's last picture, his dot in Lubavitch)
 'carry': {'clip': 'maharash', 'hold': 0.6, 'fade': 1.2},
 'full_dates': [('1882-09-25T23:00', '1882-09-27T00:00'), ('1893-09-10T23:00', '1893-09-11T19:00'), ('1897-09-09T23:00', '1897-09-14T19:00'),
                ('1902-04-17T23:00', '1902-04-18T19:00'), ('1915-10-23T23:00', '1915-11-04T00:00'), ('1920-03-20T23:00', '1920-03-22T00:00')],
 # (the months as the front comes, the days going by too fast to read)
 'month_only': [('1915-03-01T00:00', '1915-10-23T23:00')],
 'legs': [
  # (one journey, its line up from Lubavitch until he is in Rostov: 'trip' (the owner, Dec 16: "Why does the path to orel
  #  disappear once he gets there it's one continuous journey"))
  dict(a='Lubavitch', b='Rudnia', mode='wagon', dep='1915-10-24T11:00', arr='1915-10-24T13:30', trip=1, ride=5.6, ease=True),   # (the whole way to Orel: long enough for the leaving caption over it, about 3.3 words a second)          # arrival hour worked out
  dict(a='Rudnia', b='Orel', mode='rail', via=['Smolensk', 'Roslavl', 'Bryansk'], dep='1915-10-24T14:00', arr='1915-10-25T19:00', trip=1),
  dict(a='Orel', b='Rostov', mode='rail', via=['Kursk', 'Kharkov'], dep='1915-11-02T14:00', arr='1915-11-03T10:00', trip=1, ride=5.0, ease=True),  # departure hour worked out
 ],
 # (the Rebbe's own dot and line: at Nikolaev, where he is born, and by rail to Yekaterinoslav as the 1909 caption is up (the
 #  owner, Dec 16: "why don't you show physically the Rebbe moving from Nikolaev to Yekaterinoslav"). The way is not recorded:
 #  drawn by the railways of the day, the Kharkov-Nikolaev line (1873) to Dolinskaya and the Catherine Railway (1884) by Krivoy
 #  Rog; only the year is shown, so the days are ours. His dot comes onto the map, and his dot goes, while that part of the map
 #  is off the picture. The line goes once they are there, as his own lines do: the owner, Dec 18, "when the Rebbe family goes
 #  to Yekaterinoslav, why do you keep the line there?")
 'others': [dict(places={'Nikolaev': (31.99, 46.97), 'Dolinskaya': (32.763, 48.11), 'Krivoy Rog': (33.39, 47.91), 'Yekaterinoslav': (35.04, 48.46)},
                 legs=[dict(a='Nikolaev', b='Yekaterinoslav', mode='rail', via=['Dolinskaya', 'Krivoy Rog'], dep='1909-04-01T00:00', arr='1909-08-01T00:00')],
                 line_until='1909-08-20T00:00', **{'from': '1900-01-01T00:00', 'until': '1915-02-01T00:00'})],
 # (on to the histalkus, Beis Nissan 5680)
 'end': '1920-03-21T12:00',
 'route_fade': (0.6, 0.8), 'fade_last': True,
 'heb_sunset': True,
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.0,
 'spans': [('1882-09-26T12:00', '1893-09-11T06:00', 3.4), ('1893-09-11T06:00', '1893-09-11T18:00', 1.0),
           ('1893-09-11T18:00', '1897-09-10T06:00', 2.2), ('1897-09-10T06:00', '1897-09-10T18:00', 1.0),
           ('1897-09-10T18:00', '1897-09-12T06:00', 0.6), ('1897-09-12T06:00', '1897-09-12T18:00', 1.0),
           ('1897-09-12T18:00', '1897-09-14T06:00', 0.6), ('1897-09-14T06:00', '1897-09-14T18:00', 1.0),
           ('1897-09-14T18:00', '1902-04-18T06:00', 6.4), ('1902-04-18T06:00', '1902-04-18T18:00', 1.0),
           ('1902-04-18T18:00', '1909-03-01T00:00', 4.0), ('1909-03-01T00:00', '1909-09-01T00:00', 4.2),
           # (out to the war in the first half of 1915, then the advance at a steady pace, in 10-day pieces as in ru1915)
           ('1909-09-01T00:00', '1915-03-01T00:00', 4.4), ('1915-03-01T00:00', '1915-07-10T00:00', 4.2)] +
          [(f'1915-{a}T00:00', f'1915-{b}T00:00', 8.0 / 9) for a, b in zip(['07-10', '07-20', '07-30', '08-09', '08-19', '08-29', '09-08', '09-18', '09-28'],
                                                                            ['07-20', '07-30', '08-09', '08-19', '08-29', '09-08', '09-18', '09-28', '10-08'])] +
          [('1915-10-08T00:00', '1915-10-20T00:00', 3.0), ('1915-10-20T00:00', '1915-10-24T11:00', 0.8),
           # (in Orel: the camera comes in with him, and the caption once it is still)
           ('1915-10-25T19:00', '1915-10-26T00:00', 0.8), ('1915-10-26T00:00', '1915-10-27T06:00', 0.8), ('1915-10-27T06:00', '1915-11-02T08:00', 1.4),
           ('1915-11-02T08:00', '1915-11-02T14:00', 0.4),
           ('1915-11-03T10:00', '1915-11-04T00:00', 1.0), ('1915-11-04T00:00', '1920-03-21T06:00', 3.6)],
 # (the fast captions held or ridden longer, to about 3.3 words a second: the owner, Dec 18, "why do they go by so fast?")
 'holds': [('1882-09-26T12:00', 1.6), ('1893-09-11T12:00', 3.0), ('1897-09-10T12:00', 2.6), ('1897-09-12T12:00', 5.7),
           ('1897-09-14T12:00', 2.0), ('1902-04-18T12:00', 3.0), ('1915-10-24T11:00', 1.0), ('1915-10-28T12:00', 2.6),
           ('1915-11-03T12:00', 2.0), ('1920-03-21T12:00', 4.4)],
 'captions': [
  dict(text="Eleven years after the Rebbe Maharash's histalkus, the Rebbe Rashab fully accepts the nesius", **{'from': '1893-09-11T06:00', 'to': '1893-09-11T18:00'}),
  dict(text='The Frierdiker Rebbe marries Rebbetzin Nechama Dina in Lubavitch', **{'from': '1897-09-10T06:00', 'to': '1897-09-10T18:00'}),
  dict(text='During the sheva brachos of the Frierdiker Rebbe, the Rebbe Rashab announces that he is founding a yeshiva in Lubavitch: Tomchei Tmimim', **{'from': '1897-09-12T06:00', 'to': '1897-09-12T18:00'}),
  dict(text='He chooses its first 18 talmidim', **{'from': '1897-09-14T06:00', 'to': '1897-09-14T18:00'}),
  dict(text='The Rebbe is born in Nikolaev to Reb Levi Yitzchak and Rebbetzin Chana', **{'from': '1902-04-18T06:00', 'to': '1902-04-18T18:00'}),
  dict(text='Reb Levi Yitzchak becomes Rav of Yekaterinoslav, and the family moves there', **{'from': '1909-03-01T00:00', 'to': '1909-09-01T00:00'}),
  # (as he sets out, over the way to Orel: the owner, Dec 18, "show the caption as the journey begins, not show the caption
  #  and only then show the journey")
  dict(text='With the German army approaching, the Rebbe Rashab leaves Lubavitch with his family, the Frierdiker Rebbe among them', **{'from': '1915-10-24T11:00', 'to': '1915-10-25T19:00'}),
  dict(text='The community of Rostov invites him to live there, and he accepts', **{'from': '1915-10-27T06:00', 'to': '1915-11-02T08:00'}),
  dict(text='He arrives in Rostov, and settles there', **{'from': '1915-11-03T10:30', 'to': '1915-11-04T00:00'}),
  dict(text='Beis Nissan: histalkus of the Rebbe Rashab in Rostov, where he is buried', **{'from': '1920-03-21T06:00', 'to': '1920-03-22T00:00'}),
 ],
 # (the camera: on Lubavitch, as maharash leaves it, until 1915; out to the war for the summer's advance; out of it, as
 # the army nears, (Dec 18) wide over the way to Orel as he leaves, the caption over the ride; in on Orel once there; wide over
 # the way to Rostov before he leaves, in on Rostov as he comes to it (these moves quicker than usual: at the usual pace the
 # long zoom out to Orel-Rostov and back in overlapped and never went out); then close on Rostov to the end, as the map
 # ends just south of it and the camera, kept on the map, would leave Rostov under the caption from further out. No camera
 # move under a caption, and none of the names round Lubavitch stands under the date: Dvinsk did in a wider view of the
 # way to Orel, and went at the join)
 'views': {'lub': (29.4, 54.5, 31.8, 55.7, 2.0), 'war': (22.35, 51.32, 32.95, 56.58),
           # (Orel on the left of the picture, so the line from Lubavitch, up now till Rostov, comes in from the left edge below the
           #  date: with Orel in the middle it stood behind the date's text the 8 s he is there)
           'orel': (37.2, 52.4, 39.0, 53.6, 2.1),
           # (Nikolaev for the Rebbe's birth, Yekaterinoslav for the family's move there: the owner, Dec 16, "Why didn't you go to
           #  by where the Rebbe is born and when the family moved when father became rabbi")
           'nik': (30.6, 46.2, 33.4, 47.6, 1.8), 'yek': (33.9, 47.95, 36.2, 49.15, 2.1), 'ny': (31.3, 46.35, 35.7, 48.95),
           # (out wide on the way from Lubavitch to Nikolaev, and from Yekaterinoslav to the war: a close camera sweeping the
           #  whole way took 9-10 s; the second far enough east that Galicia, where the war comes onto the map on 1 March 1915,
           #  is off the picture then)
           'swide': (30.4, 50.3, 32.6, 51.5, 1.0), 'ewide': (31.9, 50.6, 34.1, 51.8, 1.3), 'rostov': (38.3, 46.9, 41.0, 48.1, 2.5),
           # (1915, wide over each part of the move before he sets out and still while he goes, in on Orel once he is there and
           #  on Rostov as he comes to it: the owner, Dec 18, of 1924, "It should be more zoomed out and show him going from
           #  Rostov to Leningrad", and "only zoom in, you know, once he approaches and gets there". 'lo': Lubavitch to Orel;
           #  'or': Orel to Rostov, Lubavitch just off the top so its name is not under the date)
           'lo': (30.4, 52.4, 36.8, 55.4), 'or': (34.9, 47.0, 40.6, 53.0, 0.72),
           # (the whole move in one picture, Lubavitch to Rostov, from before he sets out until he is there; no going in on Orel:
           #  the owner, Dec 19, "it should be one journey Lubavitch to rostov with the whole journey in frame whole time")
           'move': (29.8, 46.6, 41.2, 55.6)},
 'camera': [('1882-09-26T12:00', 'lub'), ('1900-01-01T00:00', 'swide', 0.5), ('1902-04-18T06:00', 'nik', 1.0), ('1909-03-01T00:00', 'ny', 1.0),
            ('1913-09-01T00:00', 'ewide', 0.5), ('1915-07-10T00:00', 'war', 1.0),
            ('1915-10-08T00:00', 'war', 0.0), ('1915-10-20T00:00', 'move', 1.0),
            ('1915-11-04T00:00', 'rostov', 1.0, 2.0)],
 # (his dot stays in Lubavitch while the camera is away at Nikolaev and Yekaterinoslav: not pulled back to it then)
 'safe_at': [('1897-09-14T18:00', '1915-07-10T00:00', (-9, -9, 10, 10))],
 'cut_min': 20,
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 3.0, 'fit': (0.8, 0.78),
 'country_middle': False,
 # (Lutzk: left standing on the bottom edge through the summer's war view once the camera went wide over the way to Orel)
 'towns_hide': ['Stockholm', 'Lutzk'],
 # (the names of 1915: GERMAN EMPIRE and AUSTRIA-HUNGARY at the w1915 map's spots; RUSSIAN EMPIRE where the pieces before have it)
 'labels_hide': ['RUSSIAN EMPIRE', 'PRUSSIA', 'AUSTRIA', 'GALICIA'],   # (GALICIA, a province of Austria-Hungary, made it look like a country of its own in the 1915 war view: the owner, Dec 19)
 # (RUSSIAN EMPIRE where the pieces before have it, east of Lubavitch toward Smolensk, through the war view (upper right of
 #  the Russian land) and the wide view of the way to Orel (top middle, above his line), which both show it; then, while the
 #  camera is in on Orel and it is off the picture, over to the east of the way to Rostov, for the wide view of that, in four
 #  glides of 0.8 s round the east of the Orel picture, every step off it (checked frame by frame): the owner, Dec 16, "the
 #  Russian Empire label jumps", and Dec 18, on the wide views. Its old moves, to the south-west for the war view and to the
 #  east in October 1915, glided across the picture once the way to Orel was shown wide)
 # (RUSSIAN EMPIRE east of Lubavitch, toward Smolensk, at the top right of the close picture of Lubavitch that runs from the
 #  Tzemach Tzedek's last years through maharash to rashab's first: the owner, Dec 18, "why do I never see the words Russian
 #  Empire, like, ever?" Where it stood, past Moscow's way, it was never on these pictures)
 # (Dec 19: and while the camera is in the south, with the Rebbe's family at Nikolaev and Yekaterinoslav, east of Nikolaev,
 #  in the middle of the part of the empire on those pictures; each spot handed over while both are off the picture)
 'labels_add': [('RUSSIAN EMPIRE', 33.55, 55.83, '1882-09-26T00:00', [], '1898-12-29T02:00'),
                ('RUSSIAN EMPIRE', 32.5, 47.68, '1899-02-03T03:00', [], '1914-05-07T06:00'),
                ('RUSSIAN EMPIRE', 33.55, 55.83, '1914-06-22T09:00', [('1915-10-28T12:08', 42.5, 55.0), ('1915-10-28T12:24', 46.0, 53.0),
                                                                              ('1915-10-28T12:32', 42.5, 51.0), ('1915-10-28T12:41', 40.6, 51.0)]),
                ('GERMAN EMPIRE', 21.395, 54.351, '1882-09-26T00:00'), ('AUSTRIA-HUNGARY', 22.601, 48.601, '1882-09-26T00:00'),
                ('T’CHUM HAMOSHAV', 30.1, 51.2, '1882-09-26T00:00', [], '1915-08-19T00:00')],
 # (the T'chum ends in effect on 19 August 1915, when, the war having driven Jews east in their hundreds of thousands, the
 #  Ministry of the Interior lets them live in the towns outside it (Wikipedia, Pale of Settlement; formally abolished only in
 #  1917): its outline and name go then, as the front comes east (the owner, Dec 16: "make the pale disappear when it was de
 #  facto gone"; design/README.md had it so for the 1915 map)
 # (back on its real day after a day at 1 Jan 1915: the owner, Dec 19, "The tchum was still enforced in full force till August")
 'pale': 'out/w1813_pale.json', 'labels_style': {'T’CHUM HAMOSHAV': 'pale'}, 'pale_end': '1915-08-19',
 'pale_fixed': True,
 'key': ['Lubavitch', 'Rostov'],
 # (the Chabad capital, drawn biggest: Lubavitch, then Rostov from when he settles there)
 'hq': [('1882-09-26T00:00', 'Lubavitch'), ('1915-11-03T10:00', 'Rostov')],
 'importance': ['Lubavitch', 'Rostov', 'Orel'],
 'tiers': {'Nikolaev': 'mid', 'Yekaterinoslav': 'mid', 'Lubavitch': 'mid', 'Liozna': 'mid', 'Vitebsk': 'mid', 'Liadi': 'mid', 'Moscow': 'mid', 'Peterburg': 'mid'},
 'small': ['Orel'],
}
