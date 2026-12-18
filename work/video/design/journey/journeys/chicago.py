# Film piece 6e ("chicago"): from the Rebbe and Rebbetzin's arrival in New York (28 Sivan 5701, where 6d ends) to the
# Frierdiker Rebbe's return from Chicago (15 Shevat 5702, 2 Feb 1942), as one continuous shot: the timeline's 61 (Merkos
# L'Inyonei Chinuch and Machne Israel, Tammuz 5701, the month only) and the visit to Chicago. Made from chi1942.py (its legs,
# captions and view, as written for the owner Dec 14), opening on 6d's last picture ('carry'): New York harbor, the Serpa
# Pinto's line in from Lisbon and the Rebbe's dot going as the camera holds. The map is m1929 (rr1930's main map, Mercator
# about 25 W at k 0.25; 6d's w1940 ends at 80 W, short of Chicago), with m1930us over it as on 6d's last picture, so the join
# (morph_join.py france chicago) only blends the one look into the other.
# (chi1942.py's own notes follow)
# The Frierdiker Rebbe's visit to Chicago, 6-15 Shevat 5702 (24 Jan - 2 Feb 1942), as one continuous shot.
# Stops and dates: data/veyadata events "הרבי הריי"צ מבקר בשיקגו" and the entries after it (sources there: the kuntres
# "Bikkur Chicago" (5704), the Rebbe's Reshimas HaYoman for Shevat 5702, Igros Kodesh vol. 6 and its introduction, Chabadpedia):
# out of New York on Motzei Shabbos, the night of 7 Shevat (Saturday 24 Jan 1942), in Chicago the next day at 16:40; there
# until Sunday 14 Shevat (1 Feb), when he left at noon; in New York on Monday 15 Shevat (2 Feb) in the morning (the Rebbe's
# diary; the introduction to Igros vol. 6 has him back on the Sunday, Chabadpedia on the Monday). He came back by train (the
# Rebbe boarded the train to greet him as it came into New York); the way there was the travel day, a Sunday (he fasted).
# Worked out, not recorded (marked here): the hour he left New York and the hour he came back; the line (drawn by the New York
# Central's Water Level Route, as in 1930: Albany, Syracuse, Buffalo, Cleveland, Toledo).
# Captions (written for the owner, Dec 14, from the same sources):
#  - the chassidim of Chicago asked him to come (a delegation on 20 Teves); "twelve years ago, when I was with you in Chicago"
#    (his own words at the gathering of the rabbonim, the night of 9 Shevat)
#  - the gathering with Merkaz HaRabbonim of Chicago on the state of Yiddishkeit (9 Shevat); the Talmud Torah children, their
#    teachers and the shuls' representatives (10 Shevat)
#  - Rebbetzin Shterna Sarah passed away in New York on Shabbos morning, 13 Shevat; he was told only after Shabbos, and at the
#    rabbonim's urging put off the journey back to the next day
NY, CHI = 'New York', 'Chicago'
LINE = ['Albany', 'Syracuse', 'Buffalo', 'Cleveland', 'Toledo']
JOURNEY = {
 'canvas': 'm1929', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 # (m1930us from the zoom it has on 6d's picture there: 1.6-2.4 on w1940 is 1.28-1.92 here, k 0.25 against 0.2)
 'layers': [('m1930us', (1.3, 1.9))],
 'labels_hide': ['CANADA'],   # (Canada unnamed, as in 6c and 6d)
 # (the country's name in the middle of what the picture shows of it, over West Virginia, clear of the towns: the spot the
 # page picked, in Indiana, had the line from Chicago to Toledo grazing its letters. Not in New England: the owner)
 'label_xy': {'UNITED STATES': (-80.6, 38.95)},
 'tint': {'Canada': '#e6dbe2', 'Dominion of Canada': '#e6dbe2'},
 'networks': {'rail': [('../ne_roads/rail_box.geojson', 1.0)]}, 'box': (-95, 37, -69, 47),
 'places': {NY: (-73.991, 40.771), CHI: (-87.632, 41.875),
            'Albany': (-73.75, 42.65), 'Syracuse': (-76.15, 43.05), 'Buffalo': (-78.88, 42.89), 'Cleveland': (-81.69, 41.5), 'Toledo': (-83.54, 41.66)},
 'unlabelled': LINE,
 # (6d's last picture: New York harbor, the Serpa Pinto's line in from Lisbon (its last leg, trip 6) and the Rebbe's dot)
 'start': '1941-06-23T11:00',
 'carry': {'clip': 'france', 'trip': 6, 'hold': 2.0, 'fade': 2.0},
 # (towns of that last picture this map may not have, at the size class they have there)
 'towns_add': [('Philadelphia', -75.165, 39.953, 2)],
 # (New York, where the Frierdiker Rebbe lives, drawn biggest, as 6c and 6d have it)
 'hq': [('1941-06-23T00:00', NY)],
 # he leaves on Motzei Shabbos, which is already the 7th of Shevat: the Hebrew date turns at sunset where he is, not at midnight
 'heb_sunset': True,
 # (each ride 2.5 s: at the plain pace 5.3 s, and the captions over them stood 8.7 and 13 s)
 'legs': [
  dict(a=NY, b=CHI, mode='rail', via=LINE, dep='1942-01-24T21:00', arr='1942-01-25T16:40', ride=2.5),
  dict(a=CHI, b=NY, mode='rail', back_of=[0], dep='1942-02-01T12:00', arr='1942-02-02T08:00', ride=2.5),
 ],
 # (Merkos in Tammuz 5701: the timeline has the month only, so the date shows the month while its caption is up)
 'month_only': [('1941-06-26T00:00', '1941-07-25T00:00')],
 # (the carried picture held while 6d's look gives way to this map's; then the months to the winter go by while the camera pulls
 #  out to New York and Chicago; then short stops so the captions can be read: before he sets out, on arrival in Chicago, on
 #  the Shabbos)
 # (in Chicago, 23 words, held 6 s, where it was 3: the owner, Dec 18, "why do they go by so fast?")
 'holds': [('1941-06-23T11:00', 2.0), ('1942-01-24T18:00', 2.6), ('1942-01-25T16:40', 6.0), ('1942-01-31T11:00', 4.0)],
 'spans': [('1941-06-23T11:30', '1941-06-26T00:00', 1.2), ('1941-06-26T00:00', '1941-07-25T00:00', 5.5),
           ('1941-07-25T00:00', '1942-01-24T18:00', 8.0)],
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.0,
 # (the train by the shore of Lake Erie at Buffalo: the map's coarse outline of the lake put the line in the water, as rr1930)
 'dry': [('m1930us', 14, (-79.2, 42.55, -78.6, 43.05))],
 'captions': [
  # (the timeline's 61, word for word, while the camera holds on New York)
  dict(text="The Frierdiker Rebbe founds Merkos L'Inyonei Chinuch and Machne Israel, and puts the Rebbe at their head", **{'from': '1941-06-26T00:00', 'to': '1941-07-25T00:00'}),
  dict(text='At the request of the chassidim there, the Frierdiker Rebbe travels to Chicago, twelve years after his first visit', **{'from': '1942-01-24T18:00', 'to': '1942-01-25T16:40'}),
  dict(text='In Chicago he meets with the rabbonim about the state of Yiddishkeit, and receives the children of the Talmud Torahs and their teachers', **{'from': '1942-01-25T16:40', 'to': '1942-01-31T10:00'}),
  dict(text='On Shabbos his mother, Rebbetzin Shterna Sarah, passes away in New York. The news reaches him after Shabbos, and the next day he returns', **{'from': '1942-01-31T10:30', 'to': '1942-02-02T08:00'}),
 ],
 # one view for the whole visit: New York and Chicago both on the picture, so the camera need not move over land during it
 # (wide enough that Chicago and New York are both well inside the picture, so the camera never has to edge over to keep
 # either in: at 88.6-72.8 W both stood at the very edge of the safe box and the picture crept 15 px as he came into Chicago)
 # ('harbor0': 6d's last picture, its zoom 7.84 on w1940 = 6.272 here)
 'views': {'harbor0': (-76.70, 38.215, -65.70, 42.930, 6.272), 'route': (-89.6, 39.2, -71.8, 43.8)},
 # (out from New York to the whole line in the autumn of 1941, after the Merkos caption, still before the first Chicago one)
 'camera': [('1941-06-23T11:00', 'harbor0'), ('1942-01-08T00:00', 'route', 1.0)],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY, CHI],
 'importance': [NY, CHI],
}
