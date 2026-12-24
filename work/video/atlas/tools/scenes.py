# a still of every scene of a finished part, on sheets with the time under each:  scenes.py list PART CLIP,CLIP… OUT.json   |   scenes.py sheets PART.mp4 LIST.json OUTPREFIX
# (a scene = a caption, and every stretch of more than ten seconds without one)
import sys, json, os, subprocess, tempfile, numpy as np
if sys.argv[1] == 'list':
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import film
    film.at.Atlas = lambda a: None; film.Film.plan = lambda s: None; film.FRONTS = {}; film.co.PUSH = []; o = []; base = 0
    for c in sys.argv[3].split(','):
        F = film.Film(c); n = len(F.date); end = 0
        for q in [*sorted(F.C['captions'], key=lambda q: q['f0']), {'f0': n, 'f1': n, 'text': None}]:
            k = int((q['f0'] - end) // 900) if q['f0'] - end > 600 else 0; k = max(k, 1) if q['f0'] - end > 600 else 0
            o += [(base + int(end + (q['f0'] - end) * (i + .5) / k), '') for i in range(k)]
            if q['text']: o.append((base + int(q['f0'] + .62 * (q['f1'] - q['f0'])), q['text'])); end = q['f1']
        base += n; print(c, base, len(o), flush=True)
    json.dump(o, open(sys.argv[4], 'w'), ensure_ascii=False)
else:
    import cv2; src, li, out = sys.argv[2:5]; L = json.load(open(li)); W, H, B, G = 960, 540, 44, 12; t = tempfile.mkdtemp(); per = 12
    for a in range(0, len(L), per):
        P = np.full((((len(L[a:a + per]) + 1) // 2) * (H + B + G), 2 * W + G, 3), 245, np.uint8)
        for k, (f, _) in enumerate(L[a:a + per]):
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{f / 60:.3f}', '-i', src, '-frames:v', '1', t + '/s.png'], check=True); im = cv2.resize(cv2.imread(t + '/s.png'), (W, H), interpolation=cv2.INTER_AREA)
            y, x = (k // 2) * (H + B + G), (k % 2) * (W + G); P[y:y + H, x:x + W] = im; s = f / 60; cv2.putText(P, f'{int(s // 60)}:{int(s % 60):02d}', (x + 12, y + H + 34), cv2.FONT_HERSHEY_SIMPLEX, 1.05, (40, 40, 40), 2, cv2.LINE_AA)
        cv2.imwrite(f'{out}_{a // per + 1:02d}.jpg', P, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(a, flush=True)
