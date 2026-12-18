# python3 -I glides.py CLIP halfw halfh  x0,y0 x1,y1 ta tb  [x1,y1 x2,y2 ta tb ...]: frames where a 48-frame glide from one spot to the next is off the picture all the way
import sys, json, datetime
import numpy as np
C = json.load(open(f'out/{sys.argv[1]}_clip.json')); cam = np.array([c[:3] for c in C['frames']['cam']], float); D = C['frames']['date']
HW, HH = float(sys.argv[2]), float(sys.argv[3]); a = sys.argv[4:]
for i in range(0, len(a), 4):
    P = np.array(list(map(float, a[i].split(',')))); Q = np.array(list(map(float, a[i + 1].split(',')))); ta, tb = float(a[i + 2]), float(a[i + 3])
    ok = []
    for g in range(int(ta * 60), int(tb * 60) - 48):
        good = True
        for k in range(g, g + 49):
            cx, cy, s = cam[k]
            for u in np.linspace(0, 1, 13):
                x, y = P + (Q - P) * u; X = s * (x - cx) + 960; Y = s * (y - cy) + 540
                if X + HW > -10 and X - HW < 1930 and Y + HH > -10 and Y - HH < 1090: good = False; break
            if not good: break
        if good: ok.append(g)
    if ok:
        runs = []; s0 = ok[0]; p = ok[0]
        for g in ok[1:]:
            if g != p + 1: runs.append((s0, p)); s0 = g
            p = g
        runs.append((s0, p))
        print(a[i], '->', a[i + 1], ' '.join(f'{r0 / 60:.2f}-{r1 / 60:.2f}s' for r0, r1 in runs), ' middle date', datetime.datetime.utcfromtimestamp(D[(runs[0][0] + runs[0][1]) // 2] / 1000).isoformat()[:16])
    else: print(a[i], '->', a[i + 1], 'no glide off the picture in', ta, tb)
