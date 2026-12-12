# where stops sit on screen: python3 -I where.py out/il1929_clip.json t0 t1 step name...
import json, math, sys, datetime
C = json.load(open(sys.argv[1])); fr = C['frames']; t0, t1, st = map(float, sys.argv[2:5]); names = sys.argv[5:]
P = {q['name']: q for q in C['places'] + C.get('marks', [])}
t = t0
while t <= t1 + 1e-9:
    f = min(len(fr['cam']) - 1, int(round(t * 60))); cx, cy, s, rot = fr['cam'][f]; co, si = math.cos(rot) * s, math.sin(rot) * s
    d = datetime.datetime(1970, 1, 1) + datetime.timedelta(milliseconds=fr['date'][f])
    out = []
    for n in names:
        q = P[n]; x = co * (q['x'] - cx) - si * (q['y'] - cy) + 960; y = si * (q['x'] - cx) + co * (q['y'] - cy) + 540
        out.append(f'{n[:9]} {x:5.0f},{y:5.0f}')
    print(f'{t:5.1f} {d:%m-%d %H:%M} z{s:5.1f} | ' + ' | '.join(out)); t += st
