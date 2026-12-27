# minitry.py OUT.png [FRAME]: a try-out of more small maps on the last picture of Part 3 (note 288): not in the film
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import skia, part3 as p3
P = p3.Part3(); f = int(sys.argv[2]) if len(sys.argv) > 2 else 24600; old = P.mini_a
P.MINI = dict(P.MINI, **{k: v for k, v in {'la': ((40, 392, 226, 494), (-117.95, 33.78), .8, 'Los Angeles'), 'fl': ((744, 730, 880, 926), (-80.25, 26.2), 1.25, 'South Florida'), 'par': ((650, 340, 836, 500), (2.36, 48.86), 2.8, 'Paris')}.items()})
P.mini_a = lambda f, k: old(f, k if k in ('ey', 'nyc') else 'nyc')
import cv2, numpy as np; cv2.imwrite(sys.argv[1], np.ascontiguousarray(P.draw(f).toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]), [1, 90])
