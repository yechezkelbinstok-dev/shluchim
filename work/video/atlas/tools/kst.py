# stills over the kept map, in a second each:  kst.py MAPDIR OUTDIR CLIP FRAME...
import sys,cv2,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); sys.argv,a=['x'],sys.argv; import layers,film
F=film.Film(a[3])
for f in map(int,a[4:]): f=min(f,len(F.date)-1); u=next(layers.kept(a[1],a[3],f,f+1)); cv2.imwrite(f'{a[2]}/{a[3]}_{f}.png',F.draw(f,under=u)[...,:3])
