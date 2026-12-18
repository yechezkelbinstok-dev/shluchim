# The Frierdiker Rebbe's journey to Eretz Yisroel, 22 Tammuz - 6 Elul 5689 (30 Jul - 11 Sep 1929), as one continuous shot:
# one map (w1929eu), a sharper map of Eretz Yisroel in the same projection (w1929il2) coming in as the camera closes on it,
# the map turning so north stays up. Stops, dates, transport: veyadata route eretz (see il1929common.py). Captions: only the
# four approved steps (captions.py, vey-route-eretz). In Eretz Yisroel, places he only passed through are small marks; in
# Europe and Egypt he goes straight through without stops.
import importlib.util, os
_s = importlib.util.spec_from_file_location('c', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'il1929common.py')); c = importlib.util.module_from_spec(_s); _s.loader.exec_module(c)
JOURNEY = {
 'canvas': 'w1929eu', 'north_up': True,
 # two sharper maps over the main one: Egypt to Lebanon (4 px/km), Eretz Yisroel (9 px/km); the camera never goes closer than
 # 1.25 times what the map under it holds ('sharp'), so nothing is ever blown up soft or jagged
 'layers': [('w1929me', (1.0, 1.4)), ('w1929il2', (3.2, 4.4)), ('w1929dan', (10.0, 12.5))], 'sharp': 1.25, 'simplify': 0.12, 'smooth': 2,
 'tint': c.TINT, 'networks': c.NETS_IL, 'box': (-2, 29, 37, 58.5), 'places': c.PLACES,
 # names in Eretz Yisroel a fifth smaller than elsewhere (owner, Dec 12: they needn't be so big; less crowding at the stops)
 'name_zone': (34.2, 29.5, 36.0, 33.4, 0.8),
 # (Dec 13: only his stops are smaller there, and not Yerushalayim)
 'name_full': ['Yerushalayim'],
 # (Rechovos and Lod, passed on the first ride, are not marked then: three names at one bend of the line; their names come
 #  with the visit. Be'er Yaakov stands for the minyanim at the stations.)
 'passed': ['Be’er Yaakov', 'Battir', 'Shechem', 'Afula'],
 # Europe and Egypt: he goes straight through, no stops shown (the owner's wish); their names stay as ordinary map names
 'through': ['Berlin', 'Vienna', 'Trieste', 'Brindisi', 'Alexandria', 'Kantara', 'El Arish', 'Baden-Baden', 'Paris', 'Le Havre'],
 'unlabelled': ['Siauliai', 'Tilsit', 'Dirschau', 'Schneidemühl', 'Romani', 'Bir el-Abd', 'Mazar', 'El Arish', 'Rafah', 'Aza'],
 'start': '1929-07-30T06:00',
 'legs': [
  dict(a='Riga', b='Berlin', mode='rail', via=['Meitene', 'Siauliai', 'Tilsit', 'Königsberg', 'Dirschau', 'Schneidemühl'], dep='1929-07-30T08:00', arr='1929-07-31T07:20'),
  dict(a='Berlin', b='Vienna', mode='rail', via=['Prague'], dep='1929-07-31T22:50', arr='1929-08-01T13:00'),
  dict(a='Vienna', b='Trieste', mode='rail', via=['Udine'], dep='1929-08-01T21:00', arr='1929-08-02T14:00'),
  dict(a='Trieste', b='Brindisi', mode='sea', via=c.ADRIATIC, dep='1929-08-02T18:00', arr='1929-08-04T08:00'),
  dict(a='Brindisi', b='Alexandria', mode='sea', via=c.TO_ALEX, dep='1929-08-04T12:00', arr='1929-08-06T14:00'),
  dict(a='Alexandria', b='Kantara', mode='rail', via=['Benha'], dep='1929-08-07T07:00', arr='1929-08-07T15:00'),
  dict(a='Kantara', b='El Arish', mode='rail', lane=True, via=c.SINAI, dep='1929-08-07T18:00', arr='1929-08-07T23:30'),
  # Beis Av: minyanim at the stations, Lod, the first sight of Yerushalayim at Battir
  dict(a='El Arish', b='Yerushalayim', mode='rail', via=['Rafah', 'Aza', 'Rechovos', 'Be’er Yaakov', 'Lod', 'Battir'], dep='1929-08-07T23:30', arr='1929-08-08T11:00'),
  # (the two long drives north and back at a set time on screen, quicker than the calm pace's 9.4 and 6.7 s: the owner, Dec 14,
  # too long in Eretz Yisroel)
  dict(a='Yerushalayim', b='Tzfas', mode='car', via=['Shechem', 'Afula', 'Teveria'], dep='1929-08-11T06:00', arr='1929-08-11T14:00', ride=5.5, ease=True),
  dict(a='Tzfas', b='Meron', mode='car', dep='1929-08-12T07:00', arr='1929-08-12T07:45'),
  dict(a='Meron', b='Teveria', mode='car', dep='1929-08-12T10:00', arr='1929-08-12T11:30'),
  dict(a='Teveria', b='Yerushalayim', mode='car', via=['Afula', 'Shechem'], dep='1929-08-12T12:30', arr='1929-08-12T19:00', ride=4.5, ease=True),
  dict(a='Yerushalayim', b='Kever Rochel', mode='car', dep='1929-08-13T08:00', arr='1929-08-13T08:30'),
  dict(a='Kever Rochel', b='Migdal Eder', mode='car', dep='1929-08-13T09:00', arr='1929-08-13T09:30'),
  dict(a='Migdal Eder', b='Chevron', mode='car', dep='1929-08-13T09:45', arr='1929-08-13T10:30'),
  dict(a='Chevron', b='Yerushalayim', mode='car', back_of=[12, 13, 14], dep='1929-08-13T15:00', arr='1929-08-13T16:30'),
  dict(a='Yerushalayim', b='Motza', mode='car', dep='1929-08-19T10:00', arr='1929-08-19T10:20'),
  dict(a='Motza', b='Rechovos', mode='car', dep='1929-08-19T10:40', arr='1929-08-19T12:00'),
  dict(a='Rechovos', b='Mikveh Yisroel', mode='car', lane=True, bow=0.12, dep='1929-08-19T12:30', arr='1929-08-19T13:15'),
  dict(a='Mikveh Yisroel', b='Tel Aviv', mode='car', lane=True, bow=-0.15, dep='1929-08-19T13:30', arr='1929-08-19T14:00'),
  dict(a='Tel Aviv', b='Yaffo', mode='car', lane=True, bow=0.25, dep='1929-08-20T09:00', arr='1929-08-20T09:15'),
  dict(a='Yaffo', b='Petach Tikva', mode='car', lane=True, bow=0.12, dep='1929-08-20T10:00', arr='1929-08-20T10:40'),
  dict(a='Petach Tikva', b='Bnei Brak', mode='car', lane=True, bow=0.2, dep='1929-08-20T12:00', arr='1929-08-20T12:20'),
  dict(a='Bnei Brak', b='Tel Aviv', mode='car', lane=True, bow=0.2, dep='1929-08-20T13:00', arr='1929-08-20T13:30'),
  dict(a='Tel Aviv', b='Lod', mode='car', lane=True, bow=-0.1, dep='1929-08-22T08:00', arr='1929-08-22T09:00'),
  dict(a='Lod', b='El Arish', mode='rail', via=['Rechovos', 'Aza', 'Rafah'], dep='1929-08-22T09:30', arr='1929-08-22T16:30'),
  dict(a='El Arish', b='Kantara', mode='rail', lane=True, via=list(reversed(c.SINAI)), dep='1929-08-22T16:30', arr='1929-08-22T21:00'),
  dict(a='Kantara', b='Alexandria', mode='rail', via=['Cairo'], dep='1929-08-22T21:30', arr='1929-08-23T10:00'),
  dict(a='Alexandria', b='Trieste', mode='sea', via=c.FROM_ALEX, dep='1929-08-23T15:00', arr='1929-08-27T10:00'),
  dict(a='Trieste', b='Baden-Baden', mode='rail', via=['Udine', 'Munich'], dep='1929-08-27T20:00', arr='1929-08-28T16:00'),
  dict(a='Baden-Baden', b='Paris', mode='rail', dep='1929-09-09T21:00', arr='1929-09-10T07:00'),
  dict(a='Paris', b='Le Havre', mode='rail', dep='1929-09-11T07:00', arr='1929-09-11T10:30'),
  dict(a='Le Havre', b=(-1.6, 49.75), mode='sea', via=[(-0.3, 49.55), (-1.0, 49.68)], dep='1929-09-11T13:00', arr='1929-09-11T18:00'),
 ],
 # (shorter: arriving in Yerushalayim 4.2 s with its caption, Tzfas and Chevron half a second: the owner, Dec 14)
 # (the kriah caption, 23 words, held 7 s, where it was 4.7: the owner, Dec 18, "why do they go by so fast?")
 'holds': [('1929-07-30T08:00', 1.6), ('1929-08-08T11:00', 6.5), ('1929-08-11T14:00', 0.6), ('1929-08-13T10:30', 0.5)],
 # every trip at one calm speed on screen (px/s), easing only where he stops; no trip shorter than run_floor seconds
 # (shorter hops and stays round Eretz Yisroel: no trip under 1.1 s, where it was 1.6, and a little less at each stop; 18 stops
 # took 48 s: the owner, Dec 14, "some of the stops in Israel he is at for too long")
 'stay': (0.22, 0.28), 'speed': 300, 'cam_speed': 450, 'passes': 8, 'ramp': 0.6, 'run_floor': 1.1, 'tail': 2.5,
 'captions': [
  dict(text='The Frierdiker Rebbe sets out from Riga for Eretz Yisroel. In Berlin the Rebbe joins him, and travels with him as far as Italy', **{'from': '1929-07-30T06:00', 'to': '1929-08-04T12:00'}),
  # shown only once he has reached Yerushalayim (owner: the kriah is not before he gets there)
  dict(text='He arrives in Eretz Yisroel. At his first sight of Yerushalayim he tears kriah, and that same day he goes to the Kosel', **{'from': '1929-08-08T11:00', 'to': '1929-08-11T05:00'}),
  # (owner, Dec 18: no "prays at the kevarim", no list of places: the map shows where he goes)
  dict(text='He travels across Eretz Yisroel', **{'from': '1929-08-11T12:00', 'to': '1929-08-19T10:00'}),
  # (owner, Dec 18: "He should only leave Eretz Yisroel caption AFTER he departs lod for the final time": so it comes once
  # the train has pulled out of Lod, at 9:30, and the one before it stays up over the drive from Tel Aviv to Lod)
  dict(text='In Tel Aviv and the moshavos, thousands come to hear him', **{'from': '1929-08-19T10:00', 'to': '1929-08-22T09:45'}),
  dict(text=c.LEAVE, **{'from': '1929-08-22T09:45', 'to': '1929-09-12T00:00'}),
 ],
 'views': {'baltic': (12.0, 51.6, 26.2, 57.4), 'central': (11.2, 45.2, 18.6, 53.0), 'sea': (12.5, 30.0, 33.0, 46.0), 'egypt': (29.0, 29.7, 35.6, 32.6),
           'south': (34.0, 31.15, 35.45, 32.15), 'jlm': (34.494, 31.478, 35.294, 31.928), 'north': (35.0, 31.72, 35.72, 33.14), 'chevron': (34.621, 31.458, 35.221, 31.898), 'galil': (35.2, 32.62, 35.75, 33.08), 'samaria': (34.95, 32.0, 35.65, 32.6),
           'coast': (34.478, 31.515, 35.228, 31.995), 'telaviv': (34.70, 31.927, 34.95, 32.077), 'exit': (34.0, 31.1, 35.0, 32.05),
           'alps': (7.0, 45.3, 15.0, 49.5), 'west': (-1.8, 47.6, 9.2, 50.4)},
 'camera': [('1929-07-30T06:00', 'baltic'), ('1929-07-31T09:00', 'central'), ('1929-08-02T15:00', 'sea'), ('1929-08-06T12:00', 'egypt'), ('1929-08-07T21:00', 'south'),
            ('1929-08-08T08:00', 'jlm'), ('1929-08-11T08:30', 'samaria'), ('1929-08-11T11:30', 'galil'), ('1929-08-12T15:30', 'chevron'), ('1929-08-14T06:00', 'jlm'), ('1929-08-18T18:00', 'coast'),
            ('1929-08-19T14:30', 'telaviv'), ('1929-08-22T08:00', 'exit'), ('1929-08-22T15:00', 'egypt'), ('1929-08-23T15:00', 'sea', 0.1), ('1929-08-27T06:00', 'alps'),
            ('1929-09-09T12:00', 'west')],
 'cam_sigma': 1.3, 'ydrop': 0, 'zmax': 30, 'fit': (0.78, 0.76),
 'key': list(c.PLACES.keys()),
 # which name wins where two would collide (most important first)
 'importance': ['Yerushalayim', 'Riga', 'Tzfas', 'Chevron', 'Tel Aviv', 'Meron', 'Teveria', 'Kever Rochel', 'Petach Tikva', 'Mikveh Yisroel', 'Yaffo', 'Rechovos',
                'Motza', 'Migdal Eder', 'Bnei Brak', 'Lod'],
}
