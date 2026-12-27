# st.py OUT CLIP:F,F,...  whole pictures drawn here (map too), full size
import sys, os; sys.path.insert(0, os.getcwd()); import cv2, film
o, q = sys.argv[1:3]; c, f = q.split(':'); F = film.Film(c)
for k in map(int, f.split(',')): cv2.imwrite(f'{o}/{c[:5]}_{k:05d}.jpg', F.draw(k)[..., :3], [1, 90]); print(c, k, flush=True)
