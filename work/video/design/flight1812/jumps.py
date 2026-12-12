# Continuity check for a rendered clip: how much each frame differs from the one before (small grey copy), and the biggest
# jumps relative to their neighbourhood. A smooth animation has no isolated spikes. python3 -I jumps.py clip.mp4
import sys, subprocess, numpy as np
f = sys.argv[1]; w, h = 480, 270
p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, h, w).astype(np.int16)
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
fps = 60; med = np.array([np.median(d[max(0, i - 15):i + 16]) for i in range(len(d))])
ratio = d / np.maximum(med, 0.05)
print('frames', len(a), 'mean diff', round(float(d.mean()), 3), 'max', round(float(d.max()), 3))
for i in np.argsort(-ratio)[:15]: print(f't={(i + 1) / fps:6.2f}s diff {d[i]:.3f} local median {med[i]:.3f} x{ratio[i]:.1f}')
np.save(f + '.diff.npy', d)
