# every planned name glide in each piece: its length on the picture, its speed, and whether it is on the picture while it glides
import json, sys, math
SW, SH = 1920, 1080
for c in sys.argv[1:]:
    C = json.load(open(f'out/{c}_clip.json')); cam = C['frames']['cam']; NF = len(cam)
    def scr(f, x, y):
        cx, cy, s = cam[f][:3]; r = cam[f][3] if len(cam[f]) > 3 else 0
        co, si = math.cos(r) * s, math.sin(r) * s
        return co * (x - cx) - si * (y - cy) + SW / 2, si * (x - cx) + co * (y - cy) + SH / 2
    for q in C['labels_add']:
        if not isinstance(q, dict) or not q.get('moves'): continue
        x0, y0 = q['x'], q['y']
        for m in q['moves']:
            fm, x1, y1 = m[:3]; gd = m[3] if len(m) > 3 else 48
            fe = min(NF - 1, fm + gd); fa = min(NF - 1, fm)
            a = scr(fa, x0, y0); b = scr(fe, x1, y1)
            # (the glide itself, apart from the camera: the name's place at the glide's end frame, old against new)
            a2 = scr(fe, x0, y0); d = math.hypot(b[0] - a2[0], b[1] - a2[1])
            on = any(0 <= p[0] <= SW and 0 <= p[1] <= SH for p in (a, b, scr(min(NF - 1, fm + gd // 2), (x0 + x1) / 2, (y0 + y1) / 2)))
            print(f'{c:18s} {q["name"].replace(chr(10)," "):28s} t={fm/60:6.1f}s  {d:5.0f} px in {gd/60:4.2f}s = {d/(gd/60):4.0f} px/s  {"ON" if on else "off"}')
            x0, y0 = x1, y1
