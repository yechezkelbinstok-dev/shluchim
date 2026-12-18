# The Rebbe Maharash, 1866-1882: the film's fourth piece, one continuous shot on the w1813 map, as the pieces before.
# It opens on tzemach_tzedek's last picture, Yud-Gimmel Nissan 5626 in Lubavitch: the Tzemach Tzedek's dot there becomes the
# Rebbe Maharash's ('carry'; tzemach_tzedek lets its last line go, 'fade_last', so no line comes over).
# Only the journeys that matter (the owner, Dec 15: "The only travels that should be shown are necessary ones"): none here.
# His trips in these years (France 1868, Peterburg 1869 and other years, the spas abroad; chabad.org, "A Basic Timeline of
# Rabbi Shmuel's Life", Chabadpedia) are not of the kind the film shows (no flight, no arrest, no last journey), and he did
# not go to the Rebbe Rashab's wedding in Avrutch: his health kept him home, he went with the party a little way out of
# Lubavitch and came back (Chabadpedia; A Chassidisher Derher). So his dot stays in Lubavitch: a 'stay' leg (journey.py).
# Captions: the approved timeline (data/history-lives.json, entries 33-36), word for word.
# Days:
#   1866: he takes on the nesius (the timeline gives only the year: the date shows only the year).
#   11 Elul 5635 (Shabbos, 11 Sep 1875): the Rebbe Rashab's wedding in Avrutch (the timeline's day).
#   12 Tammuz 5640 (21 June 1880): the Frierdiker Rebbe born in Lubavitch.
#   13 Tishrei 5643 (Tuesday 26 Sep 1882): histalkus in Lubavitch, buried beside the Tzemach Tzedek.
# Inputs to build first (in the work folder): tzemach_tzedek built, with CLIP=tzemach_tzedek node lastnames.js
# (out/tzemach_tzedek_clip.json and _lastnames.json, for 'carry').

JOURNEY = {
 'canvas': 'w1813', 'north_up': True, 'sharp': 1.25, 'simplify': 0.4, 'smooth': 2,
 # (the camera kept to the map's height when this piece was made: w1813 grew 400 px south later, extend_south.py)
 'clamp_h': 2656,
 'tint': {'Russian Empire': '#b9d2ac', 'Polish-Lithuanian Commonwealth': '#f1d0c2', 'Duchy of Warsaw': '#f1d0c2', 'Austria': '#efe0b4',
          'Kingdom of Prussia': '#c9d7ec', 'Duchy of Courland': '#e4e4d2', 'Kingdom of Sweden': '#e6dcef', 'Principality of Moldavia': '#e2d4ea',
          'Ottoman Empire': '#dccbe8', 'Crimean Khanate': '#e6d8c4',
          'Kingdom of Saxony': '#e6dcef', 'Kingdom of Bavaria': '#f1d0c2', 'Free City of Krakow': '#e4e4d2'},
 'networks': {'wagon': [('../roads/gare_main.geojson', 1.0)]},
 'box': (22, 50, 40, 61),
 'places': {'Lubavitch': (30.956, 54.833)},
 'start': '1866-03-29T12:00',
 # (the film's join: tzemach_tzedek's last picture, his dot in Lubavitch; no line on it)
 'carry': {'clip': 'tzemach_tzedek', 'hold': 0.6, 'fade': 1.2},
 'full_dates': [('1866-03-28T23:00', '1866-03-30T00:00'), ('1875-09-10T23:00', '1875-09-11T19:00'),
                ('1880-06-20T23:00', '1880-06-21T19:00'), ('1882-09-25T23:00', '1882-09-27T00:00')],
 'legs': [
  # (no journey: in Lubavitch all along)
  dict(a='Lubavitch', b='Lubavitch', mode='stay', dep='1866-03-29T12:00', arr='1866-03-29T12:00'),
 ],
 # (on to the histalkus, Yud-Gimmel Tishrei 5643)
 'end': '1882-09-26T12:00',
 'route_fade': (0.6, 0.8), 'fade_last': True,
 'heb_sunset': True,
 'stay': (0.15, 0.08), 'speed': 420, 'cam_speed': 450, 'passes': 8, 'ramp': 0.4, 'run_floor': 0.7, 'tail': 3.0,
 # (Yud-Gimmel Nissan held as the Tzemach Tzedek's clip leaves it; then the years between the captions, and each caption as
 # long as it takes to read it, as in tzemach_tzedek)
 'spans': [('1866-03-29T12:00', '1866-05-01T00:00', 1.8), ('1866-05-01T00:00', '1866-08-01T00:00', 4.2),
           ('1866-08-01T00:00', '1875-09-11T06:00', 3.6), ('1875-09-11T06:00', '1875-09-11T18:00', 1.0),
           ('1875-09-11T18:00', '1880-06-21T06:00', 2.8), ('1880-06-21T06:00', '1880-06-21T18:00', 1.0),
           ('1880-06-21T18:00', '1882-09-26T06:00', 2.6)],
 'holds': [('1866-03-29T12:00', 1.6), ('1875-09-11T12:00', 2.8), ('1880-06-21T12:00', 3.0), ('1882-09-26T12:00', 4.0)],
 'captions': [
  dict(text="The Rebbe Maharash, the Tzemach Tzedek's youngest son, takes on the nesius in Lubavitch", **{'from': '1866-05-01T00:00', 'to': '1866-08-01T00:00'}),
  dict(text='The Rebbe Rashab marries Rebbetzin Shterna Sarah in Avrutch', **{'from': '1875-09-11T06:00', 'to': '1875-09-11T18:00'}),
  dict(text="The Frierdiker Rebbe is born in Lubavitch, the Rebbe Rashab's only son", **{'from': '1880-06-21T06:00', 'to': '1880-06-21T18:00'}),
  dict(text='Yud-Gimmel Tishrei: histalkus of the Rebbe Maharash in Lubavitch, at 48. He is buried in Lubavitch, beside the Tzemach Tzedek in his ohel', **{'from': '1882-09-26T06:00', 'to': '1882-09-27T00:00'}),
 ],
 # (the camera: where tzemach_tzedek leaves it, on Lubavitch, all along)
 'views': {'lub': (29.4, 54.5, 31.8, 55.7, 2.0)},
 'camera': [('1866-03-29T12:00', 'lub')],
 'cut_min': 20,
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 3.0, 'fit': (0.8, 0.78),
 'country_middle': False,
 'towns_hide': ['Stockholm'],
 'labels_hide': ['RUSSIAN EMPIRE'],
 # (RUSSIAN EMPIRE east of Lubavitch, toward Smolensk, at the top right of the close picture of Lubavitch that runs from the
 #  Tzemach Tzedek's last years through maharash to rashab's first: the owner, Dec 18, "why do I never see the words Russian
 #  Empire, like, ever?" Where it stood, past Moscow's way, it was never on these pictures)
 'labels_add': [('RUSSIAN EMPIRE', 33.55, 55.83, '1866-03-29T00:00'),
                ('T’CHUM HAMOSHAV', 30.1, 51.2, '1866-03-29T00:00')],
 'pale': 'out/w1813_pale.json', 'labels_style': {'T’CHUM HAMOSHAV': 'pale'},
 'pale_fixed': True,
 'key': ['Lubavitch'],
 # (the Chabad capital, drawn biggest: Lubavitch)
 'hq': [('1866-03-29T00:00', 'Lubavitch')],
 'importance': ['Lubavitch'],
 'tiers': {'Lubavitch': 'mid', 'Liozna': 'mid', 'Vitebsk': 'mid', 'Liadi': 'mid', 'Moskva': 'mid', 'Peterburg': 'mid'},
}
