#!/usr/bin/env python3
"""Tighter crops for zoomed-out head photos (owner, Dec 8 2026: "Why is it so damn zoomed out? ... Poland ... Turkey").

  <venv>/bin/python scripts/head-photos/tighten.py <scratch dir> id,id,... [TARGET=0.47] [OFF=0.0]

For each id: its source as redo-all.py finds it (with its paint-out and tile), the face found inside the current crop,
and a square with the face TARGET of the frame across (never wider than the current one), its centre OFF x side below
the face centre (negative: above, so a hat fits). Writes <scratch>/recrop/<id>.jpg via retouch.py --keep and
<scratch>/recrop/crops.json. The Dec 8 run used 0.46 -0.03; to find the zoomed-out ones, measure the face box with
OpenCV's Haar finder on web/img/heads/*.jpg (most are 0.45-0.55 of the frame; under 0.42 looked zoomed out).
"""
# a square with the face TARGET of the frame across, never wider than the current one; then retouch.py --keep.
import importlib.util, json, os, sys, subprocess, cv2
ROOT = os.getcwd(); S = sys.argv[1]; ids = sys.argv[2].split(','); TARGET = float(sys.argv[3]) if len(sys.argv) > 3 else 0.47; OFF = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
spec = importlib.util.spec_from_file_location('ra', 'scripts/head-photos/redo-all.py'); ra = importlib.util.module_from_spec(spec); spec.loader.exec_module(ra)
from PIL import Image
c1 = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
c2 = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml')
P = json.load(open('data/head-photos.json'))['photos']; E = {p['id']: p for p in P}
by_url, by_base = ra.index_sources(); out = {}
for i in ids:
    e = E[i]; now = os.path.join(ROOT, 'web', e['file'])
    src = ra.resolve(e, by_url, by_base, os.path.join(S, 'dl'))
    cands = ([src] if src else []) + by_url.get(e.get('image', ''), []) + by_base.get(ra.base(e.get('image', '')), [])
    cands += sorted(__import__('glob').glob(os.path.join(ROOT, 'work', 'head-photos', 'candidates', '*', i, 'c*.*')))
    pick, score = ra.best_match(e, [c for c in cands if c], now)
    if pick: src = pick
    if not src: print(i, 'NO SOURCE'); continue
    tmp = os.path.join(S, 'tmp'); os.makedirs(tmp, exist_ok=True)
    if e.get('edit'):
        ed = e['edit']; ea = __import__('shlex').split(ed) if isinstance(ed, str) else sum(([f'--{k}', v] if not isinstance(v, list) else sum(([f'--{k}', x] for x in v), []) for k, v in ed.items()), [])
        cl = os.path.join(tmp, i + '-clean.png'); ra.run([os.path.join('scripts/head-photos', 'paint-out.py'), src, cl] + [str(x) for x in ea]); src = cl
    if e.get('tile'):
        x0, y0, x1, y1 = e['tile']; t = os.path.join(tmp, i + '-tile.png'); Image.open(src).convert('RGB').crop((x0, y0, x1, y1)).save(t); src = t
    im = cv2.imread(src); H, W = im.shape[:2]; c = e['crop']; s = c['side'] * H
    x0 = min(max(c['cx'] * W - s / 2, 0), W - s); y0 = min(max(c['cy'] * H - s / 2, 0), H - s)
    reg = cv2.cvtColor(im[int(y0):int(y0 + s), int(x0):int(x0 + s)], cv2.COLOR_BGR2GRAY)
    ms = max(24, int(s * 0.15))
    fs = list(c1.detectMultiScale(reg, 1.06, 5, minSize=(ms, ms))) or list(c2.detectMultiScale(reg, 1.06, 4, minSize=(ms, ms)))
    if not fs: print(i, 'no face in source crop', score); continue
    fx, fy, fw, fh = max(fs, key=lambda r: r[2] * r[3]); fx += x0; fy += y0
    ns = min(s, fw / TARGET); fcx = fx + fw / 2; fcy = fy + fh / 2
    ncx = fcx; ncy = fcy + OFF * ns
    nx0 = min(max(ncx - ns / 2, 0), W - ns); ny0 = min(max(ncy - ns / 2, 0), H - ns)
    crop = {'cx': round((nx0 + ns / 2) / W, 3), 'cy': round((ny0 + ns / 2) / H, 3), 'side': round(ns / H, 3)}
    o = os.path.join(S, 'recrop', i + '.jpg')
    args = [os.path.join('scripts/head-photos', 'retouch.py'), src, o, '--crop', f"{crop['cx']},{crop['cy']},{crop['side']}", '--keep']
    if e.get('cast'): args += ['--cast', ','.join(str(v) for v in e['cast'])]
    if e.get('studio'): args += ['--studio']
    msg = ra.run(args)[0]
    out[i] = {'crop': crop, 'px': int(ns), 'old_px': int(s), 'src': os.path.relpath(src, ROOT) if src.startswith(ROOT) else src}
    print(i, f'{int(s)}px -> {int(ns)}px', crop, '|', msg.split(': ', 1)[-1][:80])
json.dump(out, open(os.path.join(S, 'recrop', 'crops.json'), 'w'), indent=1)
