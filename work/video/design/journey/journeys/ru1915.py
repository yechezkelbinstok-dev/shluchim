# The Rebbe Rashab leaves Lubavitch for Rostov, 16-26 Cheshvan 5676 (24 Oct - 3 Nov 1915), as one continuous shot.
# Source: veyadata route move1915 (the Frierdiker Rebbe's own account, written in Rostov in Adar I 5676): on Sunday 16 Cheshvan
# at 11 they leave Lubavitch by wagon for Rudnia station and take a slow train, about 29 hours, to Orel, arriving the next day at
# 7 in the evening; eight days in Orel at Reb Dovid Fradkin's; on 20 Cheshvan the invitation from Rostov's community; on Tuesday
# 25 Cheshvan the express straight to Rostov, arriving Wednesday 26 Cheshvan at 10 in the morning (Chabadpedia and the stamp in
# the Rebbe Rashab's passport say 28 Cheshvan; the clip follows his son's account). Hours not given (the wagon ride's end, the
# express's departure) are worked out from these and marked so below.
# It opens on 10 July 1915 and shows the German and Austrian advance of that summer, day by day, until the front stops in
# October (about 8 s; out/zones1915.bin from zones1915.py: our trace of the owner's "World War I Every Day" video, kept to the
# Russian Empire's borders, ending exactly on the October front, and timed to the days the towns fell); then the trip. The first
# caption is up from the start (the army approaching is what the advance shows); only the year is shown until he sets out.
# The front: work/history/front_1915_autumn.json (late Oct 1915 to June 1916), German- and Austrian-occupied land hatched.
# Railways: Natural Earth (today's lines; these ones date from the 1860s: Vitebsk-Smolensk-Roslavl-Bryansk-Orel and
# Orel-Kursk-Kharkov-Azov). Captions: only the approved steps of vey-route-move1915.
JOURNEY = {
 'canvas': 'w1915', 'north_up': True, 'sharp': 1.25, 'simplify': 0.4, 'smooth': 2,
 'tint': {'Russian Empire': '#b9d2ac', 'German Empire': '#c9d7ec', 'Austria-Hungary': '#efe0b4', 'Held by Germany': '#c9d7ec',
          'Held by Austria-Hungary': '#efe0b4', 'Held by Russia': '#b9d2ac', 'Kingdom of Romania': '#e6dcef'},
 'networks': {'rail': [('../ne_roads/rail_ru.geojson', 1.0)]}, 'box': (24, 44, 46, 58.5),
 'places': {'Lubavitch': (30.9564, 54.8334), 'Rudnia': (31.10, 54.94), 'Smolensk': (32.045, 54.782), 'Roslavl': (32.86, 53.95),
            'Bryansk': (34.36, 53.25), 'Orel': (36.07, 52.97), 'Kursk': (36.19, 51.73), 'Kharkov': (36.23, 49.99), 'Rostov': (39.72, 47.23)},
 'unlabelled': ['Rudnia', 'Smolensk', 'Roslavl', 'Bryansk', 'Kursk', 'Kharkov'],
 'through': ['Rudnia'],
 'start': '1915-07-10T00:00',
 'year_until': '1915-10-24T11:00',      # only the year is shown until he sets out (the summer's advance), then the full date
 'zones': {'bin': 'zones1915', 'style': 'occupied', 'day0': '1915-07-10'},      # out/zones1915.bin: run zones1915.py first
 # the advance at a steady pace (in 10-day pieces, so the date keeps one speed through it)
 'spans': [(f'1915-{a}T00:00', f'1915-{b}T00:00', 8.0 / 9) for a, b in zip(['07-10', '07-20', '07-30', '08-09', '08-19', '08-29', '09-08', '09-18', '09-28'],
                                                                       ['07-20', '07-30', '08-09', '08-19', '08-29', '09-08', '09-18', '09-28', '10-08'])],
 'legs': [
  dict(a='Lubavitch', b='Rudnia', mode='wagon', dep='1915-10-24T11:00', arr='1915-10-24T13:30'),          # arrival hour worked out
  dict(a='Rudnia', b='Orel', mode='rail', via=['Smolensk', 'Roslavl', 'Bryansk'], dep='1915-10-24T14:00', arr='1915-10-25T19:00'),
  dict(a='Orel', b='Rostov', mode='rail', via=['Kursk', 'Kharkov'], dep='1915-11-02T14:00', arr='1915-11-03T10:00'),  # departure hour worked out
 ],
 'holds': [('1915-07-10T00:00', 1.5), ('1915-10-24T11:00', 1.0), ('1915-10-28T12:00', 2.5)],     # short: no idle wait before he sets out or in Orel
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.5,
 'captions': [
  dict(text='With the German army approaching, the Rebbe Rashab leaves Lubavitch with his family, the Frierdiker Rebbe among them', **{'from': '1915-07-10T00:00', 'to': '1915-10-25T21:00'}),
  dict(text='The community of Rostov invites him to come live there, at its expense, and he accepts', **{'from': '1915-10-27T06:00', 'to': '1915-11-02T14:00'}),
  dict(text='He arrives in Rostov, and settles there', **{'from': '1915-11-03T08:00', 'to': '1915-11-04T00:00'}),
 ],
 'views': {'war': (22.35, 51.32, 32.95, 56.58), 'front': (24.0, 52.6, 33.6, 56.4), 'north': (29.8, 52.3, 37.2, 55.6), 'orel': (32.5, 52.4, 38.5, 55.2),
           'south': (34.2, 46.7, 41.0, 53.4), 'rostov': (35.8, 46.4, 41.2, 49.6)},
 'camera': [('1915-07-10T00:00', 'war'), ('1915-10-12T00:00', 'front'), ('1915-10-24T12:00', 'north'), ('1915-10-26T00:00', 'orel'), ('1915-11-02T14:00', 'south', 0),
            ('1915-11-03T06:00', 'rostov')],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 3, 'fit': (0.8, 0.78),
 # (the country names stay where the map puts them, on the part of each country the clip shows: the owner, Dec 14, on GERMAN
 # EMPIRE taken off by the middle-of-the-country rule, its middle being off this map: "it's important there")
 'country_middle': False,
 'key': ['Lubavitch', 'Orel', 'Rostov'], 'importance': ['Lubavitch', 'Rostov', 'Orel'], 'small': ['Orel'],   # Orel: a stop, but no major town, so named like any other town
}
