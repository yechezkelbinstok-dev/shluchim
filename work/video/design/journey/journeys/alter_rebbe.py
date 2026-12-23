# The Alter Rebbe, 1745-1812: the film's first piece, as one continuous shot on the w1745 map (Cliopatria's 1745, with the
# partitions of Poland-Lithuania and the other changes of these years on their days: dated_clio.py).
# Captions: the approved timeline (data/history-lives.json, entries 1-22), word for word; two more of ours on the partitions,
# which the map shows (the owner, Dec 14: "full permission to put captions that you choose in. I can just fix them later").
# Dates: the year alone between the events, the full date only around the ones whose day is known; the month alone where only
# the month is (the trip to Mohilev, 1777-78; the way home from Peterburg, December 1798).
# Places and days:
#   veyadata routes azr_arrests (1798-1801) and azr1812 (the flight; Piena moved to the village's place in OSM, 51.0724 N
#   35.9146 E, 27 km west of veyadata's point); data/history-records.json for the rest: the wedding in Vitebsk (vey-e4362),
#   Mezritch (cap-azr-mezritch), Horodok for Yud-Tes Kislev 5537, the gathering about three days (e3929), Mohilev on the
#   Dniester, setting out early in Iyar 5537 (e3934), Minsk, a week there (e4369), Slavita (e4371), Liadi on 14 Av 5561 after
#   four days on the road from Peterburg (e4373), Piena and Haditch (e4205). Chabadpedia: Lubavitch at nine, about two years.
#   Back in Liozna in Shevat 5538 after the 1777 trip. The second arrest: left Liozna 24 Tishrei 5561, in Peterburg 28 Tishrei
#   (the book "Admur HaZaken").
# Not known, so worked out (and the date then shows only the year, or the month): the days of the trips of 1754, 1764-65,
# 1767, 1774 and 1777-78, and of the way home in December 1798; the hours of every trip.
# The roads: the 1812 flight on its roads of the time (flight1812/roads1812.geojson, from route1812_roads.json, the 1820s
# post roads), its last two legs and all the earlier trips as plain lines between the places (their roads are not known).
# Inputs to build first (in the work folder): python3 -I zones1812.py; python3 -I pale_dated.py w1745 <repo>/data/history-pale-provinces-1897.geojson
JOURNEY = {
 'canvas': 'w1745', 'north_up': True, 'sharp': 1.25, 'simplify': 0.4, 'smooth': 2,
 'tint': {'Russian Empire': '#b9d2ac', 'Polish-Lithuanian Commonwealth': '#f1d0c2', 'Duchy of Warsaw': '#f1d0c2', 'Austria': '#efe0b4',
          'Kingdom of Prussia': '#c9d7ec', 'Duchy of Courland': '#e4e4d2', 'Kingdom of Sweden': '#e6dcef', 'Principality of Moldavia': '#e2d4ea',
          'Ottoman Empire': '#dccbe8', 'Crimean Khanate': '#e6d8c4',
          # (the land the French hold in 1812 in the colour and hatching of the 1812 clip, flight1812/flight.html)
          'occupied:France': '#b6c4ea'},
 # (out/zones1812.bin: run zones1812.py first)
 'zones': {'bin': 'zones1812', 'day0': '1812-06-23', 'land': ['Russian Empire'], 'occ': {1: 'France'}, 'hatch_z': 1.1, 'smooth': True},
 # (his journeys by wagon along the roads of the 1820s atlas of the Russian Empire (Imperiia, GARE_roads: main, provincial,
 # district post roads and carriage roads), the shortest way on them, as in mit: the oldest road map of the region at hand; the
 # roads of the 1770s-90s were much the same post roads, but which one he took is not known. Before, plain lines bent through
 # points of ours: the owner, Dec 15, "a LOT of not properly done roads like when he sets out for Israel", "when he is brought
 # to Peterburg your saying that's accurate road???". A plain line only where the atlas has no road or only a long way round.
 # The flight of 1812 ('road') on the same atlas, not the modern roads it was on before.)
 'networks': {'road': [('../roads/gare_main.geojson', 1.0), ('../roads/gare_prov.geojson', 1.05), ('../roads/gare_dist.geojson', 1.1),
                       ('../roads/gare_carr.geojson', 1.3)],
              'wagon': [('../roads/gare_main.geojson', 1.0), ('../roads/gare_prov.geojson', 1.05), ('../roads/gare_dist.geojson', 1.1),
                        ('../roads/gare_carr.geojson', 1.3),
                        # (Vitebsk-Liozna: the atlas has no road between them, so a made-up winding way through real villages stands in, drawn as a road rather than a
                        # straight line: the owner, Dec 15, "Liozna-Vitebsk do fake just make it look like a road as realistic as possible")
                        ('roads_extra/vitebsk_liozna.geojson', 1.0)]}, 'box': (22, 46, 45, 61), 'road_max': 2.0,
 'places': {'Liozna': (30.797, 55.024), 'Lubavitch': (30.956, 54.833), 'Vitebsk': (30.205, 55.19), 'Mezritch': (26.87, 50.65),
            'Vilna': (25.28, 54.687), 'Horodok': (29.983, 55.462), 'Mohilev-Podolsk': (27.79, 48.45), 'Minsk': (27.561, 53.902),
            'Peterburg': (30.315, 59.939), 'Liadi': (31.197, 54.597),
            'Krasne': (31.4, 54.58), 'Smolensk': (32.045, 54.782), 'Dorogobuzh': (33.302, 54.914), 'Vyazma': (34.296, 55.211),
            'Mozhaisk': (36.0247, 55.5067), 'Vladimir': (40.41, 56.13), 'Riazan': (39.736, 54.629), 'Sapozhok': (40.689, 53.937),
            'Tambov': (41.452, 52.721), 'Yeletz': (38.503, 52.624), 'Livni': (37.604, 52.426), 'Orel': (36.0785, 52.9651),
            'Kursk': (36.193, 51.73), 'Piena': (35.9146, 51.0724), 'Haditch': (33.99, 50.37),
            # (points the plain lines bend through: no places of his, never named)
            'w-mz1': (29.4, 54.0), 'w-mz2': (28.2, 52.4), 'w-mz3': (27.4, 51.4),
            'w-vn1': (28.4, 54.6), 'w-mh1': (30.0, 53.2), 'w-mh2': (28.9, 51.2), 'w-mh3': (28.1, 49.6),
            'w-mn1': (29.6, 54.35), 'w-pb1': (30.45, 56.6), 'w-pb2': (30.1, 58.2), 'w-hd1': (34.9, 50.85),
            # (Moskva: not a stop, but the roads join there: the old atlas's post road to Vladimir starts some 6 km out of the
            # centre, and without the join the ride went round by Sergiev Posad)
            'w-msk': (37.62, 55.75)},
 'labels': {'Mohilev-Podolsk': 'Mohilev'},
 'start': '1745-09-15T00:00',
 'full_dates': [('1745-09-15T00:00', '1745-09-16T12:00'), ('1760-07-24T00:00', '1760-07-26T00:00'), ('1772-12-14T12:00', '1772-12-17T00:00'),
                ('1773-11-23T12:00', '1773-11-25T00:00'), ('1776-11-29T00:00', '1776-12-02T00:00'), ('1777-05-08T00:00', '1778-02-08T00:00'),
                ('1783-08-11T12:00', '1783-08-13T12:00'), ('1789-09-19T12:00', '1789-09-21T00:00'), ('1796-12-19T12:00', '1796-12-21T00:00'),
                ('1798-05-18T12:00', '1798-05-20T12:00'), ('1798-10-03T12:00', '1798-12-20T00:00'), ('1800-10-12T12:00', '1800-10-18T12:00'),
                ('1800-12-13T12:00', '1800-12-15T12:00'), ('1801-03-22T12:00', '1801-03-25T00:00'), ('1801-07-19T12:00', '1801-07-25T12:00'),
                ('1803-11-19T12:00', '1803-11-21T00:00'), ('1812-06-23T12:00', '1813-01-10T00:00')],
 'month_only': [('1777-05-08T00:00', '1778-02-08T00:00'), ('1798-11-30T00:00', '1798-12-20T00:00')],
 'legs': [
  dict(a='Liozna', b='Lubavitch', mode='wagon', dep='1754-05-01T08:00', arr='1754-05-01T20:00', ride=1.6),
  dict(a='Lubavitch', b='Liozna', mode='wagon', dep='1756-05-01T08:00', arr='1756-05-01T20:00', ride=1.4),
  dict(a='Liozna', b='Vitebsk', mode='wagon', dep='1760-07-20T08:00', arr='1760-07-21T12:00', ride=1.6),
  dict(a='Vitebsk', b='Mezritch', mode='wagon', dep='1764-05-01T08:00', arr='1764-05-20T12:00'),
  dict(a='Mezritch', b='Vitebsk', mode='wagon', dep='1765-11-15T08:00', arr='1765-12-05T12:00'),
  dict(a='Vitebsk', b='Liozna', mode='wagon', dep='1767-04-01T08:00', arr='1767-04-02T12:00', ride=1.4),
  dict(a='Liozna', b='Vilna', trip='1774', mode='wagon', dep='1774-03-05T08:00', arr='1774-03-20T12:00'),
  dict(a='Vilna', b='Liozna', trip='1774', mode='wagon', dep='1774-03-27T08:00', arr='1774-04-10T12:00'),
  dict(a='Liozna', b='Horodok', trip='1776', mode='wagon', via=['Vitebsk'], dep='1776-11-26T08:00', arr='1776-11-28T16:00'),
  dict(a='Horodok', b='Liozna', trip='1776', mode='wagon', via=['Vitebsk'], dep='1776-12-03T08:00', arr='1776-12-05T16:00'),
  dict(a='Liozna', b='Mohilev-Podolsk', trip='1777', mode='wagon', dep='1777-05-10T08:00', arr='1777-06-05T12:00'),
  dict(a='Mohilev-Podolsk', b='Liozna', trip='1777', mode='wagon', dep='1777-06-25T08:00', arr='1778-02-01T12:00'),
  dict(a='Liozna', b='Minsk', trip='1783', mode='wagon', dep='1783-08-02T08:00', arr='1783-08-09T12:00'),
  dict(a='Minsk', b='Liozna', trip='1783', mode='wagon', dep='1783-08-19T08:00', arr='1783-08-26T12:00'),
  # the arrest: taken from Liozna on 24 Tishrei 5559, in the Petropavlovsk fortress on 8 Cheshvan
  # (the ride under the arrest caption, 25 words, 6.3 s, where it took 4: the owner, Dec 18, "why do they go by so fast?")
  dict(a='Liozna', b='Peterburg', mode='wagon', via=['Vitebsk'], dep='1798-10-04T12:00', arr='1798-10-18T12:00', ride=6.3, ease=True),
  dict(a='Peterburg', b='Liozna', mode='wagon', via=['Vitebsk'], dep='1798-12-01T12:00', arr='1798-12-16T12:00'),
  dict(a='Liozna', b='Peterburg', mode='wagon', via=['Vitebsk'], dep='1800-10-13T12:00', arr='1800-10-17T12:00'),
  # (6.6 s on the road: out to the whole of it as he sets out, a moment there, and in on Liadi as he comes to it)
  dict(a='Peterburg', b='Liadi', mode='wagon', via=['Vitebsk'], dep='1801-07-20T08:00', arr='1801-07-24T12:00', ride=6.6, ease=True),
  # 1812: the flight (veyadata azr1812: the days he reached each place; when he left each one, worked out)
  dict(a='Liadi', b='Krasne', trip='1812', mode='road', dep='1812-08-07T14:00', arr='1812-08-09T12:00', ride=1.4),
  dict(a='Krasne', b='Smolensk', trip='1812', mode='road', dep='1812-08-14T06:00', arr='1812-08-15T04:00'),
  dict(a='Smolensk', b='Dorogobuzh', trip='1812', mode='road', dep='1812-08-15T06:00', arr='1812-08-15T22:00'),
  dict(a='Dorogobuzh', b='Vyazma', trip='1812', mode='road', dep='1812-08-16T02:00', arr='1812-08-16T20:00'),
  dict(a='Vyazma', b='Mozhaisk', trip='1812', mode='road', dep='1812-08-27T06:00', arr='1812-08-30T12:00'),
  dict(a='Mozhaisk', b='Vladimir', trip='1812', mode='road', dep='1812-09-02T06:00', arr='1812-09-15T12:00'),
  dict(a='Vladimir', b='Riazan', trip='1812', mode='road', dep='1812-09-30T06:00', arr='1812-10-07T12:00'),
  dict(a='Riazan', b='Sapozhok', trip='1812', mode='road', dep='1812-10-14T06:00', arr='1812-10-18T12:00'),
  dict(a='Sapozhok', b='Tambov', trip='1812', mode='road', dep='1812-10-19T06:00', arr='1812-10-21T12:00'),
  dict(a='Tambov', b='Yeletz', trip='1812', mode='road', dep='1812-10-22T06:00', arr='1812-10-25T12:00'),
  dict(a='Yeletz', b='Livni', trip='1812', mode='road', dep='1812-10-26T06:00', arr='1812-10-27T12:00'),
  dict(a='Livni', b='Orel', trip='1812', mode='road', dep='1812-10-28T06:00', arr='1812-10-30T12:00'),
  dict(a='Orel', b='Kursk', trip='1812', mode='road', dep='1812-10-30T12:00', arr='1812-11-03T12:00'),
  dict(a='Kursk', b='Piena', trip='1812', mode='wagon', dep='1812-11-19T08:00', arr='1812-11-20T12:00'),
  # (his body, to Haditch for burial: the date stays on 24 Teves, stop_date; the line and his dot in grey, the owner, Dec 15)
  dict(a='Piena', b='Haditch', trip='1812', col='#6b6661', mode='wagon', dep='1812-12-28T08:00', arr='1813-01-02T12:00'),
 ],
 # (each of his trips is its own: its line goes a second after he gets there, so the lines of sixty years don't pile up
 # round Liozna; the flight of 1812, Liadi to Piena and on to Haditch, is one trip, its line there until the end)
 # (a short there and back is one trip, 'trip': its line stays until he is home, and the way home goes back along it:
 #  Mohilev, Minsk, Vilna, Horodok; the owner, Dec 18. Not where he stays a while: the arrest of 1798 ("that's different
 #  because he's there for a while"), nor Lubavitch, Vitebsk and Mezritch, where he lived or learned for years)
 'route_fade': (0.6, 0.8),
 'through': ['Orel'],
 'spans': [('1745-09-16T12:00', '1754-04-20T00:00', 5.2), ('1754-04-20T00:00', '1754-05-01T08:00', 1.4), ('1754-05-01T20:00', '1754-06-01T00:00', 2.2),
           ('1754-06-01T00:00', '1756-05-01T08:00', 1.2), ('1756-05-01T20:00', '1760-07-20T08:00', 1.8),
           ('1760-07-26T00:00', '1764-04-20T00:00', 3.6), ('1764-04-20T00:00', '1764-05-01T08:00', 1.2), ('1764-05-20T12:00', '1764-08-01T00:00', 1.0),
           ('1764-08-01T00:00', '1765-11-15T08:00', 1.2), ('1765-12-05T12:00', '1767-04-01T08:00', 1.0), ('1767-04-02T12:00', '1767-09-01T00:00', 2.6),
           ('1767-09-01T00:00', '1770-03-01T00:00', 1.5), ('1770-03-01T00:00', '1770-12-01T00:00', 4.9), ('1770-12-01T00:00', '1772-02-01T00:00', 4.6),
           ('1772-02-01T00:00', '1772-07-01T00:00', 3.3), ('1772-07-01T00:00', '1772-08-05T00:00', 1.0), ('1772-08-05T00:00', '1772-10-15T00:00', 2.4),
           ('1772-10-15T00:00', '1772-12-14T12:00', 1.4), ('1772-12-17T00:00', '1773-11-23T12:00', 3.4), ('1773-11-25T00:00', '1774-03-05T08:00', 0.8),
           ('1774-03-20T12:00', '1774-03-27T08:00', 0.6), ('1774-04-10T12:00', '1776-11-26T08:00', 1.8), ('1776-11-28T16:00', '1776-12-03T08:00', 1.2),
           ('1776-12-05T16:00', '1777-05-08T00:00', 3.0), ('1777-05-08T00:00', '1777-05-10T08:00', 1.0),
           ('1777-06-05T13:00', '1777-06-25T08:00', 4.8),
           ('1778-02-01T12:00', '1783-08-02T08:00', 2.0), ('1783-08-09T12:00', '1783-08-19T08:00', 1.4),
           ('1783-08-26T12:00', '1788-01-01T00:00', 1.5), ('1788-01-01T00:00', '1789-01-01T00:00', 7.0), ('1789-01-01T00:00', '1789-09-19T12:00', 0.9),
           ('1789-09-21T00:00', '1793-01-15T00:00', 5.8), ('1793-01-15T00:00', '1795-11-01T00:00', 4.0), ('1795-11-01T00:00', '1796-12-19T12:00', 1.0),
           ('1796-12-21T00:00', '1798-05-18T12:00', 4.8), ('1798-05-20T12:00', '1798-10-03T12:00', 1.0), ('1798-10-03T12:00', '1798-10-04T12:00', 1.6),
           # (in prison: the days run by evenly under the vision, from the day he is in the fortress to Yud-Tes Kislev; the owner,
           # Dec 15: "who said that the Maggid and the Baal Shem Tov told him that one day before he was released? ... have it as the
           # date moves throughout his 53 days")
           ('1798-10-18T12:00', '1798-10-28T00:00', 4.0), ('1798-10-28T00:00', '1798-11-25T00:00', 9.4),
           ('1798-11-25T00:00', '1798-11-27T06:00', 1.2), ('1798-11-27T06:00', '1798-11-28T12:00', 1.4), ('1798-11-28T12:00', '1798-12-01T12:00', 0.6),
           ('1798-12-16T12:00', '1800-10-12T12:00', 1.6), ('1800-10-12T12:00', '1800-10-13T12:00', 1.4), ('1800-10-17T12:00', '1800-12-13T12:00', 3.6),
           ('1800-12-15T12:00', '1801-03-22T12:00', 1.0), ('1801-03-25T00:00', '1801-07-19T12:00', 6.5), ('1801-07-19T12:00', '1801-07-20T08:00', 0.6),
           ('1801-07-25T12:00', '1803-11-19T12:00', 1.6), ('1803-11-21T00:00', '1812-06-01T00:00', 2.4), ('1812-06-01T00:00', '1812-06-23T18:00', 1.0),
           # (the crossing of the Niemen at Kovno, its first night and day at a walk; from then on the clock's pace in 1812 is one
           # smooth curve, the same while he travels and while he stays: PACE1812 below)
           ('1812-06-23T18:00', '1812-06-25T00:00', 1.8)],
 # (each caption up about as long as it takes to read, no longer: the owner, Dec 15, "a lot of the captions are on for too long")
 # (and none faster than about 3.3 words a second: the owner, Dec 18, "why do they go by so fast? ... take a little bit more time")
 'holds': [('1745-09-15T12:00', 8.4), ('1760-07-25T12:00', 2.6), ('1772-08-05T00:00', 1.2), ('1772-12-15T12:00', 2.9), ('1772-12-16T12:00', 6.2),
           ('1773-11-24T12:00', 4.5), ('1776-11-30T12:00', 3.0), ('1777-06-05T12:00', 8.0), ('1783-08-12T12:00', 1.6), ('1789-09-20T12:00', 5.8),
           ('1796-12-20T12:00', 2.6), ('1798-05-19T12:00', 10.0), ('1798-10-18T12:00', 1.9),
           # (the Peterburg captions cut down and their holds with them: the owner, Dec 19, "the Alter Rebbe peterburg prison
           #  situation kinda like too long captions ... You can speed up the imprisonment tekufah a bit")
           # (Peterburg, Kislev 5559: the release on 19 Kislev at Minchah; Notkin's three hours, from then until after sunset; the
           # chassidim find him once it is Chof Kislev)
           ('1798-11-27T12:30', 3.6), ('1798-11-27T13:45', 8.4), ('1798-11-27T17:00', 6.4),
           ('1800-10-17T12:00', 0.6), ('1800-12-14T12:00', 4.4), ('1801-03-23T20:00', 5.0), ('1801-07-24T12:00', 6.6),
           ('1803-11-20T12:00', 4.6), ('1812-12-27T12:00', 3.8)],
 'stop_date': '1812-12-27T12:00',
 # (the Hebrew date turns at sunset where he is, so the nights of Yud-Tes Kislev, Chof Kislev and Yud Nissan show their own day)
 'heb_sunset': True,
 'stay': (0.3, 0.2), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.4, 'tail': 2.0,
 'captions': [
  dict(text='The Alter Rebbe is born in Liozna to Reb Baruch and Rebbetzin Rivkah; in Mezhibuzh, the Baal Shem Tov tells his talmidim that a neshama chadasha has entered the world', **{'from': '1745-09-15T00:00', 'to': '1745-09-15T16:00'}),
  dict(text='At nine, the Alter Rebbe is sent to Lubavitch to learn under Reb Yissachar Ber', **{'from': '1754-04-20T00:00', 'to': '1754-06-01T00:00'}),
  dict(text='The Alter Rebbe marries Rebbetzin Sterna, daughter of Reb Yehuda Leib Segal of Vitebsk', **{'from': '1760-07-20T08:00', 'to': '1760-07-25T19:00'}),
  dict(text='The Alter Rebbe goes to Mezritch to learn from the Maggid, and stays a year and a half', **{'from': '1764-04-20T00:00', 'to': '1764-08-01T00:00'}),
  dict(text='At 22, the Alter Rebbe is appointed maggid of Liozna', **{'from': '1767-03-20T00:00', 'to': '1767-09-01T00:00'}),
  dict(text='The Maggid gives the Alter Rebbe the task of writing a new Shulchan Aruch', **{'from': '1770-03-01T00:00', 'to': '1770-12-01T00:00'}),
  dict(text='The Alter Rebbe founds Chassidus Chabad', **{'from': '1772-02-01T00:00', 'to': '1772-07-01T00:00'}),
  # (ours: the first partition, which the map shows that day; in the owner's words, Dec 15: conquered, about the region)
  dict(text='Russia conquers Liozna and the land around it', **{'from': '1772-08-04T00:00', 'to': '1772-10-15T00:00'}),
  dict(text='Yud-Tes Kislev: histalkus of the Maggid in Anipoli', **{'from': '1772-12-14T16:00', 'to': '1772-12-15T14:00'}),
  dict(text='His talmidim set up a vaad to lead the chassidim against the Misnagdim, and choose the Alter Rebbe to head it', **{'from': '1772-12-15T14:00', 'to': '1772-12-17T00:00'}),
  dict(text='Dovber, the Mitteler Rebbe, is born in Liozna to the Alter Rebbe and Rebbetzin Sterna', **{'from': '1773-11-23T16:00', 'to': '1773-11-24T15:00'}),
  dict(text='The Alter Rebbe and Reb Mendel Horodoker go to Vilna to make peace with the Vilna Gaon, who refuses to see them', **{'from': '1774-03-01T00:00', 'to': '1774-04-10T12:00'}),
  dict(text="At a gathering in Horodok, the Maggid's talmidim make the Alter Rebbe nasi of the chassidim in Lithuania", **{'from': '1776-11-26T08:00', 'to': '1776-12-03T08:00'}),
  dict(text='The Alter Rebbe sets out for Eretz Yisroel with Reb Mendel Horodoker', **{'from': '1777-05-08T00:00', 'to': '1777-06-05T12:00'}),
  dict(text="At the Ottoman border, Reb Mendel Horodoker and Reb Avraham Kalisker tell him not to continue, but to go back and lead the chassidim in Russia", **{'from': '1777-06-05T12:00', 'to': '1777-06-05T13:00'}),
  dict(text='Reb Mendel goes on with 300 chassidim and settles in Tzfas', **{'from': '1777-06-05T13:00', 'to': '1777-06-25T08:00'}),
  dict(text='At the great vikuach in Minsk, the Alter Rebbe defeats the gedolei haMisnagdim', **{'from': '1783-08-02T08:00', 'to': '1783-08-16T00:00'}),
  dict(text='At the urging of Reb Mendel Horodoker, leader of the chassidim in Russia from Teveria, the Alter Rebbe accepts the nesius', **{'from': '1788-01-01T00:00', 'to': '1789-01-01T00:00'}),
  dict(text="The Tzemach Tzedek is born in Liozna to Rebbetzin Devorah Leah, the Alter Rebbe's daughter, and Reb Shalom Shachna", **{'from': '1789-09-19T18:30', 'to': '1789-09-20T17:30'}),
  # (ours: the second and third partitions)
  dict(text='Russia conquers the rest of White Russia and Lithuania', **{'from': '1793-01-15T00:00', 'to': '1795-11-01T00:00'}),
  dict(text='The Tanya is printed in Slavita', **{'from': '1796-12-19T16:00', 'to': '1796-12-20T15:00'}),
  dict(text="The Misnagdim inform on the Alter Rebbe to the Czarist authorities, accusing him of treason: they claim the tzedakah he sends to the chassidim in Eretz Yisroel is funding the Ottoman Empire, Russia's enemy", **{'from': '1798-05-18T21:00', 'to': '1798-05-19T19:30'}),
  dict(text='The Alter Rebbe is arrested in Liozna and taken to the Petropavlovsk fortress in Peterburg', **{'from': '1798-10-04T00:00', 'to': '1798-10-18T12:00'}),
  dict(text='In his cell, the Baal Shem Tov and the Maggid tell him the arrest came from a kitrug against his teaching Chassidus, and that he should spread it even more', **{'from': '1798-10-28T00:00', 'to': '1798-11-25T12:00'}),
  dict(text='Yud-Tes Kislev: after 53 days in prison, the Alter Rebbe is released', **{'from': '1798-11-26T15:00', 'to': '1798-11-27T13:30'}),
  dict(text='He is brought by mistake to the apartment of Nota Notkin, one of the Misnagdim behind the informing, who rails against Chassidus and against the Alter Rebbe himself', **{'from': '1798-11-27T13:30', 'to': '1798-11-27T14:50'}),
  dict(text='Chof Kislev: the chassidim find him there. Those three hours, he tells them, were harder than all his days in prison', **{'from': '1798-11-27T15:30', 'to': '1798-11-27T19:00'}),
  dict(text='The Alter Rebbe is arrested a second time, on graver charges, and taken to Peterburg', **{'from': '1800-10-13T06:00', 'to': '1800-10-17T12:00'}),
  dict(text='Freed, he is ordered to stay in Peterburg while the Senate decides his case', **{'from': '1800-12-14T00:00', 'to': '1800-12-14T14:30'}),
  dict(text='Czar Paul is assassinated, and the new Czar, Alexander, frees the Alter Rebbe to leave Peterburg', **{'from': '1801-03-23T18:40', 'to': '1801-03-24T06:00'}),
  dict(text='Prince Lubomirski, a Polish nobleman, invites the Alter Rebbe to settle in one of his towns, and the Alter Rebbe chooses Liadi', **{'from': '1801-03-25T00:00', 'to': '1801-07-19T12:00'}),
  dict(text='The prince has houses built in Liadi for the Alter Rebbe and his chassidim, and the Alter Rebbe arrives there with 5,000 chassidim', **{'from': '1801-07-24T12:00', 'to': '1801-07-24T19:00'}),
  dict(text="The Tzemach Tzedek marries Rebbetzin Chaya Mushka, the Mitteler Rebbe's daughter, in Liadi", **{'from': '1803-11-19T12:00', 'to': '1803-11-20T15:00'}),
  dict(text='Napoleon invades Russia. The Alter Rebbe backs the Czar: a French victory, he writes, would make Yidden richer but cut their hearts off from Hashem', **{'from': '1812-06-23T18:00', 'to': '1812-08-01T00:00'}),
  dict(text='As the French close in on Liadi, he flees east with 300 families, having his house burned so nothing of his is left for Napoleon', **{'from': '1812-08-04T00:00', 'to': '1812-08-15T12:00'}),
  dict(text='Chof-Daled Teves: histalkus of the Alter Rebbe on the road, in the village of Piena. He is buried in Haditch', **{'from': '1812-12-27T00:00', 'to': '1813-01-02T12:00'}),
 ],
 'views': {'birth': (26.0, 46.6, 32.2, 55.4, 0.64), 'home': (29.7, 54.32, 31.9, 55.52, 2.2), 'close': (29.78, 54.6, 30.98, 55.35, 3.0),
           'mezritch': (26.0, 50.6, 31.0, 54.6, 0.63), 'wide': (17.0, 48.6, 33.0, 56.6, 0.8), 'anipoli': (26.3, 50.5, 31.3, 54.5, 0.8),
           'vilna': (24.9, 54.0, 31.3, 55.9), 'horodok': (29.6, 54.8, 31.2, 55.8, 2.4), 'mohilev': (26.5, 45.7, 31.5, 55.11, 0.63),
           'minsk': (27.1, 53.5, 31.3, 55.4), 'parts': (17.0, 48.6, 33.0, 56.6, 0.8), 'slavita': (26.3, 50.4, 31.3, 54.4, 0.8),
           'peterburg': (28.8, 53.65, 32.2, 59.95), 'inform': (29.6, 54.865, 31.8, 56.065, 2.2), 'pbclose': (29.4, 59.3, 31.3, 60.5, 2.0), 'liadi': (30.0, 54.0, 32.4, 55.4, 2.2),
           'pbmid': (30.771, 57.268, 30.791, 57.288, 1.7), 'mohclose': (27.78, 47.94, 27.80, 47.96, 1.4),
           'invade': (27.636, 54.810, 27.656, 54.830, 1.7), 'f1': (33.579, 55.236, 33.599, 55.256, 2.0),
           'f2': (38.535, 55.516, 38.555, 55.536, 1.7), 'f3': (37.873, 51.969, 37.893, 51.989, 1.7),
           'end': (33.0, 49.3, 37.4, 51.7)},
 # (the big moves between captions, not under them: out to Mezritch, out wide for 1772, home after the vaad, out to
 # Mohilev in 1777, out for the partitions, in on Peterburg in 1798 and 1800. Under a caption, the names of the towns
 # round Mezritch, Kiev and Pskov slid through its text; each move now ends as its caption comes up (third number 1.0) or
 # starts as the one before goes (0.0), in a longer gap between the two ('spans'))
 'camera': [('1745-09-15T00:00', 'birth'), ('1750-01-01T00:00', 'home', 0.5), ('1754-03-01T00:00', 'close'), ('1757-01-01T00:00', 'home'),
            ('1764-04-20T00:00', 'mezritch', 1.0), ('1766-06-01T00:00', 'home'), ('1772-02-01T00:00', 'wide', 1.0), ('1772-11-20T00:00', 'anipoli'),
            ('1772-12-17T00:00', 'home', 0.0), ('1774-02-01T00:00', 'vilna'), ('1775-06-01T00:00', 'horodok'), ('1777-05-08T00:00', 'mohilev', 1.0), ('1777-06-05T12:00', 'mohclose', 0.8, 2.0), ('1777-06-25T08:00', 'mohilev', 0.2),
            ('1780-06-01T00:00', 'minsk'), ('1785-06-01T00:00', 'home'), ('1789-09-21T00:00', 'parts', 0.0), ('1796-06-01T00:00', 'slavita'),
            ('1796-12-21T00:00', 'inform', 0.0),  # (straight after the Tanya caption, so the move is over, Minsk off the bottom, before the
           # informing caption comes up: started later, it brought Minsk up against the caption's text)
            ('1798-10-04T12:00', 'peterburg', 0.2), ('1798-10-19T00:00', 'pbclose'),  # (in on Peterburg once he is there, between the captions: under one, the names round Liozna slid down through its text)
            ('1798-11-29T12:00', 'peterburg', 0.25),
            ('1798-12-16T12:00', 'home', 0.8), ('1800-10-13T12:00', 'peterburg', 0.2), ('1800-10-17T14:00', 'pbclose', 0.0),  # (in on Peterburg once he is there, between the captions, as in 1798: started
           # early, while he was still on the road, the pull-in brought Liozna's names down through the arrest caption)
           
            # (1801: out to the whole road to Liadi as he leaves Peterburg, and in on Liadi only as he comes to it; the owner,
            #  Dec 18: "When he goes from Petersburg to Liadi ... maybe that should actually be more zoomed out and only zoom in,
            #  you know, once he approaches and gets there")
            ('1801-07-20T08:00', 'peterburg', 0.0, 1.6), ('1801-07-24T12:00', 'liadi', 1.0, 1.5), ('1808-01-01T00:00', 'invade'), ('1812-08-01T00:00', 'f1', 0.5, 0.95), ('1812-09-08T00:00', 'f2'),
            ('1812-10-22T00:00', 'f3'), ('1812-11-25T00:00', 'end')],
 # ('mohclose' half a degree south of Mohilev, so Moldavia is on the picture above the caption and the OTTOMAN EMPIRE named
#  there: the owner, Dec 19, "shouldn't the Ottoman Empire be shown in that shot definetely?"; 'mohilev' reaching a little
#  further south, so that name stands above the caption in the wide view too)
# ('close' sits west of Liozna, so RUSSIAN EMPIRE is wholly off the picture there, not cut off at its edge; 'mohilev' low
 # enough that Mohilev's name is clear of the two-line caption there; 'inform' takes Minsk off the bottom of the picture
 # under the three-line caption. Out to the whole road to Peterburg only while he is on it (out as he leaves, in on Liozna,
 # Peterburg or Liadi as he gets there), and the captions of the second arrest and of the move to Liadi where he is, not on the
 # road ('peterburg' down to 53.65 N, so Liozna and the start of the road sit above the caption, which is up while he is taken there,
 # and Lubavitch's name clear of it as the camera starts in on Peterburg: from 54.0 N it sank onto the caption there, and was left
 # off, the dot alone under Liozna, from 1794 to the end of 1798): with the camera standing out there, the names round Liozna sat under the caption at the bottom, and were left off for
 # the rest of the clip. Home to Liadi in 1801, and all through 1812 until Piena, no further out than 1.7: Lubavitch's name, to
 # the right of it, reaches Smolensk's dot from any further out, and from 1.2 the camera at the map's east edge left Lubavitch
 # on the picture. 'f2' from Dorogobuzh to past Vladimir, so the names at its west edge are wholly on the picture, and low
 # enough that RUSSIAN EMPIRE is clear of the date; 'f3' holds the whole loop from Tambov round to Kursk and Piena, with
 # Haditch and UKRAINE wholly on the picture at its west edge (with UKRAINE cut off there it was left off, and unnamed when
 # the camera pulls back over Piena and Haditch; with it wholly off, Haditch sat at the very edge).
 # The move to 'f1' a little slower: the map turns as it goes east. 'f1' at 2.0: the road from Krasne to Smolensk bends north
 # into the end of Lubavitch's name from any further out. 'home' low enough that Minsk, at its bottom left, is clear of the
 # caption; in close on Mohilev for its captions, which Mohilev sat under from the view of the whole road there)
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 3.0, 'fit': (0.8, 0.78),
 # (his dot may come up to 0.15 of the picture while he is taken to Peterburg, in 1798 and in 1800: at the plain 0.19 the camera held Peterburg
 #  down at the top of the box, and Lubavitch's name, five degrees south, sank onto the caption as the camera started in on
 #  Peterburg, which left Lubavitch a bare dot under Liozna from 1794 to the end of 1798)
 'safe_at': [('1798-10-04T00:00', '1798-10-19T00:00', (0.16, 0.15, 0.84, 0.79)), ('1800-10-13T00:00', '1800-10-18T00:00', (0.16, 0.15, 0.84, 0.79))],
 # (the country names where this clip puts them, not each country's middle: the Russian Empire's is far to the east of
 # anything here; Poland-Lithuania's moves into what is left of it in 1793 and goes with it in 1795)
 'country_middle': False,
 # (Liozna above right, Lubavitch right, Vitebsk left, Horodok above left: the one way all four fit at every zoom of the clip,
 # down to 0.6, clear of each other's dots and of the lines out of each; Vitebsk's left is clear of the Vilna line, which
 # leaves Liozna to the south-west for it)
 # (Haditch above to the left (Dec 15): off the grey line from Piena, and as the Mitteler Rebbe's clip has it from its start, off
 # the road west of 1813)
 # (Minsk, the vikuach of 1783: off the map from Tammuz 5558, while the camera has it off the bottom of the picture: on the way
 # to Peterburg, in 1798 and 1800, its dot stood in the caption's text, under 'is')
 'sides': {'Minsk': [('1745-09-15T00:00', 1), ('1798-07-01T00:00', -1)], 'Liozna': 2, 'Lubavitch': 0, 'Vitebsk': 5, 'Horodok': 3, 'Mezhibuzh': 3, 'Mezritch': 5, 'Haditch': 3},
 # (Mezhibuzh above left: clear of the birth caption; Mezritch below left, clear of the way home from Mohilev, east of it)
 # (RUSSIAN EMPIRE and PRUSSIA set here (labels_add), not at the map's own spots: the owner, Dec 18: "why do I never see the
 # words Russian Empire, like, ever? And why is Prussia all the way to the side of Prussia when it should be more in the
 # center?". No one spot works for the whole clip (each was cut off at an edge of the picture in some view, and so left off
 # throughout, or sat across the border), so each view out wide has its own: the spot nearest the middle of the country's part
 # on the picture there, wholly on the picture, clear of the names, the date and the caption, and the name glides to the next
 # one while the camera is close on Liozna, Mezritch or Peterburg and it is off the picture all the way (spots found by
 # spotsearch.py, glide times by glides.py, both checked with namescan.js: drawn in every view out wide, never left off))
 'labels_hide': ['RUSSIAN EMPIRE', 'PRUSSIA'],
 # (Kremenchug, no place of his, stood cut off at the right edge under the 1793 caption: named only at the end, round Haditch,
 # where the Mitteler Rebbe's clip has it from its first picture (the news reaches him there); left off, it came onto the picture
 # at the join from nowhere. 'end' half a degree further south (in both clips) so it stands above the last caption)
 'town_at': {'Anipoli': ['1772-12-15T12:00'], 'Slavita': ['1796-12-20T12:00'], 'Kremenchug': ['1812-12-27T12:00']},
 # (the Pale of Settlement, the tchum hamoshav: its line from the decree of 23 December 1791 (the provinces of Mogilev and
 # Polotsk, and the new lands by the Black Sea), growing with the land Russia takes in 1793 and 1795 and with Bialystok in 1807;
 # each line the 1897 provinces of its years and the partitions' land, cut to Russia's land on the day: out/w1745_pale.json,
 # from pale_dated.py). Named T’CHUM HAMOSHAV (the owner, Dec 15: "tchum not pale", "T'chum"), in the middle of the part of it on the
 # picture, as a country is (journey.py country_spots, '_regions'), from the decree of 1791 (see labels_add)
 'pale': 'out/w1745_pale.json', 'labels_style': {'T’CHUM HAMOSHAV': 'pale'},
 # (the name at one spot, the middle of the T'chum, going with the map: the owner, Dec 15: "It should be one place and stay there")
 'pale_fixed': True,
 'labels_add': [# (between Kaluga, Tula and Bryansk as the clip opens and in Mezritch's view; by Bryansk in the view of 1772 (by
                #  way of a spot below the picture, so it is off the picture all the way); by Orel and Kursk in the views south to
                #  Mohilev on the Dniester; by Roslavl in the views of the partitions; between Tver and Moskva from Peterburg's
                #  view on and in 1812 (the spot it had from 1801 before), by way of a spot east of the picture)
                ('RUSSIAN EMPIRE', 36.299, 53.836, '1745-09-15T00:00',
                 [('1767-04-02T10:40', 36.076, 52.666), ('1767-06-05T17:45', 33.698, 52.804), ('1773-11-24T12:15', 35.547, 52.154),
                  ('1777-06-05T12:22', 35.607, 51.694), ('1788-11-02T07:50', 33.595, 53.173), ('1798-05-19T12:03', 40.395, 52.656),
                  ('1798-05-19T12:22', 36.887, 56.223)], '1812-10-26T15:00'),
                # (Dec 19: and for the flight of 1812, from the view of Piena on, east of the Dnieper by Zolotonosha, clear of the names and roads, where
                #  mitteler_rebbe goes on with it; switched while both spots are off the picture)
                ('RUSSIAN EMPIRE', 32.067, 49.887, '1812-10-26T15:00'),
                # (in the middle of East Prussia, then, from 1773, further west, by Deutsch Eylau, the middle of East and West
                #  Prussia and of the lands Prussia takes in 1793 and 1795; back in East Prussia, by Insterburg, from Peterburg's
                #  view on, where only its corner is on the picture)
                ('PRUSSIA', 20.397, 53.597, '1745-09-15T00:00', [('1773-11-24T12:08', 19.508, 53.446), ('1798-05-19T12:10', 21.81, 54.405)]),
                # (the middle of the T'chum, between Mozyr and Kiev: the spot farthest inside it both in 1794 and from 1795,
                #  about 415 map px from its outline in each, and clear of Kiev's, Tchernigov's and Zhitomir's names; the owner,
                #  Dec 15: "why is the tchum label weirdly on the side" (it stood at 28.0, 51.8, by its western edge in 1794))
                # (and from Catherine's decree of 23 December 1791, when the T'chum is White Russia (and the new lands by the
                #  Black Sea, off the picture): named there, at the one spot of that narrow land where the whole name fits inside
                #  it, north of Vitebsk, until the decree of 1794 widens it and the name comes in at the middle of the wider
                #  T'chum; the owner, Dec 18: "Are you telling me the Pale of Settlement didn't exist until the final partition?")
                # (one name gliding there, not two: the switch was on the picture, the one going as the other came, Dec 20)
                # (the glide 144 frames, 2.4 s, not 48: 683 px in 0.8 s across Vitebsk read as a jump, Dec 23)
                # (and no glide at all: slow, it still slid through Vitebsk's name. The name goes at the decree and comes
                #  back two thirds of a second later in the middle of the wider T'chum, Dec 23)
                #  (one name still, shown up to the decree and from just after it, moved while it is not shown: as two names
                #  Tchernigov's took another side all through the clip)
                ('T’CHUM HAMOSHAV', 29.12, 56.0, '1791-12-23T00:00', [('1794-10-07T21:17:41.783', 30.1, 51.2, 2)], None,
                 {'show': [['1791-12-23T00:00', '1794-06-23T00:00'], ['1795-01-24T16:59:29.269', '1813-01-02T12:30:00.495']]}),
                ('POLAND–LITHUANIA', 24.6, 52.6, '1745-09-15T00:00', [('1793-01-23T00:00', 23.4, 52.6)], '1795-10-24T00:00'),
                ('DUCHY OF WARSAW', 20.3, 52.4, '1807-07-09T00:00', [('1809-10-14T00:00', 20.6, 51.9)]),
                # (across the Dniester from Mohilev, where he turns back, above the caption: the owner, Dec 19, "shouldn't the
                #  Ottoman Empire be shown in that shot definetely?" (Moldavia, an Ottoman vassal, held that bank))
                ('OTTOMAN EMPIRE', 28.51, 48.11, '1745-09-15T00:00')],
 # (the partitions as a push, no occupation look (the owner, Dec 15: "a push into it. And then the annexation", "It's an
 # immediate annexation so there's no occupation"): the new holder's colour sweeps in from its old border over 1.5 s, the
 # border line moving with it (journey.py push_data). 1772 and 1793 from the day on, under their captions; Courland and the
 # third partition in the 1.5 s before their days (Russia's armies were in Lithuania from 1794), the caption up the whole time
 'push': [('1772-08-05', 'after'), ('1793-01-23', 'after'), ('1795-04-15', 'before'), ('1795-10-24', 'before')], 'push_s': 1.5,
 'labels_until': {'COURLAND': '1795-04-15T00:00'},
 'key': ['Liozna', 'Liadi', 'Peterburg', 'Haditch'],
 # (the Chabad capital, drawn biggest: Liozna from the founding of Chabad, Liadi from the prince's invitation, while the camera is
 #  close on Peterburg and Liadi and Liozna are both off the picture, so Liadi is already big when he comes to it: the owner,
 #  Dec 18, "It should fucking turn big off frame so it's big after prince invited him and he went")
 'hq': [('1772-02-01T00:00', 'Liozna'), ('1801-03-25T00:00', 'Liadi')],
 'importance': ['Liozna', 'Liadi', 'Peterburg', 'Haditch', 'Vitebsk', 'Mezritch', 'Lubavitch', 'Vilna', 'Horodok', 'Mohilev-Podolsk', 'Minsk'],
 # (the sizes, journey.py tier_sched: bold for a town that matters to Chabad at the time, the Maggid's Mezritch until his
 #  histalkus, 19 Kislev 5533, and Haditch, the Alter Rebbe's ohel; the middle size for a place in the story that is no centre
 #  of Chabad then: Liozna before and after its years as the capital, Lubavitch where he is sent to learn as a child, Vitebsk
 #  (Reb Mendel Horodoker; his wedding), Horodok (the gathering that makes him nasi), Peterburg (the arrests); the
 #  regular size for the rest: Vilna, Minsk and Mohilev-Podolsk, the towns of the flight, and Piena (the owner, Dec 15: "the town
 #  doesn't actually have any significance ... it just happens to be where he died"))
 'tiers': {'Liozna': 'mid', 'Liadi': 'mid', 'Lubavitch': 'mid', 'Vitebsk': 'mid', 'Horodok': 'mid', 'Peterburg': 'mid', 'Moscow': 'mid',
           'Mezritch': [('1745-01-01T00:00', 'bold'), ('1772-12-15T00:00', 'mid')]},
 # (Posen, as tzemach_tzedek has it: the owner, Dec 20, "I guess posen")
 'rename': {'Poznan': 'Posen'},
 'small': ['Krasne', 'Dorogobuzh', 'Sapozhok', 'Livni', 'Yeletz', 'Mozhaisk', 'Vyazma', 'Riazan', 'Tambov', 'Vladimir', 'Orel', 'Smolensk', 'Kursk', 'Piena',
           'Vilna', 'Minsk', 'Mohilev-Podolsk'],
}

