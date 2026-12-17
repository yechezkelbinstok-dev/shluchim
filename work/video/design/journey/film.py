# The whole film: each piece's joined video (journey/<piece>.mp4, made by morph_join.py from the piece before) one after the
# other, with nothing between them. First every seam is checked: a piece's first picture must be the last picture of the piece
# before (its join starts there), or the film jumps at that seam (Dec 17: tzemach_tzedek was rendered again after maharash was
# joined to it, and three town names swapped at that seam). A seam that fails stops the film from being made.
#   python3 -I journey/film.py OUT.mp4          (from work/video/design; needs ffmpeg, numpy, Pillow)
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

PIECES = ['alter_rebbe', 'mitteler_rebbe', 'tzemach_tzedek', 'maharash', 'rashab', 'frierdiker_rebbe', 'rr1930', 'poland',
          'france', 'chicago', 'paris', 'nesius', 'mivtzoim', 'chabad_house', 'hakhel', 'tut_altz', 'p1991a', 'stroke', 'p1992',
          'gimmel_tammuz', 'p2006', 'p2008', 'today']
D = os.path.dirname(os.path.abspath(__file__))

def frame(path, last, out):
    """the piece's first or last picture, as a grey array"""
    a = ['-sseof', '-0.05', '-i', path, '-update', '1'] if last else ['-i', path, '-frames:v', '1']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a, out], check=True)
    return np.asarray(Image.open(out).convert('L'), float)

def main(out):
    vids = [os.path.join(D, p + '.mp4') for p in PIECES]
    miss = [v for v in vids if not os.path.exists(v)]
    if miss: sys.exit('missing: ' + ', '.join(miss))
    bad = []
    with tempfile.TemporaryDirectory() as T:
        for a, b, va, vb in zip(PIECES, PIECES[1:], vids, vids[1:]):
            x, y = frame(va, True, f'{T}/a.png'), frame(vb, False, f'{T}/b.png')
            # (the encoder's noise: a few dozen pixels off by more than 40 of 255 at most; a name that comes or goes, a thousand)
            n = int((np.abs(x - y) > 40).sum()); print(f'{a} -> {b}: {n} px differ'); bad += [a + ' -> ' + b] if n > 200 else []
        if bad: sys.exit('seams that jump: ' + '; '.join(bad))
        with open(f'{T}/list.txt', 'w') as f: f.writelines(f"file '{v}'\n" for v in vids)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', '-c', 'copy',
                        '-movflags', '+faststart', out], check=True)
    print('wrote', out)

if __name__ == '__main__':
    main(sys.argv[1])
