# One page for the owner to approve: Europe 1920s-1938, every country's name in its place (each place chosen by eye, not by a planner)
# Borders: the detailed w1939 map put back to 1933: Austria and Czechoslovakia (Czechia, Slovakia and Transcarpathia of today) whole again, Memel Lithuania's
#   python3 -I page_eu1933.py OUT.png      (run in the work folder's design/)
import json, sys, shapefile
from pyproj import Transformer
from shapely.geometry import Polygon, shape, box
from shapely.ops import unary_union, transform
from PIL import Image, ImageDraw, ImageFont
S = {s['name']: s for s in json.load(open('frames.json'))}['w1939']; M = json.load(open('out/w1939.json'))
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
def px(lo, la, z=None): x, y = T.transform(lo, la); return S['W'] / 2 + (x - xc) * k, S['H'] / 2 - (y - yc) * k
P = {}
for f in M['fills']: P[f['n']] = unary_union([P.get(f['n'], Polygon())] + [Polygon(q[0], [r for r in q[1:] if len(r) > 3]).buffer(0) for q in f['p'] if len(q[0]) > 3])
g = lambda *n: unary_union([P[a] for a in n if a in P])
NE = {}
r = shapefile.Reader('../../ne/ne_10m_admin_1_states_provinces', encoding='utf-8'); F = [q[0] for q in r.fields[1:]]; ia, inn = F.index('admin'), F.index('name')
for sr in r.iterShapeRecords():
    a = sr.record[ia]
    if a in ('Austria', 'Czechia', 'Czech Republic', 'Slovakia', 'Lithuania') or (a == 'Ukraine' and 'akarpat' in sr.record[inn]) or (a == 'Ukraine' and 'ranscarp' in sr.record[inn]):
        NE.setdefault('Czechoslovakia' if a in ('Czechia', 'Czech Republic', 'Slovakia', 'Ukraine') else a, []).append(transform(px, shape(sr.shape.__geo_interface__)).buffer(0.02))
NE = {a: unary_union(v).buffer(-0.02) for a, v in NE.items()}
AT, CS, LT = NE['Austria'], NE['Czechoslovakia'], NE['Lithuania']
C = {'DANZIG': g('Danzig'), 'GERMANY': g('Germany', 'Nazi Germany').difference(unary_union([AT, CS, LT])), 'AUSTRIA': AT, 'CZECHOSLOVAKIA': CS,
     'HUNGARY': g('Hungary').difference(CS), 'POLAND': g('Poland').difference(CS), 'LITHUANIA': g('Lithuania').union(g('Germany', 'Nazi Germany').intersection(LT)),
     'LATVIA': g('Latvia'), 'ESTONIA': g('Estonia'), 'FINLAND': g('Finland'), 'SWEDEN': g('Sweden'), 'NORWAY': g('Norway', 'Kingdom of Norway'), 'DENMARK': g('Denmark'),
     'NETHERLANDS': g('Netherlands'), 'BELGIUM': g('Belgium'), 'LUXEMBOURG': g('Luxembourg'), 'FRANCE': g('France', 'French Third Republic'), 'SWITZERLAND': g('Switzerland', 'Liechtenstein'),
     'ITALY': g('Italy'), 'SPAIN': g('Spain', 'Francoist Spain'), 'PORTUGAL': g('Portugal', 'Estado Novo'), 'UNITED KINGDOM': g('United Kingdom'), 'IRELAND': g('Ireland'),
     'YUGOSLAVIA': g('Yugoslavia'), 'ROMANIA': g('Romania'), 'BULGARIA': g('Bulgaria'), 'GREECE': g('Greece'), 'ALBANIA': g('Albania'), 'TURKEY': g('Turkey'),
     'SOVIET UNION': g('Soviet Union', 'Union of Soviet Socialist Republics')}