# ---- 1812: the clock's pace (days a second) as one smooth curve of the date, the same while he travels and while he stays,
# so the French front and his dot move together, never by turns (the owner, Dec 15: "like they're taking turns ... Napoleon
# moves, then the Alter Rebbe moves"). From the curve: each leg's 'ride' (its seconds on screen) and the stays between, in
# half-day spans. Slowest where his days on the road are longest on screen (the burst from Krasne to Vyazma, 14-16 August;
# Sapozhok to Tambov, and on to Yeletz under the camera's move south), so his dot stays under about 400 px a second (a leg's pace changes only in the stays before and after it); quickest over the weeks he waits in Vladimir,
# in Kursk and in Piena. Between the points, smoothstep in the log of the pace.
PACE1812 = [('1812-06-25T00:00', 2.0), ('1812-06-29T00:00', 4.5), ('1812-07-03T00:00', 7.0), ('1812-07-26T00:00', 7.0), ('1812-08-06T00:00', 2.0),
            ('1812-08-09T12:00', 2.0), ('1812-08-11T12:00', 2.4), ('1812-08-14T06:00', 0.78), ('1812-08-16T20:00', 0.78),
            ('1812-08-19T12:00', 3.0), ('1812-08-25T00:00', 3.0), ('1812-08-27T06:00', 2.4), ('1812-08-30T12:00', 2.4),
            # (from Mozhaisk on, past Moscow and town to town to Piena, about 1.6 times quicker than before, the waits in Vladimir
            # and Kursk twice as quick: the owner, Dec 18, "after Moscow, when he goes from town to town ... it's overall going
            # too slow")
            ('1812-09-02T06:00', 5.4), ('1812-09-15T12:00', 5.4), ('1812-09-18T00:00', 10.0), ('1812-09-27T12:00', 10.0),
            ('1812-09-30T06:00', 4.5), ('1812-10-18T12:00', 4.5), ('1812-10-19T06:00', 2.2), ('1812-10-21T12:00', 2.2),
            ('1812-10-22T06:00', 2.4), ('1812-10-25T12:00', 2.4),
            ('1812-10-26T06:00', 3.0), ('1812-10-27T12:00', 3.0), ('1812-10-28T06:00', 3.6), ('1812-11-03T12:00', 3.6),
            ('1812-11-06T00:00', 20.0), ('1812-11-16T12:00', 20.0), ('1812-11-19T08:00', 2.0), ('1812-11-20T12:00', 2.0),
            # (Piena to the histalkus: slowing gently into 24 Teves (the owner, Dec 15: "the pacing of the dates is really weird ...
            # right before the alter rebbe dies"), but quicker than before through the weeks there, as through the stay in Kursk:
            # the owner, Dec 15, "Kursk and piena time is way too much" (Kursk 4 s, Piena 10 s then; now about 2 and 5))
            ('1812-11-25T00:00', 14.0), ('1812-12-15T00:00', 14.0), ('1812-12-24T00:00', 3.5), ('1812-12-27T12:00', 1.5)]

