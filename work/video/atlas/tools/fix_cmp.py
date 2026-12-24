# a frame of one video against a frame of another: how many pixels differ by more than 40 levels, and the mean difference
import sys, subprocess, numpy as np
def fr(v, n):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'select=eq(n\\,{n})', '-vsync', '0', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(1080, 1920, 3).astype(int)
for spec in sys.argv[1:]:
    a, na, b, nb = spec.split(':'); A, B = fr(a, int(na)), fr(b, int(nb)); d = np.abs(A - B)
    print(f'{a.split("/")[-1]}[{na}] vs {b.split("/")[-1]}[{nb}]: {(d.max(2) > 40).sum()} px >40, mean {d.mean():.2f}')
