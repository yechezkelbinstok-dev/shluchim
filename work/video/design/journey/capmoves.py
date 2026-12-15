# the camera moves during each caption: python3 -I capmoves.py out/X_clip.json (a move under a caption slides names through its text)
import json, sys, numpy as np
d = json.load(open(sys.argv[1])); cam = np.array(d['frames']['cam'], float)
v = np.r_[0, np.hypot(*np.diff(cam[:, :2], axis=0).T)]*cam[:, 2]; zl = np.r_[0, np.abs(np.diff(np.log(cam[:, 2])))]*1000
mv = (v > 0.4) | (zl > 0.4)
runs = []; i = 0; N = len(mv)
while i < N:
    if mv[i]:
        j = i
        while j < N and mv[j]: j += 1
        if j-i > 6: runs.append((i, j))
        i = j
    else: i += 1
for c in d['captions']:
    ov = [(a, b) for a, b in runs if a < c['f1'] and b > c['f0']]
    print(f"{c['f0']/60:6.1f}-{c['f1']/60:6.1f} {c['text'][:60]!r}")
    for a, b in ov: print(f'      move {a/60:6.1f}-{b/60:6.1f}  peak {v[a:b].max():.1f}px/f zoom {zl[a:b].max():.1f}')
