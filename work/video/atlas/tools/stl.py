# stills of a clip at frames: stl.py CLIP OUTPREFIX F F F ...
import sys,cv2; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
F=film.Film(sys.argv[1]); print('lost',F.lost)
for f in map(int,sys.argv[3:]): cv2.imwrite(f'{sys.argv[2]}{f}.png',F.draw(f)); print(f,F.DS[f][1],flush=True)
