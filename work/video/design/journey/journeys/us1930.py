# The Frierdiker Rebbe in America, Elul 5689 - Tammuz 5690 (Sep 1929 - Jul 1930).
# Dates and how he travelled: data/veyadata route usa1929 (stops 0-33) and the sources it cites (Sefer HaSichos 5688-91 intro,
# Derher, the Rebbe's diary). Times of day are from the route where it gives them (Chicago in the morning of 11 Shevat,
# Springfield about 5 pm, Washington: left New York at midnight, arrived 7 am, the St. Louis express 24 hours, New York again
# the morning of 4 Tammuz); elsewhere a plain daytime train. Return legs the route infers are marked so.
# Rails: Natural Earth railroads (data/naturalearth_roads); New York - Chicago by the New York Central's Water Level Route
# (Albany, Syracuse, Buffalo, Cleveland, Toledo) into LaSalle Street station, where the crowd met him. Which line he took is not
# recorded for Detroit - St. Louis (drawn by Toledo and Indianapolis, the New York Central's Big Four line: the Natural
# Earth rails lack the Wabash west of Lafayette, and routing it by Fort Wayne and Lafayette looped through Chicago) or for the 24-hour express St. Louis -
# New York (drawn by the Pennsylvania Railroad, by Pittsburgh and Philadelphia). Trains south of New York leave by Newark
# (the Pennsylvania Railroad out of Penn Station). 'unlabelled': the towns used only to steer the route.
NY, PHL, BAL, WAS, CHI = 'New York', 'Philadelphia', 'Baltimore', 'Washington', 'Chicago'
JOURNEY = {
 'canvas': 'w1930us', 'title': 'The Frierdiker Rebbe in America',
 'networks': {'rail': [('../../../../data/naturalearth_roads/railroads_northeast_us.geojson', 1.0)]}, 'box': (-95, 37, -69, 47),
 'places': {NY: (-73.99, 40.75), PHL: (-75.18, 39.955), BAL: (-76.62, 39.307), WAS: (-77.006, 38.897), CHI: (-87.632, 41.875),
            'Milwaukee': (-87.91, 43.035), 'Detroit': (-83.07, 42.33), 'St. Louis': (-90.21, 38.63), 'Boston': (-71.06, 42.35),
            'Worcester': (-71.80, 42.262), 'Springfield': (-72.59, 42.105),
            'Newark': (-74.165, 40.735), 'Albany': (-73.75, 42.65), 'Syracuse': (-76.15, 43.05), 'Buffalo': (-78.88, 42.89), 'Cleveland': (-81.69, 41.5), 'Toledo': (-83.54, 41.66),
            'Fort Wayne': (-85.14, 41.08), 'Lafayette': (-86.88, 40.42), 'Decatur': (-88.95, 39.84),
            'Indianapolis': (-86.16, 39.77), 'Columbus': (-82.99, 39.96), 'Pittsburgh': (-80.0, 40.44), 'Harrisburg': (-76.88, 40.26)},
 'key': [NY, PHL, BAL, WAS, CHI, 'Milwaukee', 'Detroit', 'St. Louis', 'Boston', 'Springfield'],
 'start': '1929-09-16T22:00',
 'legs': [
  # the France from Le Havre (sailed 6 Elul, 11 Sep): the last night at sea, in by the Ambrose Channel and the Narrows
  dict(a=(-65.6, 40.25), b=NY, mode='sea', via=[(-69.5, 40.3), (-72.6, 40.38), (-73.83, 40.46), (-74.04, 40.606), (-74.035, 40.665), (-74.015, 40.700)],
       dep='1929-09-16T22:00', arr='1929-09-17T13:00'),
  dict(a=NY, b=PHL, mode='rail', via=['Newark'], dep='1929-12-15T10:00', arr='1929-12-15T12:30'),
  dict(a=PHL, b=NY, mode='rail', via=['Newark'], dep='1929-12-16T10:00', arr='1929-12-16T12:30'),     # a special meeting in his honour
  dict(a=NY, b=PHL, mode='rail', via=['Newark'], dep='1929-12-17T10:00', arr='1929-12-17T12:30'),
  dict(a=PHL, b=NY, mode='rail', via=['Newark'], dep='1929-12-24T08:00', arr='1929-12-24T10:30'),     # the rabbis' convention, one day
  dict(a=NY, b=PHL, mode='rail', via=['Newark'], dep='1929-12-25T10:00', arr='1929-12-25T12:30'),
  dict(a=PHL, b=BAL, mode='rail', dep='1930-01-12T10:00', arr='1930-01-12T12:30'),
  dict(a=BAL, b=NY, mode='rail', via=['Newark'], dep='1930-01-13T08:00', arr='1930-01-13T12:30'),     # one day in New York
  dict(a=NY, b=BAL, mode='rail', via=['Newark'], dep='1930-01-14T09:00', arr='1930-01-14T13:30'),     # back (inferred: the trip was for one day)
  dict(a=BAL, b=WAS, mode='rail', dep='1930-01-27T08:00', arr='1930-01-27T09:15'),    # Monday 27 Teves: Justice Brandeis
  dict(a=WAS, b=BAL, mode='rail', dep='1930-01-27T19:00', arr='1930-01-27T20:15'),    # "that evening he returned to Baltimore"
  dict(a=BAL, b=NY, mode='rail', via=['Newark'], dep='1930-02-03T09:00', arr='1930-02-03T13:30'),     # Monday 5 Shevat
  dict(a=NY, b=CHI, mode='rail', via=['Albany', 'Syracuse', 'Buffalo', 'Cleveland', 'Toledo'], dep='1930-02-08T14:45', arr='1930-02-09T09:45'),
  dict(a=CHI, b='Milwaukee', mode='rail', dep='1930-03-09T10:00', arr='1930-03-09T12:00'),
  dict(a='Milwaukee', b=CHI, mode='rail', dep='1930-03-12T10:00', arr='1930-03-12T12:00'),
  dict(a=CHI, b='Detroit', mode='rail', dep='1930-04-27T08:00', arr='1930-04-27T15:00'),
  dict(a='Detroit', b='St. Louis', mode='rail', via=['Toledo', 'Indianapolis'], dep='1930-05-04T20:00', arr='1930-05-05T10:00'),   # left Detroit after a speech, Sunday 6 Iyar
  dict(a='St. Louis', b=NY, mode='rail', via=['Indianapolis', 'Columbus', 'Pittsburgh', 'Harrisburg', PHL, 'Newark'], dep='1930-05-12T18:00', arr='1930-05-13T18:00'),          # the 24-hour express, New York Tuesday 15 Iyar evening
  dict(a=NY, b='Boston', mode='rail', dep='1930-06-15T09:00', arr='1930-06-15T14:00'),
  dict(a='Boston', b='Worcester', mode='rail', dep='1930-06-29T10:00', arr='1930-06-29T11:30'),    # a stop at the station
  dict(a='Worcester', b='Springfield', mode='rail', dep='1930-06-29T12:00', arr='1930-06-29T17:00'),
  dict(a='Springfield', b=NY, mode='rail', dep='1930-06-30T05:00', arr='1930-06-30T09:30'),        # New York the morning of 4 Tammuz
  dict(a=NY, b=WAS, mode='rail', via=['Newark'], dep='1930-07-10T00:00', arr='1930-07-10T07:00'),                  # left at midnight, arrived 7 am
  dict(a=WAS, b=NY, mode='rail', via=['Newark'], dep='1930-07-10T22:00', arr='1930-07-11T05:00'),                  # back to New York (inferred)
  # the Bremen, 21 Tammuz: out by the Narrows and the Ambrose Channel, east
  dict(a=NY, b=(-65.6, 40.6), mode='sea', via=[(-74.015, 40.700), (-74.035, 40.665), (-74.04, 40.606), (-73.83, 40.46), (-72.6, 40.45), (-69.5, 40.55)],
       dep='1930-07-17T12:00', arr='1930-07-18T05:00'),
 ],
 'holds': [('1929-09-16T22:00', 1.6), ('1929-09-17T13:00', 3.2), ('1930-02-09T09:45', 3.0), ('1930-07-10T07:00', 3.2), ('1930-07-17T12:00', 1.6)],
 'captions': [
  dict(text='Yud-Beis Elul: the Frierdiker Rebbe arrives in New York, and spends the Yomim Noraim in Brownsville', **{'from': '1929-09-16T22:00', 'to': '1929-12-15T09:00'}),
  dict(text='He travels to Jewish communities across America', **{'from': '1929-12-15T09:00', 'to': '1930-02-08T14:00'}),
  dict(text='Yud-Aleph Shevat: thousands come out to greet him at the station in Chicago, where he stays until after Pesach', **{'from': '1930-02-08T14:00', 'to': '1930-04-27T08:00'}),
  dict(text='Yud-Daled Tammuz: President Hoover receives him at the White House', **{'from': '1930-07-09T23:00', 'to': '1930-07-16T00:00'}),
  dict(text='Chof-Aleph Tammuz: he sails back to Europe, and by Elul he is home in Riga', **{'from': '1930-07-17T11:00', 'to': '1930-08-01T00:00'}),
 ],
 'unlabelled': ['Newark', 'Albany', 'Syracuse', 'Buffalo', 'Cleveland', 'Toledo', 'Fort Wayne', 'Lafayette', 'Decatur', 'Indianapolis', 'Columbus', 'Pittsburgh', 'Harrisburg'],
 'zmax': 1.5, 'tail': 2.5,
}
