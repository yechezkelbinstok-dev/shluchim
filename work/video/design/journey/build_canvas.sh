#!/bin/bash
# build one map canvas from its spec file: frames_<name>.json (also in frames.json)
set -e; n=$1
python3 -I design.py frames_$n.json; python3 -I terrain.py $n; python3 -I fix_lakes.py $n; python3 -I fix_rivers.py $n; python3 -I merge_borders.py $n
python3 -I labels.py $n; python3 -I base.py $n
python3 -I -c "
import cv2,numpy as np
w=cv2.imread('out/${n}_water.png',cv2.IMREAD_GRAYSCALE); cv2.imwrite('out/${n}_wateralpha.png',np.dstack([np.full_like(w,255)]*3+[w]))"
echo BUILT $n
