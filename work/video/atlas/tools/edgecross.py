# for a planned glide: the frames its old spot's name leaves the picture and its new spot's name comes onto it (camera only)
import json, sys, math
SW, SH = 1920, 1080
c, name, fm = sys.argv[1], sys.argv[2], int(sys.argv[3]); hw, hh = 150, 12
C = json.load(open(f'out/{c}_clip.json')); cam = C['frames']['cam']; NF = len(cam)
def scr(f, x, y):
    cx, cy, s = cam[f][:3]; r = cam[f][3] if len(cam[f]) > 3 else 0
    co, si = math.cos(r) * s, math.sin(r) * s
    return co * (x - cx) - si * (y - cy) + SW / 2, si * (x - cx) + co * (y - cy) + SH / 2
for q in C['labels_add']:
    ms = q.get('moves') or []; ks = [k for k, m in enumerate(ms) if m[0] == fm]
    if q.get('name') == name and ks:
        k = ks[0]; x0, y0 = (q['x'], q['y']) if k == 0 else ms[k - 1][1:3]; x1, y1 = ms[k][1:3]; gd = ms[k][3]
        for f in range(max(0, fm - 240), min(NF, fm + gd + 300), 12):
            a = scr(f, x0, y0); b = scr(f, x1, y1)
            ina = -hw < a[0] < SW + hw and -hh < a[1] < SH + hh; whola = hw < a[0] < SW - hw and hh < a[1] < SH - hh
            inb = -hw < b[0] < SW + hw and -hh < b[1] < SH + hh; wholb = hw < b[0] < SW - hw and hh < b[1] < SH - hh
            print(f'{f:6d} {f/60:6.1f}s old ({a[0]:6.0f},{a[1]:6.0f}) {"whole" if whola else ("part" if ina else "off"):5s}  new ({b[0]:6.0f},{b[1]:6.0f}) {"whole" if wholb else ("part" if inb else "off"):5s}  s={cam[f][2]:.3f}')
