# Pages of country names for the owner to approve: each period's countries, every name's place chosen by eye (Dec 23). A page shows places, not the film's look.
#   python3 -W ignore -I page.py PAGE OUT.png      (run in the work folder's design/)
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from state import *
import shapefile
from shapely.geometry import shape, box
from shapely.ops import transform
from PIL import Image, ImageDraw, ImageFont
U = {'Russian Empire': 'RUSSIAN EMPIRE', 'Polish-Lithuanian Commonwealth': 'POLAND–LITHUANIA', 'Austria': 'AUSTRIA', 'Kingdom of Sweden': 'SWEDEN', 'Kingdom of Prussia': 'PRUSSIA', 'Ottoman Empire': 'OTTOMAN EMPIRE',
     'Crimean Khanate': 'CRIMEAN KHANATE', 'Principality of Moldavia': 'MOLDAVIA', 'Principality of Wallachia': 'WALLACHIA', 'Duchy of Courland': 'COURLAND', 'Duchy of Warsaw': 'DUCHY OF WARSAW', 'Denmark-Norway': 'DENMARK–NORWAY'}
# page: (map, day, title, (west, south, east, north), {name: (text, lon, lat, size, spacing)})
PAGES = {
 'p1770': ('w1745', '1770-01-01', 'THE ALTER REBBE, 1745 TO 1772', (12.5, 45.2, 43.5, 60.6), {
   'POLAND–LITHUANIA': ('POLAND–LITHUANIA', 24.6, 52.75, 30, 10), 'RUSSIAN EMPIRE': ('RUSSIAN EMPIRE', 37.6, 54.6, 34, 13), 'PRUSSIA': ('PRUSSIA', 21.3, 54.15, 14, 2), 'AUSTRIA': ('AUSTRIA', 18.6, 47.9, 24, 9),
   'COURLAND': ('COURLAND', 22.6, 56.75, 13, 1.5), 'MOLDAVIA': ('MOLDAVIA', 27.4, 47.2, 13, 1.5), 'OTTOMAN EMPIRE': ('OTTOMAN\nEMPIRE', 31.3, 47.0, 13, 2), 'CRIMEAN KHANATE': ('CRIMEAN KHANATE', 36.6, 47.2, 15, 3), 'SWEDEN': ('SWEDEN', 14.6, 59.2, 20, 4)}),
 'p1798': ('w1745', '1798-10-01', 'THE ALTER REBBE, 1795 TO 1807', (12.5, 45.2, 43.5, 60.6), {
   'RUSSIAN EMPIRE': ('RUSSIAN EMPIRE', 34.6, 54.0, 34, 13), 'PRUSSIA': ('PRUSSIA', 18.6, 53.0, 24, 9), 'AUSTRIA': ('AUSTRIA', 19.2, 48.4, 26, 10), 'MOLDAVIA': ('MOLDAVIA', 27.2, 47.1, 13, 1.5), 'SWEDEN': ('SWEDEN', 14.6, 59.2, 20, 4)}),
 'p1812': ('w1745', '1812-06-01', 'NAPOLEON INVADES, 1812', (12.5, 45.2, 43.5, 60.6), {
   'RUSSIAN EMPIRE': ('RUSSIAN EMPIRE', 34.6, 54.0, 34, 13), 'PRUSSIA': ('PRUSSIA', 21.0, 54.1, 14, 2), 'DUCHY OF WARSAW': ('DUCHY OF\nWARSAW', 20.4, 52.1, 18, 3), 'AUSTRIA': ('AUSTRIA', 19.6, 47.9, 26, 10), 'MOLDAVIA': ('MOLDAVIA', 26.95, 46.75, 11, 0.5),
   'SWEDEN': ('SWEDEN', 14.6, 59.2, 20, 4)}),
 'p1843': ('w1813', '1843-06-01', 'THE MITTELER REBBE AND THE TZEMACH TZEDEK, 1815 TO 1866', (8.0, 45.2, 43.5, 62.0), {
   'RUSSIAN EMPIRE': ('RUSSIAN EMPIRE', 33.6, 54.6, 34, 13), 'PRUSSIA': ('PRUSSIA', 15.8, 52.6, 24, 8), 'AUSTRIA': ('AUSTRIA', 18.6, 47.9, 28, 11), 'MOLDAVIA': ('MOLDAVIA', 26.95, 46.75, 11, 0.5), 'SWEDEN': ('SWEDEN', 14.7, 60.3, 22, 6), 'DENMARK': ('DENMARK', 9.4, 55.9, 11, 0.5)}),
 'p1897': ('w1813', '1897-09-01', 'THE REBBE MAHARASH AND THE REBBE RASHAB, 1871 TO 1914', (8.0, 45.2, 43.5, 62.0), {
   'RUSSIAN EMPIRE': ('RUSSIAN EMPIRE', 33.6, 54.6, 34, 13), 'PRUSSIA': ('GERMAN EMPIRE', 14.2, 52.4, 22, 6), 'AUSTRIA': ('AUSTRIA–HUNGARY', 18.4, 47.7, 26, 8), 'Kingdom of Romania': ('ROMANIA', 26.6, 45.75, 15, 3), 'SWEDEN': ('SWEDEN', 14.7, 60.3, 22, 6), 'DENMARK': ('DENMARK', 9.4, 56.1, 11, 0.5)}),
}
cv, day, title, (w0, s0, e0, n0), N = PAGES[sys.argv[1]]; M, P = state(cv, day); px, ll = proj(cv)
land = poly(M['land'])
X = [px(lo, la) for lo in (w0, (w0 + e0) / 2, e0) for la in (s0, (s0 + n0) / 2, n0)]
mid = px((w0 + e0) / 2, (s0 + n0) / 2); L_, R_ = px(w0, (s0 + n0) / 2)[0], px(e0, (s0 + n0) / 2)[0]; T_, B_ = px((w0 + e0) / 2, n0)[1], px((w0 + e0) / 2, s0)[1]
W = 2000; q = W / (R_ - L_); H = int((B_ - T_) * q); A = 2; TH = 74; view = box(L_, T_, R_, B_)
pt = lambda c: [((x - L_) * q * A, ((y - T_) * q + TH) * A) for x, y in c]; polys = lambda G: [h for h in getattr(G, 'geoms', [G]) if h.geom_type == 'Polygon' and not h.is_empty]
C = {n: g.intersection(land).intersection(view) for n, g in P.items()}; C = {n: g for n, g in C.items() if g.area > 60}
PAL = ['#9fb189', '#c6b28a', '#a9b7b9', '#c3a79f', '#c9bd98', '#c1aeb2', '#b7c2a2', '#cdb49c', '#a9b7a4']; COL = {}
for n in sorted(C, key=lambda n: -C[n].area):
    used = {COL[m] for m in COL if C[m].distance(C[n]) < 3}; COL[n] = next((c for c in PAL if c not in used), PAL[0])
