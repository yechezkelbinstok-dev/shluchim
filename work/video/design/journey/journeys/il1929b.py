# Part 2 of 3: in Eretz Yisroel, 2 - 16 Av 5689 (Eretz Yisroel canvas). See il1929common.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('c', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'il1929common.py')); c = importlib.util.module_from_spec(_s); _s.loader.exec_module(c)
JOURNEY = {
 'canvas': 'w1929il', 'tint': c.TINT, 'networks': c.NETS_IL, 'box': (33.5, 30.5, 36.6, 33.6), 'places': c.PLACES,
 'key': ['Yerushalayim', 'Tzfas', 'Meron', 'Teveria', 'Chevron', 'Kever Rochel', 'Tel Aviv'],
 'unlabelled': ['Rafah', 'El Arish', 'Aza', 'Battir'],
 'start': '1929-08-08T00:00',
 'legs': [
  # Beis Av: minyanim at the stations of Rechovos and Be'er Yaakov, into Eretz Yisroel at Lod; at Battir the first sight of Yerushalayim
  dict(a='Rafah', b='Rechovos', mode='rail', via=['Aza'], dep='1929-08-08T00:00', arr='1929-08-08T06:00'),
  dict(a='Rechovos', b='Lod', mode='rail', via=['Be’er Yaakov'], dep='1929-08-08T06:30', arr='1929-08-08T07:30'),
  dict(a='Lod', b='Yerushalayim', mode='rail', via=['Battir'], dep='1929-08-08T08:00', arr='1929-08-08T11:00'),
  # Hei Av: by car through Shechem and Afula, past Teveria, to Tzfas; the next day Meron, and back
  dict(a='Yerushalayim', b='Tzfas', mode='car', via=['Shechem', 'Afula', 'Teveria'], dep='1929-08-11T06:00', arr='1929-08-11T14:00'),
  dict(a='Tzfas', b='Meron', mode='car', dep='1929-08-12T07:00', arr='1929-08-12T07:45'),
  dict(a='Meron', b='Teveria', mode='car', dep='1929-08-12T10:00', arr='1929-08-12T11:30'),
  dict(a='Teveria', b='Yerushalayim', mode='car', via=['Afula', 'Shechem'], dep='1929-08-12T12:30', arr='1929-08-12T19:00'),
  # 7 Av: Kever Rochel, Migdal Eder, Chevron, and back
  dict(a='Yerushalayim', b='Kever Rochel', mode='car', dep='1929-08-13T08:00', arr='1929-08-13T08:30'),
  dict(a='Kever Rochel', b='Migdal Eder', mode='car', dep='1929-08-13T09:00', arr='1929-08-13T09:30'),
  dict(a='Migdal Eder', b='Chevron', mode='car', dep='1929-08-13T09:45', arr='1929-08-13T10:30'),
  dict(a='Chevron', b='Yerushalayim', mode='car', dep='1929-08-13T15:00', arr='1929-08-13T16:30'),
  # 13 Av: by Motza and Rechovos, received at the gate of Mikveh Yisroel, to Tel Aviv; the next day Yaffo, Petach Tikva, Bnei Brak
  dict(a='Yerushalayim', b='Motza', mode='car', dep='1929-08-19T10:00', arr='1929-08-19T10:20'),
  dict(a='Motza', b='Rechovos', mode='car', dep='1929-08-19T10:40', arr='1929-08-19T12:00'),
  dict(a='Rechovos', b='Mikveh Yisroel', mode='car', dep='1929-08-19T12:30', arr='1929-08-19T13:15'),
  dict(a='Mikveh Yisroel', b='Tel Aviv', mode='car', dep='1929-08-19T13:30', arr='1929-08-19T14:00'),
  dict(a='Tel Aviv', b='Yaffo', mode='car', dep='1929-08-20T09:00', arr='1929-08-20T09:15'),
  dict(a='Yaffo', b='Petach Tikva', mode='car', dep='1929-08-20T10:00', arr='1929-08-20T10:40'),
  dict(a='Petach Tikva', b='Bnei Brak', mode='car', dep='1929-08-20T12:00', arr='1929-08-20T12:20'),
  dict(a='Bnei Brak', b='Tel Aviv', mode='car', dep='1929-08-20T13:00', arr='1929-08-20T13:30'),
  # 16 Av: farewell at Lod station, and the train south
  dict(a='Tel Aviv', b='Lod', mode='car', dep='1929-08-22T08:00', arr='1929-08-22T09:00'),
  dict(a='Lod', b='Rafah', mode='rail', via=['Rechovos', 'Aza'], dep='1929-08-22T09:30', arr='1929-08-22T15:00'),
  dict(a='Rafah', b='El Arish', mode='rail', dep='1929-08-22T15:00', arr='1929-08-22T16:30'),
 ],
 'holds': [('1929-08-08T11:00', 2.0), ('1929-08-11T14:00', 1.6), ('1929-08-13T10:30', 1.6), ('1929-08-15T09:00', 2.2), ('1929-08-12T19:00', 0.9)],
 'stay': (0.22, 0.34), 'leg': (0.55, 1.3), 'tail': 0.3,
 'captions': [
  dict(text='Beis Av: he arrives in Eretz Yisroel. At his first sight of Yerushalayim he tears kriah, and that same day he goes to the Kosel', **{'from': '1929-08-08T00:00', 'to': '1929-08-11T05:00'}),
  dict(text='Hei Av, the Arizal’s yahrzeit: he is at the kevarim in Tzfas, and the next day in Meron', **{'from': '1929-08-11T05:00', 'to': '1929-08-13T07:00'}),
  dict(text='At Kever Rochel, and in Chevron at the Me’aras HaMachpelah', **{'from': '1929-08-13T07:00', 'to': '1929-08-14T18:00'}),
  dict(text='Tisha B’Av: he is on Har HaZeisim', **{'from': '1929-08-14T18:00', 'to': '1929-08-19T08:00'}),
  dict(text='He visits Tel Aviv, Petach Tikva and Bnei Brak', **{'from': '1929-08-19T08:00', 'to': '1929-08-22T07:00'}),
  dict(text=c.LEAVE, **{'from': '1929-08-22T07:00', 'to': '1929-08-23T00:00'}),
 ],
 'views': {'south': (34.0, 31.15, 35.45, 32.15), 'jlm': (34.75, 31.55, 35.55, 32.0), 'north': (35.0, 31.72, 35.72, 33.14), 'chevron': (34.85, 31.42, 35.45, 31.86),
           'coast': (34.6, 31.72, 35.35, 32.2), 'telaviv': (34.70, 31.98, 34.95, 32.13), 'exit': (34.0, 31.1, 35.0, 32.05)},
 'camera': [('1929-08-08T00:00', 'south'), ('1929-08-08T09:00', 'jlm'), ('1929-08-10T18:00', 'north'), ('1929-08-12T19:30', 'chevron'), ('1929-08-14T06:00', 'jlm'),
            ('1929-08-18T18:00', 'coast'), ('1929-08-19T14:30', 'telaviv'), ('1929-08-22T08:00', 'exit')],
 'cam_sigma': 0.9, 'ydrop': 0, 'zmax': 1.9, 'fit': (0.8, 0.8),
}
