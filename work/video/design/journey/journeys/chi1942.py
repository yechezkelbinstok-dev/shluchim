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
 # (m1929, the main map of rr1930, in the same projection as the 1939-40 maps: those end at 80 W, short of Chicago. Its
 # borders are of 1929, the same as in 1942 here. m1930us, the sharp map of the American northeast, over it as in rr1930)
 'canvas': 'm1929', 'north_up': False, 'sharp': 1.25, 'simplify': 0.15, 'smooth': 2,
 'layers': [('m1930us', (1.3, 1.9))],
 'labels_hide': ['CANADA'],
 # (the country's name in the middle of what the picture shows of it, over West Virginia, clear of the towns: the spot the
 # page picked, in Indiana, had the line from Chicago to Toledo grazing its letters)
 'label_xy': {'UNITED STATES': (-80.6, 38.95)},
 'tint': {'Canada': '#e6dbe2', 'Dominion of Canada': '#e6dbe2'},
 'networks': {'rail': [('../ne_roads/rail_box.geojson', 1.0)]}, 'box': (-95, 37, -69, 47),
 'places': {NY: (-73.991, 40.771), CHI: (-87.632, 41.875),
            'Albany': (-73.75, 42.65), 'Syracuse': (-76.15, 43.05), 'Buffalo': (-78.88, 42.89), 'Cleveland': (-81.69, 41.5), 'Toledo': (-83.54, 41.66)},
 'unlabelled': LINE,
 'start': '1942-01-24T18:00',
 # he leaves on Motzei Shabbos, which is already the 7th of Shevat: the Hebrew date turns at sunset where he is, not at midnight
 'heb_sunset': True,
 'legs': [
  dict(a=NY, b=CHI, mode='rail', via=LINE, dep='1942-01-24T21:00', arr='1942-01-25T16:40'),
  dict(a=CHI, b=NY, mode='rail', back_of=[0], dep='1942-02-01T12:00', arr='1942-02-02T08:00'),
 ],
 # (short stops so the captions can be read: before he sets out, on arrival in Chicago, on the Shabbos)
 'holds': [('1942-01-24T18:00', 2.6), ('1942-01-25T16:40', 3.0), ('1942-01-31T11:00', 4.0)],
 'stay': (0.4, 0.45), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.6, 'tail': 3.0,
 'captions': [
  dict(text='At the request of the chassidim there, the Frierdiker Rebbe travels to Chicago, twelve years after his first visit', **{'from': '1942-01-24T18:00', 'to': '1942-01-25T16:40'}),
  dict(text='In Chicago he meets with the rabbonim about the state of Yiddishkeit, and receives the children of the Talmud Torahs and their teachers', **{'from': '1942-01-25T16:40', 'to': '1942-01-31T10:00'}),
  dict(text='On Shabbos his mother, Rebbetzin Shterna Sarah, passes away in New York. The news reaches him after Shabbos, and the next day he returns', **{'from': '1942-01-31T10:30', 'to': '1942-02-03T00:00'}),
 ],
 # one view for the whole visit: New York and Chicago both on the picture, so the camera need not move over land, where names
 # would come and go
 # (wide enough that Chicago and New York are both well inside the picture, so the camera never has to edge over to keep
 # either in: at 88.6-72.8 W both stood at the very edge of the safe box and the picture crept 15 px as he came into Chicago)
 'views': {'route': (-89.6, 39.2, -71.8, 43.8)},
 'camera': [('1942-01-24T18:00', 'route')],
 'cam_sigma2': 0.3, 'ydrop': 0, 'zmax': 60, 'fit': (0.8, 0.78),
 'key': [NY, CHI],
 'importance': [NY, CHI],
}