# the places: name: (lines, lon, lat, type size on this page, letter spacing)
N = {'UNITED KINGDOM': ('UNITED\nKINGDOM', -1.55, 53.45, 15.5, 1.5), 'IRELAND': ('IRELAND', -7.75, 53.15, 15, 1.5), 'FRANCE': ('FRANCE', 2.45, 46.75, 30, 12), 'SPAIN': ('SPAIN', -3.6, 40.1, 30, 13),
     'PORTUGAL': ('PORTUGAL', -8.12, 39.75, 9.8, 0), 'BELGIUM': ('BELGIUM', 4.75, 50.6, 12, 1), 'NETHERLANDS': ('NETHERLANDS', 5.6, 52.2, 10.5, 0), 'LUXEMBOURG': None,
     'DENMARK': ('DENMARK', 9.35, 55.95, 11.5, 0.5), 'GERMANY': ('GERMANY', 11.2, 51.75, 30, 11), 'SWITZERLAND': ('SWITZERLAND', 8.2, 46.8, 11, 0.5), 'AUSTRIA': ('AUSTRIA', 14.6, 47.5, 16, 4),
     'CZECHOSLOVAKIA': ('CZECHOSLOVAKIA', 16.9, 49.05, 15, 2.5), 'HUNGARY': ('HUNGARY', 19.35, 47.05, 17, 4), 'ITALY': ('ITALY', 12.35, 42.95, 18, 3), 'YUGOSLAVIA': ('YUGOSLAVIA', 18.7, 44.05, 19, 4),
     'ROMANIA': ('ROMANIA', 24.9, 45.85, 23, 8), 'BULGARIA': ('BULGARIA', 25.2, 42.65, 17, 4), 'GREECE': ('GREECE', 21.75, 39.5, 13.5, 1.5), 'ALBANIA': ('ALBANIA', 20.05, 41.05, 8.5, 0), 'TURKEY': None,
     'POLAND': ('POLAND', 22.2, 51.95, 28, 11), 'LITHUANIA': ('LITHUANIA', 23.75, 55.4, 16, 2.5), 'LATVIA': ('LATVIA', 25.4, 56.85, 16, 3), 'ESTONIA': ('ESTONIA', 25.75, 58.75, 15, 2.5), 'FINLAND': ('FINLAND', 26.4, 63.2, 24, 7),
     'SWEDEN': ('SWEDEN', 14.75, 61.9, 20, 4), 'NORWAY': ('NORWAY', 9.6, 61.25, 18, 3), 'SOVIET UNION': ('SOVIET\nUNION', 31.9, 55.2, 26, 9)}
COL = {'DANZIG': '#d3c9a6', 'GERMANY': '#a9b7b9', 'FRANCE': '#c9bd98', 'SPAIN': '#cdb49c', 'PORTUGAL': '#a9b791', 'UNITED KINGDOM': '#b5b98f', 'IRELAND': '#c3ab96', 'BELGIUM': '#c4a79c', 'NETHERLANDS': '#c6b28a', 'LUXEMBOURG': '#a9b791', 'DENMARK': '#c2ac93',
       'SWITZERLAND': '#c3a79f', 'AUSTRIA': '#aebb96', 'CZECHOSLOVAKIA': '#c1aeb2', 'HUNGARY': '#c9bd98', 'ITALY': '#b9b48e', 'YUGOSLAVIA': '#a9b7a4', 'ROMANIA': '#c6b28a', 'BULGARIA': '#c3a79f', 'GREECE': '#a9b7b9', 'ALBANIA': '#c9bd98',
       'TURKEY': '#c1a7a2', 'POLAND': '#c3ab96', 'LITHUANIA': '#c0b48f', 'LATVIA': '#aebb96', 'ESTONIA': '#c2ac93', 'FINLAND': '#b3b795', 'SWEDEN': '#a9b5ae', 'NORWAY': '#bfa99f', 'SOVIET UNION': '#9fb189'}
