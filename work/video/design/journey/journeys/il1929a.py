# Part 1 of 3: Riga to the border of Eretz Yisroel (Europe canvas). See il1929common.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('c', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'il1929common.py')); c = importlib.util.module_from_spec(_s); _s.loader.exec_module(c)
JOURNEY = {
 'canvas': 'w1929eu', 'tint': c.TINT, 'networks': c.NETS_EU, 'box': (-2, 29, 37, 58.5), 'places': c.PLACES,
 'key': ['Riga', 'Berlin', 'Vienna', 'Trieste', 'Brindisi', 'Alexandria', 'Kantara'],
 'unlabelled': ['Meitene', 'Siauliai', 'Tilsit', 'Königsberg', 'Dirschau', 'Schneidemühl', 'Romani', 'Bir el-Abd', 'Mazar', 'El Arish', 'Rafah', 'Benha', 'Udine', 'Prague'],
 'start': '1929-07-30T07:00',
 'legs': [
  # 22 Tammuz: by train through Lithuania and Königsberg; the family sees him off at Meitene on the Latvian border
  dict(a='Riga', b='Berlin', mode='rail', via=['Meitene', 'Siauliai', 'Tilsit', 'Königsberg', 'Dirschau', 'Schneidemühl'], dep='1929-07-30T08:00', arr='1929-07-31T07:20'),
  # the sleeper at 22:50; Prague at 6 in the morning (davened at the station); Vienna at 1 pm, on at 9 pm; held at Udine
  dict(a='Berlin', b='Vienna', mode='rail', via=['Prague'], dep='1929-07-31T22:50', arr='1929-08-01T13:00'),
  dict(a='Vienna', b='Trieste', mode='rail', via=['Udine'], dep='1929-08-01T21:00', arr='1929-08-02T14:00'),
  dict(a='Trieste', b='Brindisi', mode='sea', via=c.ADRIATIC, dep='1929-08-02T18:00', arr='1929-08-04T08:00'),
  dict(a='Brindisi', b='Alexandria', mode='sea', via=c.TO_ALEX, dep='1929-08-04T12:00', arr='1929-08-06T14:00'),
  dict(a='Alexandria', b='Kantara', mode='rail', via=['Benha'], dep='1929-08-07T07:00', arr='1929-08-07T15:00'),
  # across the canal, and the night train over Sinai
  dict(a='Kantara', b='El Arish', mode='rail', lane=True, via=c.SINAI, dep='1929-08-07T18:00', arr='1929-08-07T23:30'),
  dict(a='El Arish', b='Rafah', mode='rail', dep='1929-08-07T23:30', arr='1929-08-08T01:00'),
 ],
 'holds': [('1929-07-30T08:00', 1.4)],
 'stay': (0.3, 0.38), 'leg': (0.95, 1.6), 'tail': 0.4,
 'captions': [
  dict(text='The Frierdiker Rebbe sets out from Riga for Eretz Yisroel. In Berlin the Rebbe joins him, and travels with him as far as Italy', **{'from': '1929-07-30T07:00', 'to': '1929-08-04T11:00'}),
  dict(text='By ship from Brindisi to Alexandria, and by train across Sinai', **{'from': '1929-08-04T11:00', 'to': '1929-08-09T00:00'}),
 ],
 'views': {'baltic': (12.0, 51.6, 26.2, 57.4), 'central': (11.2, 45.2, 18.6, 53.0), 'sea': (12.5, 30.0, 33.0, 46.0), 'egypt': (29.0, 29.7, 35.2, 32.4)},
 'camera': [('1929-07-30T07:00', 'baltic'), ('1929-07-31T09:00', 'central'), ('1929-08-02T15:00', 'sea'), ('1929-08-06T15:00', 'egypt')],
 'cam_sigma': 1.0, 'ydrop': 30, 'zmax': 1.3,
}
