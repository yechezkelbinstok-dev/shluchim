# Film piece 6d ("france"): from the Frierdiker Rebbe's arrival in New York (19 Mar 1940, where 6c ends) across the Atlantic
# to France, then the Rebbe and Rebbetzin get out of France, 5 Sivan 5700 - 28 Sivan 5701 (11 Jun 1940 - 23 Jun 1941), as one
# continuous shot (the timeline's 58-60, and 59, the Frierdiker Rebbe moving into 770). Made from fr1940.py (its legs, captions,
# zones and names, as the owner approved them Dec 13-14), on the same map, w1940 (Mercator about 25 W, the scale of 6c's
# w1939), so it opens on 6c's last picture ('carry').
# (fr1940.py's own notes follow)
# The Rebbe and Rebbetzin get out of France, 5 Sivan 5700 - 28 Sivan 5701 (11 Jun 1940 - 23 Jun 1941), as one continuous shot.
# Stops and dates: veyadata route ramam, stops 53-59 (sources there): by train from Paris to Vichy, leaving on 4 Sivan (10 Jun; the
# Nice police papers) and arriving erev Shavuos toward evening; Vichy, Hotel Chateau d'Eau, until 22 Aug (the police papers); Nice,
# Hotel Rochambeau, from 18-25 Av (22-29 Aug) for almost a year, still there on 8 Iyar 5701 (5 May 1941); the visas at the
# American consulate in Marseille on 20 Nissan 5701 (17 Apr 1941); Marseille their last address (when they moved there is not
# known: Iyar-Sivan); one night in Toulouse (uncertain); out of France at Cerbère; across Spain and Portugal to Lisbon, there on
# 16 Sivan (11 Jun 1941); on 17 Sivan the Serpa Pinto; New York on Monday 28 Sivan (23 Jun 1941).
# The visas: veyadata's Marseille stop is "visits to arrange the papers and visas", and from Nice "they apparently returned to Marseille":
# so a trip from Nice to Marseille for the visas on 20 Nissan and back, and the move there for good after 8 Iyar.
# Worked out, not recorded (marked here): the hours of each journey; the days of the trip for the visas (the 16th there, the 18th back,
# around the visas on the 17th); the day they moved to Marseille and the day they left it; the
# line through Spain (by Barcelona and Madrid, the usual one); the ship's track (straight across).
# Who held the ground (May - June 1940): zones1940.py, from the owner's "World War II Every Day" video (the Axis area traced day by
# day) and, from the armistice of 25 June 1940, the demarcation line itself (data/history-demarcation-1940.geojson).
# Captions: only the approved steps (new:rebbe-flight-1940, new:rebbe-nyc).
import datetime as _dt
def _even(a, b, sec, n):   # a span cut into n equal pieces (from, to, seconds)
    A, B = _dt.datetime.fromisoformat(a), _dt.datetime.fromisoformat(b); c = [A + (B - A) * k / n for k in range(n + 1)]
    return [(c[k].isoformat(timespec='minutes'), c[k + 1].isoformat(timespec='minutes'), sec / n) for k in range(n)]
def _paced(a, b, path='out/zones1940_pace.json'):
    """the war at the pace zones1940.py works out (each half day the time its front needs to slide at about 2 px a frame, the
    quiet days at the base pace): pieces of half a day (from, to, seconds). Without the file, one even pace"""
    import json, os
    if not os.path.exists(path): return _even(a, b, 18.05, 20)
    P_ = json.load(open(path)); d0 = _dt.datetime.fromisoformat(P_['day0']); sp = P_['sec_per_day']; st = P_['step']
    A, B = _dt.datetime.fromisoformat(a), _dt.datetime.fromisoformat(b); out = []; t = A
    while t < B:
        k = int((t - d0).total_seconds() / 86400 / st); u = min(B, d0 + _dt.timedelta(days=(k + 1) * st))
        out.append((t.isoformat(timespec='minutes'), u.isoformat(timespec='minutes'), sp[min(k, len(sp) - 1)] * (u - t).total_seconds() / 86400)); t = u
    return out
