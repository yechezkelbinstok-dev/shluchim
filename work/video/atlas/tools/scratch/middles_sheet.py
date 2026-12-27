# middles_sheet.py PART OUT.png: every country's shape with the middle that is taken for its name (landways.centre(); note 287), the name's box at the usual size, and the place set by hand (small cross)
import sys, os, pickle; os.environ['NOWAYS'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../..'); import numpy as np, cv2, landways as lw, countries as co, names_plan as NP, prep_common as pc
part = int(sys.argv[1]); S = NP.Part(part); L = lw.Land(S); CAM, NN, WW = pickle.load(open(f'/dev/shm/cams{part}.pkl', 'rb')); L.box = {i: (WW[i], NN[i][5] * 1.35 * len(co.lines(co.NAMES[i][2])) - NN[i][5] * .2) for i in range(len(NN)) if WW[i]}; T = []
for i, q in enumerate(co.NAMES):
    if i >= co.FIRST_AGAIN or not ((S.day >= q[0]) & (S.day < q[1])).any() or q[2] in lw.VAST: continue
    who = L.who(i); ds = S.day[(S.day >= q[0]) & (S.day < q[1])]
    for u in ((.05, .95) if q[2] in ('PRUSSIA', 'AUSTRIA', 'POLAND', 'ROMANIA', 'GERMANY') else (.5,)):
        d = ds[int(u * (len(ds) - 1))]; keep = lw.centre; got = {}
        def grab(p, box=None): got['p'] = p; got['b'] = box; r = keep(p, box); got['r'] = r; return r
        lw.centre = grab; L.mid = {}; m = L.middle(i, who, d); lw.centre = keep
        if not got.get('p'): continue
        P = got['p']; b = np.array([[*np.min(p[0], 0), *np.max(p[0], 0)] for p in P]); r = got['r']; hw = max(2.6 * r[2], 2.6 * r[3] * 1.3); k = 150 / hw; c = np.array(r[:2]); im = np.full((230, 300, 3), (200, 170, 140), np.uint8)
        for p in P: cv2.fillPoly(im, [np.round(((np.asarray(v, float) - c) * k + (150, 115)) * 16).astype(np.int32) for v in p], (205, 225, 200), cv2.LINE_AA, 4)
        if got['b']: w, h = np.array(got['b']) * k / 2; cv2.rectangle(im, (int(150 - w), int(115 - h)), (int(150 + w), int(115 + h)), (40, 40, 40), 1)
        cv2.circle(im, (150, 115), 3, (0, 0, 220), -1); X, Y = (float(v) for v in np.ravel(pc.ll2(*q[3:5], L.area))); cv2.drawMarker(im, (int((X - c[0]) * k + 150), int((Y - c[1]) * k + 115)), (200, 60, 0), cv2.MARKER_CROSS, 8, 1); cv2.putText(im, q[2].replace('\n', ' ')[:22] + ' ' + str(d)[:4] + ('' if m else ' NOT USED'), (4, 14), cv2.FONT_HERSHEY_SIMPLEX, .42, (0, 0, 180), 1, cv2.LINE_AA); T.append(im)
n = 8; T += [np.zeros_like(T[0])] * (-len(T) % n); cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[a:a + n]) for a in range(0, len(T), n)]))