im = Image.new('RGB', (W * A, (H + TH) * A), '#8fabc0'); d = ImageDraw.Draw(im)
for h in polys(land.intersection(view)): d.polygon(pt(h.exterior.coords), fill='#b9b5a3')
for n, G in C.items():
    for h in polys(G): d.polygon(pt(h.exterior.coords), fill=COL[n])
for n, G in C.items():
    for h in polys(G): d.line(pt(h.exterior.coords), fill='#6d6a5c', width=3)
r = shapefile.Reader('../../ne/ne_10m_lakes', encoding='utf-8', encodingErrors='replace'); ic = [f[0].lower() for f in r.fields[1:]].index('featurecla')
for sr in r.iterShapeRecords():
    b = sr.shape.bbox if sr.shape.points else None
    if not b or sr.record[ic] != 'Lake' or b[2] < w0 or b[0] > e0 or b[3] < s0 or b[1] > n0: continue
    G = transform(lambda lo, la, z=None: px(lo, la), shape(sr.shape.__geo_interface__)).buffer(0)
    if G.area * q * q < 160: continue
    for h in polys(G): d.polygon(pt(h.exterior.coords), fill='#8fabc0', outline='#76899a')
FONT = 'fonts/plex/zYXGKVElMYYaJe8bpLHnCwDKr932-G7dytD-Dmu1swZSAXcomDVmadSDNF5zAA.ttf'
rev = {v: k for k, v in U.items()}
for n, (t, lo, la, sz, ls) in N.items():
    x, y = pt([px(lo, la)])[0]; f = ImageFont.truetype(FONT, int(sz * A * 1.25)); Ls = t.split('\n'); lh = sz * A * 1.45; g = C.get(rev.get(n, n))
    for j, w in enumerate(Ls):
        wd = sum(f.getlength(c) for c in w) + ls * A * (len(w) - 1); cx = x - wd / 2; cy = y + (j - (len(Ls) - 1) / 2) * lh
        if g is not None:
            b = Polygon([((cx + a) / A / q + L_, ((cy + bb) / A - TH) / q + T_) for a, bb in ((0, -sz * A * .45), (wd, -sz * A * .45), (wd, sz * A * .45), (0, sz * A * .45))]); print(f'{n:18s} {w:16s} {b.intersection(g).area / b.area * 100:4.0f}% inside')
        else: print(n, 'NOT ON THIS MAP')
        for c in w: d.text((cx, cy), c, font=f, fill='#2b2a26', anchor='lm', stroke_width=2, stroke_fill='#ece6d6'); cx += f.getlength(c) + ls * A
print('no name:', ', '.join(sorted(U.get(n, n) for n in C if U.get(n, n) not in N and n not in N)))
d.rectangle((0, 0, W * A, TH * A), fill='#2b2a26'); d.text((W * A / 2, TH * A / 2), title, font=ImageFont.truetype(FONT, 36 * A), fill='#f3eee0', anchor='mm')
im.resize((W, H + TH), Image.LANCZOS).save(sys.argv[2]); print(W, H + TH)