JOURNEY = {
 'canvas': 'w1940', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (m1930us as in pl1939, for the arrival in New York)
 'layers': [('m1930us', (1.6, 2.4)), ('w1940fr', (2.5, 3.5)), ('w1939ny', (12.0, 16.0))],
 'town_zoom_slack': 1.4,   # (the New England towns are on the picture from zoom 1.52, so they come in with it, not after, popping in: the owner, Dec 13)
 'zones': {'bin': 'zones1940_d', 'layer': 'w1940fr', 'day0': '1940-05-09', 'land': ['France', 'French Third Republic', 'Vichy France', 'Belgium', 'Netherlands', 'Luxembourg'],
           'occ': {1: 'Germany', 2: 'Vichy', 3: 'Germany', 4: 'Germany'}, 'calm': '1940-06-25', 'fade': {2: ('1940-06-28', 4)},
           'fade_out': {3: '1940-08-02', 4: '1940-05-18'},
           # all the rest Germany held, in the occupier's colour and hatching from its day (the owner, Dec 13: Czechia must show
           # clearly under Nazi control): Bohemia and Moravia from 15 Mar 1939, the General Government from 26 Oct 1939, Denmark and
           # Norway from 9 Apr 1940 (southern Norway, the part on this map, was all taken by early May), the Channel Islands from
           # 30 Jun 1940 (Guernsey that day, Jersey 1 Jul; dated_borders.py gives them a fill of their own)
           'whole': {'Protectorate of Bohemia and Moravia': '1939-03-15', 'General Government': '1939-10-26', 'Denmark': '1940-04-09',
                     'Norway': '1940-04-09', 'Kingdom of Norway': '1940-04-09', 'Channel Islands': '1940-06-30'}},
 # the country's name in the middle of Germany (the sharper map's own spot is at its far western edge; the owner, Dec 13:
 # "Nazi Germany is horrifically off-center")
 # Belgium in the middle of the country; Portugal north of the train's line from the Spanish border to Lisbon, which ran
 # through the name
 'label_xy': {'NAZI GERMANY': (10.6, 50.9), 'BELGIUM': (4.45, 50.75), 'PORTUGAL': (-8.02, 40.25),
              # (Italy in Umbria: at the map's spot in the north it stood cut off in the top corner of the Spain view, and so was
              #  never shown, though Italy is on the France views for half a minute)
              'ITALY': (12.5, 43.0),
              # (France a little west and north of the map's spot: there it met Vichy's name as the camera came in, at the
              #  edge, and was left off till the armistice; east of 2.6 E the line to Vichy would run through it)
              'FRANCE': (1.2, 47.3)},
 'labels_tight': ['PORTUGAL'],
 'labels_small': ['BELGIUM'],   # (at the usual size it ran over the border onto France: the owner, Dec 13)
   # (zones1940_d: zones_dated.py carries the zones on to the border changes. 3 is German ground in Alsace and Moselle, annexed in
   # fact 2 Aug 1940, and 4 Eupen-Malmedy, Belgian until the attack and annexed 18 May 1940: there the occupier's hatching goes
   # on that day, as the map's border moves (dated_borders.py, same days))
   # from the armistice (in force 25 June) the front becomes the demarcation line. The rest of France, under the Vichy
   # government, takes a lighter version of the occupied ground's colour, fading in from 26 June, with no hatching (not
   # occupied until Nov 1942): never the free France colour (the owner: it must never look like a free France still standing),
   # and not Germany's (the owner, Dec 13: "a lighter version of the color of the occupied parts"). Nazi Germany itself is the
   # darkest, a steel grey, the ground it occupies a lighter one with hatching ('occupied:Germany'). The zone grid reaches 54 N, so all
   # of the Netherlands is on it (zones1940.py PY)
 # (the owner, Dec 13: "things should have labels, like Nazi-occupied France, same as Poland". The plain name goes as the
 # occupied one comes: France on 28 June, once the Germans hold the north and the Atlantic coast down to Spain (Hendaye the
 # night of 27 June) and the rest is Vichy's, so the names and Vichy's colour never come while that strip is still empty
 # (the owner, Dec 13: "as if you're filling in predetermined borders"). Before this FRANCE was never shown at all: it would have passed under
 # the date box in August and so was dropped for the whole clip. Belgium keeps its plain name: the occupied one, wider than
 # the country, was too big for it (the owner, Dec 13: "I don't think Nazi occupied Belgium is necessary if it's that big"))
 'labels_until': {'FRANCE': '1940-06-28'},
 'labels_add': [('VICHY FRANCE', 2.6, 44.7, '1940-06-28'), ('NAZI-OCCUPIED\nFRANCE', 0.2, 47.9, '1940-06-28'),
                # Spain named once the camera heads for Lisbon, north of the train's line through Madrid (left at the foot of the
                # France view, it sat under the caption there and was never shown)
                # (from 9:00, as he leaves Nice: at 14:00 its fade ended just as it came in at the left edge, Dec 14 check)
                ('SPAIN', -4.3, 41.9, '1941-05-12T09:00')],
 'labels_hide': ['SPAIN', 'UNITED STATES', 'CANADA'],   # (the U.S. and Canada unnamed, as in 6c)
 # (occupied France west of the line of his ride from Paris to Vichy, clear of it)
 'rename': {'GERMANY': 'NAZI GERMANY'},
 'tint': {'France': '#f0e0cc', 'Vichy France': '#f0e0cc', 'Germany': '#8e9cb6', 'Nazi Germany': '#8e9cb6', 'occupied:Germany': '#bcc6d8', 'Vichy': '#d3dae6', 'Belgium': '#e4e4d2', 'Netherlands': '#e4e4d2',
          'Luxembourg': '#e4e4d2', 'Switzerland': '#ecd6d6', 'Swiss Confederation': '#ecd6d6', 'Italy': '#d6e4d0', 'Spain': '#efe4d0', 'Francoist Spain': '#efe4d0',
          'Portugal': '#e2dcea', 'United Kingdom': '#ead8d8', 'Channel Islands': '#ead8d8', 'Ireland': '#d6e4d0', 'Canada': '#e6dbe2', 'Dominion of Canada': '#e6dbe2'},
 'networks': {'rail': [('../ne_roads/rail_sw.geojson', 1.0)]}, 'box': (-10.5, 35.5, 11, 52),
 'places': {'Paris': (2.352, 48.857), 'Vichy': (3.426, 46.128), 'Lyon': (4.835, 45.764), 'Marseille': (5.37, 43.296), 'Nice': (7.262, 43.71),
            'Toulouse': (1.444, 43.605), 'Cerbère': (3.166, 42.441), 'Barcelona': (2.173, 41.385), 'Madrid': (-3.704, 40.417), 'Lisbon': (-9.139, 38.722),
            'New York': (-73.991, 40.771)},
 # Marseille's name below and left of its dot: clear of Nice's while the camera is still over all of France (on the left), and
 # of the line on to Toulouse and Spain, which ran through it on the left for 10 s (Dec 14 check)
 # (New York to the right of its dot all through, as 6c leaves it: chosen afresh after the join, it went to the left and stood
 #  cut off at the left edge as the camera crossed the Atlantic toward it)
 'sides': {'Marseille': 5, 'New York': 0},
 'unlabelled': ['Lyon', 'Toulouse', 'Cerbère', 'Barcelona', 'Madrid'],
 # (sat cut off at the left edge for a second, the map near still, as the ship nears America: Dec 14 check)
 'towns_hide': ['Chicoutimi'],
 # (Philadelphia: on 6c's last picture, from that map's towns; this map has not got it)
 'towns_add': [('Philadelphia', -75.165, 39.953, 2)],
 # (no pull towards his dot in Paris until the camera is over France: from 2 s on it dragged the camera, still close on
 #  New York, across the ocean in a second)
 'safe_at': [('1940-03-19T00:00', '1940-05-09T18:00', (-99, -99, 99, 99))],
 'start': '1940-03-19T10:00',
 # (the Hebrew date turns at sunset where he is, as in the other pieces: the backlog's sunset audit, Dec 19)
 'heb_sunset': True,
 # (6c's last picture: New York harbor, the Frierdiker Rebbe's line from Bergen and his dot there going as the camera holds)
 'carry': {'clip': 'poland', 'trip': 'war', 'hold': 2.0, 'fade': 2.0},
 # (New York, where the Frierdiker Rebbe now lives, drawn biggest, as 6c ends)
 'hq': [('1940-03-19T09:00', 'New York')],
 'legs': [
  dict(a='Paris', b='Vichy', mode='rail', dep='1940-06-10T09:00', arr='1940-06-11T18:00', ride=1.8),   # (they left Paris on Monday 4 Sivan,
       # 10 June (the Nice police papers), and reached Vichy erev Shavuos toward evening (the Rebbetzin): a day and a half, the hour
       # they left not known. Before, the ride started on the 11th, so its 11 hours took 1.8 s and the clock ran at a thirteenth:
       # "it still feels like the Nazis just pause for them to leave" (the owner, Dec 13). Now the war runs at about a quarter of
       # its pace under the ride, and the ride is 1.8 s (1 s was too quick: the owner, Dec 13)
  dict(a='Vichy', b='Nice', mode='rail', via=['Lyon', 'Marseille'], dep='1940-08-22T09:00', arr='1940-08-23T10:00'),   # (in Vichy until 22 Aug: the Nice police papers)
  # (to Marseille for the visas, given there on 20 Nissan, and back to Nice, where the letters still have them in Iyar: the owner,
  # Dec 14, "follow veyadata, show the trip to Marseille". Before, the visas came "from the American consulate in Marseille" with
  # the dot in Nice, and the dot went to Marseille only weeks later: "makes no sense". The days either side are worked out)
  dict(a='Nice', b='Marseille', mode='rail', dep='1941-04-16T09:00', arr='1941-04-16T15:00'),
  dict(a='Marseille', b='Nice', mode='rail', dep='1941-04-18T09:00', arr='1941-04-18T15:00'),
  # (then, after 8 Iyar, to Marseille for good: their last address on the ship's list)
  dict(a='Nice', b='Marseille', mode='rail', dep='1941-05-12T09:00', arr='1941-05-12T15:00'),
  # (Toulouse only passed through: one leg on to Lisbon, so it has no stop and no marker. As its own stop, with its one night
  # there (the record: "apparently"), it got a dot: the owner, Dec 14, "just because a city was crossed doesn't mean there needs
  # to be a marker for it")
  dict(a='Marseille', b='Lisbon', mode='rail', via=['Toulouse', 'Cerbère', 'Barcelona', 'Madrid'], dep='1941-06-06T08:00', arr='1941-06-10T20:00'),
  dict(a='Lisbon', b='New York', mode='sea', secs=8, via=[(-9.6, 38.6), (-20.0, 39.6), (-35.0, 40.6), (-50.0, 41.0), (-62.0, 40.7), (-70.0, 40.3), (-73.6, 40.35),
       (-74.02, 40.55), (-74.03, 40.69), (-74.017, 40.73)], dep='1941-06-12T12:00', arr='1941-06-23T10:00'),
 ],
 # (short stops so the captions can be read: the visas, arriving in New York)
 'holds': [('1940-03-19T10:00', 3.0), ('1940-05-09T18:00', 0.5), ('1941-04-17T00:00', 3.0), ('1941-06-23T10:00', 1.0)],
 # the invasion of France at a set pace, seven weeks in about fourteen seconds, in pieces of a few days (as in pl1939), and on
 # at the same pace to 1 July, so the armistice, the Germans moving down the Atlantic coast and Vichy France are seen
 'spans': [('1940-03-19T11:00', '1940-05-09T18:00', 7.0)] + _paced('1940-05-09T18:00', '1940-07-09T12:00') + [('1940-09-21T00:00', '1940-11-16T00:00', 3.0)],   # (770's caption 3 s: at the plain pace it was up 0.7 s)   # (the pace from zones1940.py, so the fronts slide evenly: the owner, Dec 13, "I hate jumps"; on to 9 July)   # (on to 8 July at the same pace: the Germans pulled back to the
 # demarcation line from the ground south of it they had taken, Lyon last, in the night of 6-7 July; half a day more, so the last of
 # it is done before the clock speeds up)
 'clock_smooth': 0.6,   # (journey.py: the clock's speed changes smoothly, never overshooting)
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.5,
 'captions': [
  dict(text='As the Nazis close in on Paris, the Rebbe and Rebbetzin escape the city', **{'from': '1940-06-05T00:00', 'to': '1940-06-22T00:00'}),
  dict(text='They move on to Nice, where they wait almost a year for visas', **{'from': '1940-08-21T00:00', 'to': '1940-09-18T00:00'}),
  # (the timeline's 59, on its day, 19 Elul 5700, while the camera stays over France)
  dict(text='The Frierdiker Rebbe moves into 770', **{'from': '1940-09-22T00:00', 'to': '1940-11-15T00:00'}),
  # (while the dot is in Marseille, on the trip there for the visas: from its arrival to the way back to Nice)
  dict(text='The Rebbe and Rebbetzin finally get their visas, from the American consulate in Marseille', **{'from': '1941-04-16T15:00', 'to': '1941-04-18T09:00'}),
  dict(text='They cross Spain to Lisbon, Portugal', **{'from': '1941-06-06T00:00', 'to': '1941-06-11T12:00'}),
  dict(text='They sail from Lisbon on the Serpa Pinto', **{'from': '1941-06-11T12:00', 'to': '1941-06-23T10:00'}),
  # (on arrival, not before)
  dict(text='Chof-Ches Sivan: the Rebbe and Rebbetzin arrive in New York', **{'from': '1941-06-23T10:00', 'to': '1941-06-25T00:00'}),
 ],
 'views': {'harbor0': (-76.70, 38.215, -65.70, 42.930, 7.84), 'over': (-77.0, 38.5, 10.0, 62.5),   # (6c's last picture; out over the Atlantic as 6c came in)
           'france': (-3.5, 42.0, 9.0, 51.5), 'south': (1.0, 42.6, 8.5, 46.8), 'iberia': (-10.0, 37.6, 8.0, 45.0),
           # (as far west as the map lets the camera go, so it does not stand still with Spain and Portugal at the right edge
           # as the ship leaves Lisbon: it follows the ship out, Iberia sliding off the picture, and only then holds over the
           # ocean. Standing with Lisbon at the edge, PORTUGAL there was cut off, and so left off all the way across Spain, with
           # Portugal plainly on the picture; three degrees further east the same happened to SPAIN (Dec 14 check of the video))
           'atlantic': (-80.0, 33.0, -12.0, 48.0), 'harbor': (-75.6, 39.2, -66.8, 42.0)},
 # (out of New York harbor and across to France while the spring of 1940 goes by, fast over the open sea, as 6c came in)
 'camera': [('1940-03-19T10:00', 'harbor0'), ('1940-04-22T00:00', 'over', 1.0, 3.0), ('1940-05-09T18:00', 'france', 1.0, 2.0), ('1940-08-20T00:00', 'south'), ('1941-06-01T00:00', 'iberia'), ('1941-06-12T12:00', 'atlantic', 0.1, 3.0),
            ('1941-06-23T10:00', 'harbor', 0.95, 3.0)],   # (moves three times as fast: the crossing about 8 s, the owner, Dec 14)
 # (out from New York and over to France in one move, 2-10 s, the two parts overlapping: with a stop out over the ocean FRANCE's
 #  name stood cut off at the right edge, and the page left it off for the whole of its time)
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': ['Paris', 'Vichy', 'Nice', 'Marseille', 'Lisbon', 'New York'],
 'importance': ['Paris', 'New York', 'Nice', 'Marseille', 'Vichy', 'Lisbon'],
}