def _pace1812(J):
    import datetime as dt, math
    D = dt.datetime.fromisoformat; P = [(D(a), math.log(p)) for a, p in PACE1812]
    def pace(t):
        if t <= P[0][0]: return math.exp(P[0][1])
        for (t0, l0), (t1, l1) in zip(P, P[1:]):
            if t <= t1:
                u = (t - t0) / (t1 - t0); u = u * u * (3 - 2 * u); return math.exp(l0 + (l1 - l0) * u)
        return math.exp(P[-1][1])
    def secs(a, b, n=240):
        h = (b - a) / n; return sum(h.total_seconds() / 86400 / pace(a + h * (i + 0.5)) for i in range(n))
    end = D(PACE1812[-1][0]); legs = [L for L in J['legs'] if L.get('trip') == '1812' and D(L['arr']) <= end]
    thr = set(J.get('through', []))
    for i, L in enumerate(legs):
        if L['a'] in thr: continue                              # (inside a run: the run's first leg has its seconds)
        j = i
        while j + 1 < len(legs) and legs[j + 1]['a'] in thr: j += 1
        L['ride'] = round(secs(D(L['dep']), D(legs[j]['arr'])), 3)
    gaps = [(D(PACE1812[0][0]), D(legs[0]['dep']))] + [(D(a['arr']), D(b['dep'])) for a, b in zip(legs, legs[1:])] + [(D(legs[-1]['arr']), end)]
    for a, b in gaps:
        t = a
        while t < b:
            q = min(b, t.replace(hour=0, minute=0) + dt.timedelta(hours=12 if t.hour < 12 else 24))
            J['spans'].append((t.isoformat(timespec='minutes'), q.isoformat(timespec='minutes'), round(secs(t, q, 60), 4))); t = q
_pace1812(JOURNEY)