x0, y1 = px(-11.6, 35.2); x1, y0 = px(35.9, 66.0); W = 2000; q = W / (x1 - x0); H = int((y1 - y0) * q); A = 2
im = Image.new('RGB', (W * A, H * A), '#8fabc0'); d = ImageDraw.Draw(im); pt = lambda c: [((x - x0) * q * A, (y - y0) * q * A) for x, y in c]
polys = lambda G: [h for h in getattr(G, 'geoms', [G]) if h.geom_type == 'Polygon' and not h.is_empty]
land = unary_union([Polygon(p[0]).buffer(0) for p in M['land'] if len(p[0]) > 3]); view = box(x0 - 5, y0 - 5, x1 + 5, y1 + 5)
for h in polys(land.intersection(view)): d.polygon(pt(h.exterior.coords), fill='#b9b5a3')
for n, G in C.items():
    for h in polys(G.intersection(land).intersection(view)): d.polygon(pt(h.exterior.coords), fill=COL[n])
for n, G in C.items():
    for h in polys(G.intersection(land).intersection(view)): d.line(pt(h.exterior.coords), fill='#6d6a5c', width=3)
# the natural lakes (Natural Earth 10m; the map file has only a dozen small ones), no reservoirs: most were dammed later
r = shapefile.Reader('../../ne/ne_10m_lakes', encoding='utf-8', encodingErrors='replace'); F = [q_[0].lower() for q_ in r.fields[1:]]; ic = F.index('featurecla'); names = []
for sr in r.iterShapeRecords():
    if sr.record[ic] != 'Lake' or not sr.shape.points: continue
    b = sr.shape.bbox
    if b[2] < -12 or b[0] > 38 or b[3] < 34 or b[1] > 67: continue
    G = transform(px, shape(sr.shape.__geo_interface__)).buffer(0)
    if G.area < 9: continue
    names.append(str(sr.record[F.index('name')]))
    for h in polys(G):
        d.polygon(pt(h.exterior.coords), fill='#8fabc0', outline='#76899a')
        for q_ in h.interiors: d.polygon(pt(q_.coords), fill='#a9b5ae')
print('lakes:', ', '.join(sorted(names)))
FONT = 'fonts/plex/zYXGKVElMYYaJe8bpLHnCwDKr932-G7dytD-Dmu1swZSAXcomDVmadSDNF5zAA.ttf'
for n, v in N.items():
    if not v: continue
    t, lo, la, sz, ls = v; X, Y = px(lo, la); X, Y = (X - x0) * q * A, (Y - y0) * q * A; f = ImageFont.truetype(FONT, int(sz * A * 1.25)); L = t.split('\n'); lh = sz * A * 1.45
    for j, w in enumerate(L):
        wd = sum(f.getlength(c) for c in w) + ls * A * (len(w) - 1); cx = X - wd / 2; cy = Y + (j - (len(L) - 1) / 2) * lh
        inside = Polygon([((cx + a) / A / q + x0, (cy + b) / A / q + y0) for a, b in ((0, -sz * A * .45), (wd, -sz * A * .45), (wd, sz * A * .45), (0, sz * A * .45))]); land_n = C[n].intersection(land)
        print(f'{n:15s} {w:15s} inside its country {inside.intersection(land_n).area / inside.area * 100:4.0f}%')
        for c in w: d.text((cx, cy), c, font=f, fill='#2b2a26', anchor='lm', stroke_width=2, stroke_fill='#ece6d6'); cx += f.getlength(c) + ls * A
d.rectangle((0, 0, W * A, 74 * A), fill='#2b2a26'); d.text((W * A / 2, 37 * A), 'EUROPE, 1929 TO 1938: WHERE EVERY COUNTRY NAME SITS', font=ImageFont.truetype(FONT, 38 * A), fill='#f3eee0', anchor='mm')
im.resize((W, H), Image.LANCZOS).save(sys.argv[1]); print(W, H)
