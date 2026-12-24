# the name pages again (every period, countries' names only):  pages.sh FOLDER  -> work/video/atlas/pages/*.jpg
cd "$(dirname "$0")/.."; P=$1; mkdir -p $P
python3 page.py $P/e_ east:28.5:53.3:0.78 1770-01-01 1780-01-01 1794-06-01 1800-01-01 1812-05-01 1825-01-01 1860-01-01 1900-01-01 1922-06-01 1927-06-01
python3 page.py $P/w_ west:14:49:0.5 1930-06-01 1934-06-01 1938-02-01 1939-06-01 1939-12-01 1940-12-01; python3 page.py $P/us_ west:-82.3:40.5:0.5 1930-01-01 1942-06-01; python3 page.py $P/il_ west:35:32:2.2 1929-08-15
python3 - $P <<'PY'
import cv2, glob, sys, numpy as np
P = sys.argv[1]; b = 5
for out, q in (('names_1770-1927', sorted(glob.glob(P + '/e_*.png'))), ('names_1929-1942', [P + '/il_1929-08-15.png', P + '/us_1930-01-01.png', *sorted(glob.glob(P + '/w_*.png')), P + '/us_1942-06-01.png'])):
    I = [cv2.resize(cv2.imread(f), (996, 560), interpolation=cv2.INTER_AREA) for f in q]
    if len(I) % 2: I.append(np.full_like(I[0], 255))
    R = [np.hstack([I[k], np.full((560, b, 3), 255, np.uint8), I[k + 1]]) for k in range(0, len(I), 2)]; w = R[0].shape[1]
    cv2.imwrite(f'pages/{out}.jpg', np.vstack([x for r in R for x in (r, np.full((b, w, 3), 255, np.uint8))][:-1]), [cv2.IMWRITE_JPEG_QUALITY, 88])
PY
echo pages done
