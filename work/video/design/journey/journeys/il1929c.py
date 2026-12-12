# Part 3 of 3: back through Egypt and Europe to Le Havre (Europe canvas). See il1929common.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('c', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'il1929common.py')); c = importlib.util.module_from_spec(_s); _s.loader.exec_module(c)
JOURNEY = {
 'canvas': 'w1929eu', 'tint': c.TINT, 'networks': c.NETS_EU, 'box': (-2, 29, 37, 58.5), 'places': c.PLACES,
 'key': ['Kantara', 'Cairo', 'Alexandria', 'Trieste', 'Munich', 'Baden-Baden', 'Paris', 'Le Havre'],
 'unlabelled': ['Rafah', 'El Arish', 'Romani', 'Bir el-Abd', 'Mazar'],
 'start': '1929-08-22T15:00',
 'legs': [
  dict(a='El Arish', b='Kantara', mode='rail', lane=True, via=list(reversed(c.SINAI)), dep='1929-08-22T16:30', arr='1929-08-22T21:00'),
  dict(a='Kantara', b='Cairo', mode='rail', dep='1929-08-22T21:30', arr='1929-08-23T01:30'),
  dict(a='Cairo', b='Alexandria', mode='rail', dep='1929-08-23T07:00', arr='1929-08-23T10:00'),
  dict(a='Alexandria', b='Trieste', mode='sea', via=c.FROM_ALEX, dep='1929-08-23T15:00', arr='1929-08-27T10:00'),
  # 25 Av: by Munich to Baden-Baden to rest; Paris on 4 Elul (sleeper from Baden-Baden), Le Havre 5 Elul, the ship 6 Elul
  dict(a='Trieste', b='Munich', mode='rail', dep='1929-08-27T20:00', arr='1929-08-28T08:00'),
  dict(a='Munich', b='Baden-Baden', mode='rail', dep='1929-08-28T09:00', arr='1929-08-28T16:00'),
  dict(a='Baden-Baden', b='Paris', mode='rail', dep='1929-09-09T21:00', arr='1929-09-10T07:00'),
  dict(a='Paris', b='Le Havre', mode='rail', dep='1929-09-11T07:00', arr='1929-09-11T10:30'),
  dict(a='Le Havre', b=(-1.6, 49.75), mode='sea', via=[(-0.3, 49.55), (-1.0, 49.68)], dep='1929-09-11T13:00', arr='1929-09-11T18:00'),
 ],
 'holds': [('1929-09-11T13:00', 1.2)],
 'stay': (0.25, 0.32), 'leg': (0.8, 1.4), 'tail': 2.0,
 'captions': [dict(text=c.LEAVE, **{'from': '1929-08-22T15:00', 'to': '1929-09-12T00:00'})],
 'views': {'egypt': (29.0, 29.7, 35.2, 32.4), 'sea': (12.5, 30.0, 33.0, 46.0), 'alps': (7.0, 45.3, 15.0, 49.5), 'west': (-1.8, 47.6, 9.2, 50.4)},
 'camera': [('1929-08-22T15:00', 'egypt'), ('1929-08-23T12:00', 'sea'), ('1929-08-27T06:00', 'alps'), ('1929-09-09T12:00', 'west')],
 'cam_sigma': 1.0, 'ydrop': 30, 'zmax': 1.3,
}
