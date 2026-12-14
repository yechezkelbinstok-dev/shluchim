# The Frierdiker Rebbe's rescue from Warsaw, 17 Elul 5699 - 9 Adar II 5700 (1 Sep 1939 - 19 Mar 1940), as one continuous shot.
# Stops and dates: veyadata route rescue (sources there): Otvotsk; the consul's car to Warsaw (Liberman: Monday 4 Sep; Weinberg:
# Tuesday 21 Elul at 3; the route's own date, 4 Sep, is used); through the siege in Warsaw; Thursday 2 Teves at 8 in the evening
# by train to Berlin, there Friday at 2; Shabbos 4 Teves in Berlin; Sunday evening 5 Teves in Riga; two and a half months there;
# Monday 24 Adar I by air to Stockholm; Göteborg (25-27 Adar I), the Drottningholm; anchored off Bergen Friday-Shabbos 28-29
# Adar I; in New York, Pier 97, on Monday 8 Adar II, ashore Tuesday 9 Adar II at 11:30.
# Not recorded, drawn as the lines ran then and marked so: the line from Berlin to Riga (by Königsberg, Tilsit, Shavel, Mitau);
# the hours of the flight, the train to Göteborg and the sailings. The ship's track is the usual one north of Scotland.
# Who held the ground (Sep - Oct 1939): zones1939.py, from the days the towns were taken (sources there), filled in smoothly
# between them, with the clock slowed on the busy days so the fronts slide (out/zones1939_pace.json). Captions: only the approved
# steps (vey-route-rescue, vey-e271).
import datetime as _dt
def _even(a, b, sec, n):   # a span cut into n equal pieces (from, to, seconds)
    A, B = _dt.datetime.fromisoformat(a), _dt.datetime.fromisoformat(b); c = [A + (B - A) * k / n for k in range(n + 1)]
    return [(c[k].isoformat(timespec='minutes'), c[k + 1].isoformat(timespec='minutes'), sec / n) for k in range(n)]
def _paced(a, b, path='out/zones1939_pace.json'):
    """the war at the pace zones1939.py works out (each half day the time its fronts need to slide at about 2 px a frame, the
    quiet days at the base pace): pieces of half a day (from, to, seconds). Without the file, one even pace"""
    import json, os
    if not os.path.exists(path): return _even(a, b, 14.0, 12)
    P_ = json.load(open(path)); d0 = _dt.datetime.fromisoformat(P_['day0']); sp = P_['sec_per_day']; st = P_['step']
    A, B = _dt.datetime.fromisoformat(a), _dt.datetime.fromisoformat(b); out = []; t = A
    while t < B:
        k = int((t - d0).total_seconds() / 86400 / st); u = min(B, d0 + _dt.timedelta(days=(k + 1) * st))
        out.append((t.isoformat(timespec='minutes'), u.isoformat(timespec='minutes'), sp[min(k, len(sp) - 1)] * (u - t).total_seconds() / 86400)); t = u
    return out
