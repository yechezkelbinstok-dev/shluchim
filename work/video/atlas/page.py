# The whole map on a day, with the countries' names and nothing else, to be looked at:  python3 page.py OUT.png DATE [LON LAT PX_PER_KM [AREA]]
import sys, os, json, pickle, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia, atlas as at, film as fi, prep_common as pc, countries as co
def page(a, area, out, day, lo=28.5, la=53.3, sc=0.78, W=1920, H=1080):
    S = json.load(open(f'{at.D}/{area}/states/states.json')); n = next(k for x, b, k in S if x <= day < b); o = pickle.load(open(f'{at.D}/{area}/states/{n}.pkl', 'rb')); lod = at.level(area, sc)
    cx, cy = pc.ll2(lo, la, area)
    def over(c, M, sc_):
        c.resetMatrix()
        for x, b, t, x0, y0, sz, ls in co.NAMES:
            if x <= day < b:
                X, Y = pc.ll2(x0, y0, area); X, Y = W / 2 + (X - cx) * sc, H / 2 + (Y - cy) * sc; q = t.split('\n')
                for j, v in enumerate(q): fi.text(c, v, X, Y + (j - (len(q) - 1) / 2) * sz * 1.35 + sz * .36, 'm', sz, skia.ColorSetARGB(180, 48, 40, 36), 1, ls, 'c', .8, 8)
        fi.text(c, day[:4], 44, 96, 's', 64)
    im = a.frame(lo, la, sc, [(co.colour(co.GROUP.get(k, k) if day < '1918-10-30' or k not in co.HABS else k, day), at.path(g)) for k, g in o['fills'][lod]], at.lpath(o['lines'][lod]), 0, W, H, over)[0]; cv2.imwrite(out, im); return [k for k, g in o['fills'][lod]]
if __name__ == '__main__':
    # AREA:LON:LAT:SCALE first, then the days
    ar, lo, la, sc = sys.argv[2].split(':'); a = at.Atlas(ar)
    for q in sys.argv[3:]: page(a, ar, f'{sys.argv[1]}{q}.png', q, float(lo), float(la), float(sc)); print(q, flush=True)
