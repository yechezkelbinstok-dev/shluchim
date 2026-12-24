# review sheets of a video: a frame every STEP seconds, 640x360 each, nine to a sheet, each with its time in the film
#   python3 -I sheets.py VIDEO OUTDIR STEP [START END]
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
v, od, step = sys.argv[1], sys.argv[2], float(sys.argv[3]); os.makedirs(od, exist_ok=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout)
a = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0; b = float(sys.argv[5]) if len(sys.argv) > 5 else dur
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-to', str(b), '-i', v, '-vf', f'fps=1/{step},scale=640:360', f'{od}/f_%04d.jpg'], check=True)
fs = sorted(f for f in os.listdir(od) if f.startswith('f_')); font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
for k in range(0, len(fs), 9):
    S = Image.new('RGB', (1920, 1080))
    for j, f in enumerate(fs[k:k + 9]):
        im = Image.open(f'{od}/{f}'); t = a + (int(f[2:6]) - 1) * step; d = ImageDraw.Draw(im)
        lab = f'{int(t // 60)}:{t % 60:04.1f}'; d.rectangle((0, 330, 96, 360), fill=(0, 0, 0)); d.text((4, 333), lab, font=font, fill=(255, 230, 0))
        S.paste(im, ((j % 3) * 640, (j // 3) * 360))
    S.save(f'{od}/sheet_{k // 9:02d}.jpg', quality=88)
print(len(fs), 'frames,', (len(fs) + 8) // 9, 'sheets in', od)
