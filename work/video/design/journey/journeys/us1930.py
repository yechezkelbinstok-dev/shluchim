# The Frierdiker Rebbe in America, Elul 5689 - Tammuz 5690 (Sep 1929 - Jul 1930).
# From data/veyadata route usa1929 (stops 0-33) and the sources it cites (Sefer HaSichos 5688-91 intro, Derher, his diary).
# Shown: where he stayed and how he got there. Left out: the one-day trips back to New York from Philadelphia (14 and 24 Kislev)
# and from Baltimore (13 Teves), so the map does not shuttle; the captions carry the story.
# Times of day where the route gives them (Chicago the morning of 11 Shevat; Springfield about 5 pm; to Washington: left New
# York at midnight, arrived 7 am; St. Louis - New York the 24-hour express, New York Tuesday 15 Iyar evening; New York again
# the morning of 4 Tammuz); elsewhere a daytime train. The return from Washington after Hoover is inferred (next in New York
# on 15 Jul). Rails: Natural Earth railroads. Which line is not recorded for Detroit - St. Louis (drawn by way of
# Chicago, the main lines of the day) or the St. Louis express (drawn by the Pennsylvania Railroad, Pittsburgh and Philadelphia). New York - Chicago
# by the New York Central's Water Level Route into LaSalle Street station, where the crowd met him.
NY, PHL, BAL, WAS, CHI = 'New York', 'Philadelphia', 'Baltimore', 'Washington', 'Chicago'
JOURNEY = {
 'canvas': 'w1930us', 'title': 'The Frierdiker Rebbe in America',
 'networks': {'rail': [('../ne_roads/rail_box.geojson', 1.0)]}, 'box': (-95, 37, -69, 47),
 'places': {NY: (-73.99, 40.75), PHL: (-75.18, 39.955), BAL: (-76.62, 39.307), WAS: (-77.006, 38.897), CHI: (-87.632, 41.875),
            'Milwaukee': (-87.91, 43.035), 'Detroit': (-83.07, 42.33), 'St. Louis': (-90.21, 38.63), 'Boston': (-71.06, 42.35),
            'Worcester': (-71.80, 42.262), 'Springfield': (-72.59, 42.105),
            'Newark': (-74.165, 40.735), 'Albany': (-73.75, 42.65), 'Syracuse': (-76.15, 43.05), 'Buffalo': (-78.88, 42.89), 'Cleveland': (-81.69, 41.5),
            'Toledo': (-83.54, 41.66), 'Indianapolis': (-86.16, 39.77), 'Columbus': (-82.99, 39.96), 'Pittsburgh': (-80.0, 40.44), 'Harrisburg': (-76.88, 40.26)},
 'key': [NY, PHL, BAL, WAS, CHI, 'Milwaukee', 'Detroit', 'St. Louis', 'Boston', 'Springfield'],
 'start': '1929-09-17T00:00',
 'legs': [
  # the France from Le Havre (sailed 6 Elul, 11 Sep): in by the Ambrose Channel and the Narrows
  dict(a=(-67.3, 40.22), b=NY, mode='sea', via=[(-69.5, 40.3), (-72.6, 40.38), (-73.83, 40.46), (-74.04, 40.606), (-74.035, 40.665), (-74.015, 40.700)],
       dep='1929-09-17T00:00', arr='1929-09-17T13:00'),
  dict(a=NY, b=PHL, mode='rail', via=['Newark'], dep='1929-12-15T10:00', arr='1929-12-15T12:30'),          # Sunday 13 Kislev, for a month
  dict(a=PHL, b=BAL, mode='rail', dep='1930-01-12T10:00', arr='1930-01-12T12:30'),                         # Sunday 12 Teves, three weeks
  dict(a=BAL, b=WAS, mode='rail', dep='1930-01-27T08:00', arr='1930-01-27T09:15'),                         # Monday 27 Teves: Justice Brandeis
  dict(a=WAS, b=BAL, mode='rail', dep='1930-01-27T19:00', arr='1930-01-27T20:15'),                         # "that evening he returned to Baltimore"
  dict(a=BAL, b=NY, mode='rail', via=['Newark'], dep='1930-02-03T09:00', arr='1930-02-03T13:30'),          # Monday 5 Shevat
  dict(a=NY, b=CHI, mode='rail', via=['Albany', 'Syracuse', 'Buffalo', 'Cleveland', 'Toledo'], dep='1930-02-08T14:45', arr='1930-02-09T09:45'),
  dict(a=CHI, b='Milwaukee', mode='rail', dep='1930-03-09T10:00', arr='1930-03-09T12:00'),
  dict(a='Milwaukee', b=CHI, mode='rail', dep='1930-03-12T10:00', arr='1930-03-12T12:00'),
  dict(a=CHI, b='Detroit', mode='rail', dep='1930-04-27T08:00', arr='1930-04-27T15:00'),
  dict(a='Detroit', b='St. Louis', mode='rail', via=[CHI], dep='1930-05-04T20:00', arr='1930-05-05T10:00'),
  dict(a='St. Louis', b=NY, mode='rail', via=['Indianapolis', 'Columbus', 'Pittsburgh', 'Harrisburg', PHL, 'Newark'], dep='1930-05-12T18:00', arr='1930-05-13T18:00'),
  dict(a=NY, b='Boston', mode='rail', dep='1930-06-15T09:00', arr='1930-06-15T14:00'),
  dict(a='Boston', b='Worcester', mode='rail', dep='1930-06-29T10:00', arr='1930-06-29T11:30'),              # a stop at the station
  dict(a='Worcester', b='Springfield', mode='rail', dep='1930-06-29T12:00', arr='1930-06-29T17:00'),
  dict(a='Springfield', b=NY, mode='rail', dep='1930-06-30T05:00', arr='1930-06-30T09:30'),
  dict(a=NY, b=WAS, mode='rail', via=['Newark'], dep='1930-07-10T00:00', arr='1930-07-10T07:00'),
  dict(a=WAS, b=NY, mode='rail', via=['Newark'], dep='1930-07-10T22:00', arr='1930-07-11T05:00'),
  # the Bremen, 21 Tammuz: out by the Narrows and the Ambrose Channel, east
  dict(a=NY, b=(-65.6, 40.6), mode='sea', via=[(-74.015, 40.700), (-74.035, 40.665), (-74.04, 40.606), (-73.83, 40.46), (-72.6, 40.45), (-69.5, 40.55)],
       dep='1930-07-17T12:00', arr='1930-07-18T05:00'),
 ],
 'holds': [('1929-09-17T00:00', 1.4), ('1929-09-17T13:00', 2.6), ('1930-02-09T09:45', 2.4), ('1930-07-10T07:00', 2.6), ('1930-07-17T12:00', 1.0)],
 'stay': (0.3, 0.36), 'leg': (0.85, 1.6),
 'captions': [
  dict(text='Yud-Beis Elul: the Frierdiker Rebbe arrives in New York, and spends the Yomim Noraim in Brownsville', **{'from': '1929-09-17T00:00', 'to': '1929-12-15T09:00'}),
  dict(text='A month in Philadelphia, with a great farbrengen on Yud-Tes Kislev; then three weeks in Baltimore', **{'from': '1929-12-15T09:00', 'to': '1930-01-27T07:00'}),
  dict(text='In Washington he asks Justice Brandeis to lead the effort to save the Jews of Russia', **{'from': '1930-01-27T07:00', 'to': '1930-02-08T14:00'}),
  dict(text='Yud-Aleph Shevat: thousands come out to greet him at the station in Chicago, where he stays until after Pesach', **{'from': '1930-02-08T14:00', 'to': '1930-04-27T08:00'}),
  dict(text='In Detroit some ten thousand people greet him at the station; from there to St. Louis', **{'from': '1930-04-27T08:00', 'to': '1930-05-12T17:00'}),
  dict(text='Chof-Ches Sivan: in Boston, the Governor of Massachusetts receives him', **{'from': '1930-06-15T08:00', 'to': '1930-06-29T09:00'}),
  dict(text='Yud-Daled Tammuz: President Hoover receives him at the White House', **{'from': '1930-07-09T23:00', 'to': '1930-07-16T00:00'}),
  dict(text='Chof-Aleph Tammuz: he sails back to Europe, and by Elul he is home in Riga', **{'from': '1930-07-17T11:00', 'to': '1930-08-01T00:00'}),
 ],
 # a few calm views instead of a new zoom for every train (lon0, lat0, lon1, lat1)
 'views': {'harbor': (-75.6, 39.2, -66.8, 42.0), 'east': (-77.9, 38.55, -73.2, 41.05), 'tochicago': (-88.4, 38.6, -72.6, 43.6),
           'midwest': (-91.0, 38.3, -81.6, 43.4), 'all': (-91.0, 38.2, -72.2, 43.6), 'northeast': (-77.6, 38.6, -70.4, 42.8)},
 'camera': [('1929-09-17T00:00', 'harbor'), ('1929-09-17T15:00', 'east'), ('1930-02-03T15:00', 'tochicago'), ('1930-02-09T12:00', 'midwest'),
            ('1930-05-12T12:00', 'all'), ('1930-05-14T00:00', 'northeast'), ('1930-07-17T06:00', 'harbor')],
 'cam_sigma': 0.9, 'ydrop': 50, 'zmax': 1.35, 'tail': 2.2,
}