JOURNEY = {
 'canvas': 'w1939', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (m1930us: the sharp map of the American northeast made for rr1930, in the same projection, so the camera can close in on
 # New York as the ship comes in; w1939 alone is sharp only far out, and New York is at its edge)
 'layers': [('w1939eu', (1.0, 1.4)), ('m1930us', (1.6, 2.4)), ('w1939pl', (3.2, 4.4)), ('w1939ny', (12.0, 16.0))],
 'rename': {'GERMANY': 'NAZI GERMANY'},
 # (the owner, Dec 13: Latvia, Estonia, Sweden, Finland had no names. The map's own spots are off the edge of these views or on
 # Riga's name; here, inside each country where the camera shows it)
 # (SWEDEN in the middle of the country as these views show it, north of Göteborg and west of Stockholm: in Smaland, further
 # south, it met Göteborg's name as the camera drew back for the crossing, and so was never shown at all, though the flight to
 # Stockholm and the train to Göteborg cross it (Dec 14 check of the video))
 'label_xy': {'NAZI GERMANY': (12.6, 51.45), 'LATVIA': (26.6, 56.35), 'ESTONIA': (26.0, 58.3), 'SWEDEN': (15.0, 59.4), 'FINLAND': (25.5, 61.3), 'NORWAY': (8.8, 60.8),
               'IRELAND': (-8.2, 53.0), 'UNITED KINGDOM': (-1.6, 52.6)},
 # (the owner, Dec 13: "Why the hell is the US in New England? ... The US should not show if it has to show that far out." The
 # crossing shows only a corner of the U.S. and of Canada, so neither is named)
 'labels_hide': ['UNITED STATES', 'CANADA'],
 # (the owner: once Poland has fallen the German-held part is not 'Poland'. From Warsaw's surrender (28 Sep 1939) the name
 # fades into 'Nazi-occupied Poland', on two lines so it stays within the part the Germans kept (the owner: one line ran across
 # into the Soviet part); their 'General Government', named so from 26 Oct)
 'labels_until': {'POLAND': '1939-09-28T12:00'},
 # (at 51.3 N, near Radom: lower down, the caption covers it once the camera draws back, so it was never shown. On 26 Oct,
# when the west is annexed and the rest made the General Government, it glides into the middle of the General Government;
# the owner, Dec 13: it should not stay in the same place after the General Government is established)
 'labels_add': [('NAZI-OCCUPIED\nPOLAND', 20.9, 51.3, '1939-09-28T12:00', [('1939-10-26', 21.6, 51.2)]),
                # (the owner, Dec 13: occupied lands named like Poland. Bohemia and Moravia, held since 15 Mar 1939, under the
                # name people use for it now, as with Warsaw)
                ('NAZI-OCCUPIED\nCZECHIA', 15.05, 49.85, '1939-08-31T18:00')],
 # (it lies under the caption in the view of the ride to Berlin: it goes under it there as the camera draws back, as a stop's
 # name would, rather than being left off the whole clip)
 'labels_slide': ['NAZI-OCCUPIED\nCZECHIA'],
 # (zones1939_d: zones_dated.py carries the zones on to the border changes. The states for ground annexed on some day let go of
 # the occupier's colour and hatching that day, as the map's border changes come in (dated_borders.py, same days): 3 annexed to
 # the Reich and 6 given to Slovakia, 4 handed to Lithuania, 2 Western Ukraine and 5 Western Belarus, annexed by the Soviets.
 # 1 is the General Government, still occupied)
 'zones': {'bin': 'zones1939_d', 'layer': 'w1939pl', 'day0': '1939-08-31', 'land': ['Poland'],
           'occ': {1: 'Germany', 2: 'Soviet Union', 3: 'Germany', 4: 'Soviet Union', 5: 'Soviet Union', 6: 'Germany'},
           'fade_out': {3: '1939-10-26', 4: '1939-10-28', 2: '1939-11-01', 5: '1939-11-02', 6: '1939-11-21'},
           # Bohemia and Moravia, held by Germany since 15 Mar 1939: the occupier's colour and hatching, like occupied Poland
           # (the owner, Dec 13: Czechia must show clearly under Nazi control)
           'whole': {'Protectorate of Bohemia and Moravia': '1939-03-15'}},
 'tint': {'Germany': '#8e9cb6', 'Nazi Germany': '#8e9cb6', 'occupied:Germany': '#bcc6d8', 'Danzig': '#8e9cb6', 'Protectorate of Bohemia and Moravia': '#bcc6d8',
          'Poland': '#f1d0c2', 'General Government': '#f1d0c2', 'Lithuania': '#e8dcc0', 'Latvia': '#d8e2c8', 'Estonia': '#e2d4ea', 'Finland': '#d3e0ef',
          'Soviet Union': '#b9d2ac', 'Union of Soviet Socialist Republics': '#b9d2ac', 'Sweden': '#e6dcef', 'Norway': '#efe0b4',
          'Kingdom of Norway': '#efe0b4', 'Denmark': '#f0d6c0', 'Slovakia': '#e2d4ea', 'Hungary': '#e6d8c4', 'Kingdom of Hungary': '#e6d8c4',
          'Romania': '#e6dcef', 'Kingdom of Romania': '#e6dcef', 'United Kingdom': '#ead8d8', 'France': '#f0e0cc', 'Ireland': '#d6e4d0',
          'Canada': '#e6dbe2', 'Dominion of Canada': '#e6dbe2'},
 'networks': {'rail': [('../ne_roads/rail_n.geojson', 1.0)]}, 'box': (3, 47, 32, 62),
 'places': {'Otvotsk': (21.26, 52.105), 'Warsaw': (21.012, 52.23), 'Berlin': (13.405, 52.52), 'Königsberg': (20.511, 54.71),
            'Tilsit': (21.88, 55.08), 'Shavel': (23.32, 55.93), 'Mitau': (23.72, 56.65), 'Riga': (24.105, 56.949),
            'Stockholm': (18.069, 59.329), 'Göteborg': (11.974, 57.709), 'Bergen': (5.322, 60.391), 'New York': (-73.991, 40.771)},
 'unlabelled': ['Königsberg', 'Tilsit', 'Shavel', 'Mitau'],
 'through': ['Bergen'],
 'start': '1939-08-31T18:00',
 'legs': [
  # (the owner: the advance must not stop for the drive. It takes the invasion's own pace ('paced'), drawn across the day
  # from Monday 4 Sep at 3 (Liberman's day) to Tuesday at 3 (Weinberg's: 21 Elul at 3), the two sources a day apart)
  dict(a='Otvotsk', b='Warsaw', mode='car', dep='1939-09-04T15:00', arr='1939-09-05T15:00', paced=True),
  dict(a='Warsaw', b='Berlin', mode='rail', dep='1939-12-14T20:00', arr='1939-12-15T14:00'),
  dict(a='Berlin', b='Riga', mode='rail', via=['Königsberg', 'Tilsit', 'Shavel', 'Mitau'], dep='1939-12-16T19:00', arr='1939-12-17T19:00'),
  dict(a='Riga', b='Stockholm', mode='air', bow=0.12, lane=True, dep='1940-03-04T10:00', arr='1940-03-04T13:00'),
  dict(a='Stockholm', b='Göteborg', mode='rail', dep='1940-03-05T08:00', arr='1940-03-05T15:00'),
  dict(a='Göteborg', b='Bergen', mode='sea', via=[(11.2, 57.55), (10.0, 57.75), (8.0, 57.85), (6.3, 58.25), (5.2, 59.1), (4.9, 60.1)],
       dep='1940-03-07T12:00', arr='1940-03-08T12:00'),
  dict(a='Bergen', b='New York', mode='sea', secs=8, via=[(4.6, 60.5), (0.5, 60.0), (-4.0, 59.6), (-10.0, 59.2), (-20.0, 57.6), (-30.0, 54.8), (-40.0, 51.0),
       (-50.0, 46.6), (-60.0, 42.9), (-68.0, 40.9), (-73.0, 40.35), (-74.02, 40.55), (-74.03, 40.69), (-74.017, 40.73)], dep='1940-03-09T20:00', arr='1940-03-18T12:00'),
 ],
 # (short stops so the long captions can be read: leaving Warsaw, arriving in New York; none at Otvotsk, so the invasion
 # never stops)
 'holds': [('1939-12-14T20:00', 2.0), ('1940-03-18T12:00', 1.0)],
 # the war at the pace zones1939.py works out, so the fronts slide evenly (the owner, Dec 13: "I hate jumps"), on to 13 Oct,
 # when the Germans were back at the Bug everywhere; the rest of the stays quick
 'spans': _paced('1939-08-31T18:00', '1939-10-13T18:00'),
 'clock_smooth': 0.6,   # (journey.py: the clock's speed changes smoothly, never overshooting)
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.5,
 'captions': [
  # (approved by the owner, Dec 13: Otvotsk and Warsaw are both in Poland, so not 'leaves', which read as an escape)
  dict(text='The Nazis invade Poland, and the war begins. Days later the Frierdiker Rebbe moves from Otvotsk to nearby Warsaw', **{'from': '1939-08-31T18:00', 'to': '1939-09-12T00:00'}),
  dict(text='Nazi bombing sets the house he is in on fire, and he escapes to another part of the city. He stays in Warsaw through the siege and the bombing', **{'from': '1939-09-13T00:00', 'to': '1939-10-13T18:00'}),
  dict(text='After a huge rescue effort by chassidim in America, who reached the highest levels of the U.S. government, the Frierdiker Rebbe and his family are brought out of Nazi-occupied Warsaw. Three days later they reach Riga', **{'from': '1939-12-14T12:00', 'to': '1939-12-19T00:00'}),
  # (the owner, Dec 13: say he flew; veyadata: Monday 24 Adar I by air to Stockholm)
  dict(text='He flies from Riga to Stockholm, and from there sails for New York', **{'from': '1940-03-04T06:00', 'to': '1940-03-18T12:00'}),
  # (on arrival, not before: owner, Dec 13, of the Chicago caption)
  dict(text='The Frierdiker Rebbe arrives in New York', **{'from': '1940-03-18T12:00', 'to': '1940-03-20T00:00'}),
 ],
 'views': {'otvotsk': (20.0, 51.7, 22.3, 52.6), 'poland': (14.3, 48.9, 27.2, 55.4), 'north': (12.2, 49.6, 26.0, 57.8), 'baltic': (4.0, 55.6, 25.5, 61.2),
           'atlantic': (-77.0, 38.5, 10.0, 62.5), 'harbor': (-75.6, 39.2, -66.8, 42.0)},
 # (Dec 13: it opens close on Otvotsk and Warsaw, 25 km apart, so both are named and the drive is seen; then it pulls back to
 # all of Poland for the invasion)
 'camera': [('1939-08-31T18:00', 'otvotsk'), ('1939-09-06T00:00', 'poland'), ('1939-12-14T00:00', 'north'), ('1940-03-03T12:00', 'baltic'), ('1940-03-09T20:00', 'atlantic', 0.1, 3.0),
            # (Dec 13: the harbour as in rr1930, reached as the ship comes in; the close view of Manhattan, two days ahead, had
            # the ship crawl the last day for a minute)
            ('1940-03-18T06:00', 'harbor', 0.8, 3.0)],   # (moves three times as fast, the crossing about 8 s (the owner, Dec 14); in to the harbour
            # as the ship comes in, not after it lands, when New York sat at the map's corner, below the safe box)
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': ['Warsaw', 'Riga', 'New York', 'Berlin', 'Otvotsk', 'Stockholm', 'Göteborg'],
 'importance': ['Warsaw', 'Riga', 'New York', 'Berlin', 'Stockholm', 'Göteborg', 'Otvotsk'],
 'sides': {'Poznan': 2, 'Warsaw': 2, 'Otvotsk': 4},
 # (DENMARK in the smaller type, as BELGIUM in fr1940: at the usual size it met Göteborg's name as the camera drew back for the
 # crossing, and so was never shown, with Denmark plainly on the picture. Göteborg's name could go nowhere else: on every other
 # side the train from Stockholm or the ship out of Göteborg runs through it (Dec 14 check of the video))
 'labels_small': ['DENMARK'],
}
