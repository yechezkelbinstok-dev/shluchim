# side-by-side sheets, old render (left) vs new build (right): python3 sheet.py OUTDIR CLIP VIDEO t1 t2 ...
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont
out, clip, video, ts = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
F = ImageFont.load_default(size=28) if hasattr(ImageFont, 'load_default') else None
W, H = 640, 360
rows = []
for t in ts:
    o = f'{out}/old_{t}.jpg'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', video, '-frames:v', '1', '-q:v', '3', o])
    pair = Image.new('RGB', (2 * W, H), 'black')
    for i, f in enumerate([o, f'{out}/new_{t}.jpg']):
        if os.path.exists(f): pair.paste(Image.open(f).convert('RGB').resize((W, H)), (i * W, 0))
    d = ImageDraw.Draw(pair); d.rectangle([0, 0, 260, 36], fill='black'); d.text((6, 2), f'{clip} {t}s old|new', fill='yellow', font=F)
    rows.append(pair)
for k in range(0, len(rows), 4):
    s = Image.new('RGB', (2 * W, H * len(rows[k:k + 4])), 'white')
    for j, r in enumerate(rows[k:k + 4]): s.paste(r, (0, j * H))
    s.save(f'{out}/sheet_{clip}_{k // 4:02d}.jpg', quality=85)
print(clip, len(rows), 'pairs')
