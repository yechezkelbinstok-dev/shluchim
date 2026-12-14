# Who holds each part of pre-war Poland, 31 Aug - 13 Oct 1939, on the w1939pl map grid (half its resolution).
# Rewritten Dec 14 in the way of zones1940.py, after the owner (Dec 13: "I hate jumps"; the fronts must slide). The old version
# was traced from the owner's "World War II Every Day" video, day by day; that trace is rough (all of Greater Poland German on
# the 2nd, when Poznan fell on the 10th) and its days are uneven, so the fronts went in steps.
# Now the moment each piece of ground changes hands is worked out from the days the towns were taken (the lists below, with
# sources) and the days the borders were crossed. Between them it is filled in smoothly over the land (each place takes the
# average of the places round it), so a front moves steadily; then no ground changes hands before the side taking it reaches it
# over land; then a speed limit on the picture, with the clip's clock slowed on the busy days (out/zones1939_pace.json).
# Who took what: the Germans from 1 Sep, from Germany, East Prussia, Danzig and Slovakia; the Soviets from 17 Sep, from the
# east. A place goes to whichever arrives first. Ground the Germans took east of the line agreed at the end (the month map of
# 31 Oct 1939: Bialystok, Brest, the land west of Lemberg) goes over to the Soviets as they arrive (20-29 Sep). The Soviets'
# furthest line, where they were stopped at 18:00 on 29 Sep (Siedlce - Lukow - Wlodawa - Piaski - Tarnogrod), and Suwalki, both
# left to Germany by the treaty of 28 Sep, go back to the Germans 5-12 Oct as the Red Army pulls back to the Bug.
# Output: out/zones1939.bin (0 Poland, 1 Germany, 2 Soviet Union, 255 outside), out/zones1939.json, out/zones1939_pace.json and a
# check sheet, out/zones1939_check.jpg. zones_dated.py carries it on to the annexations.
import json, sys, time, datetime, heapq, numpy as np, cv2, scipy.ndimage as nd
import scipy.sparse as sp, scipy.sparse.linalg as spl
from pyproj import Transformer
from shapely.geometry import Polygon, shape
from shapely.ops import unary_union
S = {s['name']: s for s in json.load(open('frames.json'))}['w1939pl']; R = 0.5
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
# the grid reaches PX map pixels past the w1939pl map's east edge and PB past its foot, so all of Poland is on it (its north-east
# corner by Latvia, to 28.4 E, and its south tip on the Dniester); same top left, so journey.html needs no offset
PX, PB = 400, 200
W, H = int((S['W'] + PX) * R), int((S['H'] + PB) * R)
def px(lo, la): x, y = T.transform(np.asarray(lo), np.asarray(la)); return np.stack([(S['W'] / 2 + (x - xc) * k) * R, (S['H'] / 2 - (y - yc) * k) * R], -1)
TI = Transformer.from_crs(S['proj'], 'EPSG:4326', always_xy=True)
def lonlat(X, Y): return TI.transform((np.asarray(X, float) / R - S['W'] / 2) / k + xc, yc - (np.asarray(Y, float) / R - S['H'] / 2) / k)
def raster(polys):
    m = np.zeros((H, W), np.uint8)
    for p in polys:
        rings = [np.round(px(*np.array(r).T)).astype(np.int32) for r in p]
        cv2.fillPoly(m, [rings[0]], 1)
        for h in rings[1:]: cv2.fillPoly(m, [h], 0)
    return m.astype(bool)
def rasterg(g):
    return raster([[list(q.exterior.coords)] + [list(i.coords) for i in q.interiors] for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and not q.is_empty])
FILM = json.load(open('../film/ww2_zone_borders.json'))   # = data/history-ww2-zone-borders.json (setup_workdir.sh puts it there)
ff = lambda names: raster([rr for f in FILM['sets']['S1939-09']['f'] if f['n'] in names for rr in f['r']])
POL = ff(('Poland',))
km = 1 / (S['k'] * R); kmr = km * np.cos(np.radians(52))   # km per grid pixel; on the ground in Poland (the map is Mercator)
t0 = datetime.datetime(1939, 8, 31)                          # day 0 (journeys/pl1939.py 'day0')
day = lambda d: (datetime.datetime.fromisoformat(d) - t0).total_seconds() / 86400
USSR = ff(('Soviet Union', 'Union of Soviet Socialist Republics')) & ~POL
GH = ff(('Germany', 'Nazi Germany', 'Danzig', 'Slovakia', 'Protectorate of Bohemia and Moravia')) & ~POL
lab_, n_ = nd.label(GH, structure=np.ones((3, 3)))           # (the big pieces only: Germany with Slovakia, and East Prussia; no specks
sz = nd.sum(GH, lab_, range(1, n_ + 1)); GH = np.isin(lab_, 1 + np.nonzero(sz > 2000)[0])   # along the coasts)
EDGE = np.zeros_like(POL); EDGE[:, -1] = True                # (the grid's east edge, past the Soviet border, counts as the Soviet side)
SH = USSR | (EDGE & ~POL)
# ---- the end: who holds what in the month map of 31 Oct 1939 (as in zones_dated.py)
def topo(path, obj):
    Tj = json.load(open(path)); sc, tr = Tj['transform']['scale'], Tj['transform']['translate']; arcs = []
    for a in Tj['arcs']:
        x = y = 0; pts = []
        for dx, dy in a: x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)
    def ring(ix):
        out = []
        for i in ix: p = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p if not out else p[1:]
        return out
    feats = []
    for gm in Tj['objects'][obj]['geometries']:
        t = gm.get('type')
        if t == 'Polygon': g = {'type': 'Polygon', 'coordinates': [ring(r) for r in gm['arcs']]}
        elif t == 'MultiPolygon': g = {'type': 'MultiPolygon', 'coordinates': [[ring(r) for r in p] for p in gm['arcs']]}
        else: continue
        feats.append((gm.get('properties', {}), shape(g).buffer(0)))
    return feats
STAN = topo('../film/ww2_borders.topojson', 'borders')
CAN = {'Nazi Germany': 'Germany', 'Union of Soviet Socialist Republics': 'Soviet Union'}
held = lambda owner, month: unary_union([g for p, g in STAN if p['date'] == month and CAN.get(p['name'], p['name']) == owner])
lab = np.zeros((H, W), np.uint8)
for i, o in enumerate(('Germany', 'General Government', 'Slovakia', 'Soviet Union', 'Lithuania'), 1): lab[rasterg(held(o, '1939-10-31'))] = i
_, (iy, ix) = nd.distance_transform_edt(lab == 0, return_indices=True); lab = np.where(lab == 0, lab[iy, ix], lab)
FG = POL & (lab <= 3) & (lab > 0); FS = POL & (lab >= 4)                 # German, Soviet at the end
FDE = POL & (lab == 1)
print('end: German', round(FG.sum() * kmr * kmr), 'km2, Soviet', round(FS.sum() * kmr * kmr), 'km2', flush=True)
# ---- the Soviets' furthest line, stopped at 18:00 on 29 Sep, west of the line of the end (RU = ru Wikipedia, "Польский поход
# Красной армии (1939)": 08:00 29 Sep the line Sokolow Podlaski - Siedlce - Lukow; Malkinia and Kosow Lacki 19:00; Wlodawa -
# Puchaczow - Piaski, Piaski 12:00 28 Sep, Lublin found German; 14:00 29 Sep Olszanka - Krzonow - Tarnowka - Zakrzew; Bukowina -
# Dobcza - Tarnogrod; Lubaczow and Cieszanow 28 Sep; Przemysl 09:00 29 Sep. Between Lukow and Wlodawa, where Kleeberg's group
# (SGO Polesie) was, and the places of the 14:00 line, '-': placed by where they lie)
SOVLINE = [(22.03, 52.72), (22.15, 52.60), (22.24, 52.41), (22.29, 52.17), (22.39, 51.93), (22.78, 51.98), (23.21, 51.79), (23.55, 51.55),
           (23.00, 51.33), (22.85, 51.14), (22.70, 51.00), (22.50, 50.92), (22.62, 50.62), (22.74, 50.36), (22.83, 50.26), (22.95, 50.10),
           (22.80, 49.92), (22.77, 49.78), (22.6, 49.0)]
S29 = rasterg(Polygon(SOVLINE + [(27.0, 49.0), (27.0, 52.72)]).buffer(0)) & POL & FG & ~FDE
# Suwalki: the Soviets' from 24 Sep (RU: Suwalki 14:30), left to Germany (the month map's Germany north of Augustow)
LOF, LAF = (np.asarray(a, np.float32) for a in lonlat(*np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)))
SUW = FDE & (LOF > 22.4) & (LAF > 53.85)
SOVF = FS | S29 | SUW                                         # all the Soviets ever held
BACK = S29 | SUW                                              # and gave back in October
print('Soviet past the end line:', round(S29.sum() * kmr * kmr), 'km2 by Lublin,', round(SUW.sum() * kmr * kmr), 'km2 Suwalki', flush=True)
# ---- what is known. (src: W = en Wikipedia, "Timeline of the 1939 invasion of Poland" and "Invasion of Poland"; D = de
# Wikipedia, "Ueberfall auf Polen"; K = "Wojna obronna 1939" (1wrzesnia39.pl), its day-by-day calendar; H = warhist.pl, the
# campaign's calendar; RU = above, with the hours; '-' = worked out, not recorded: placed by where the town lies between
# documented ones and by the line it lay on. A massacre the timeline records in a town on some day (W) sets the latest day)
GTOWNS = [
 # the Corridor and the coast: the Brda crossed 2 Sep, the Vistula reached 3 Sep (W); Bydgoszcz entered 5 Sep (K); Westerplatte
 # 7 Sep; Gdynia entered 13 Sep, Kepa Oksywska to 19 Sep; Hel to 1 Oct 14:00 (W, K)
 ('Chojnice', 17.56, 53.70, '1939-09-01T14:00', '-'), ('Tczew', 18.78, 54.09, '1939-09-01T16:00', '-'), ('Koscierzyna', 17.98, 54.12, '1939-09-02T12:00', '-'),
 ('Starogard', 18.53, 53.96, '1939-09-02T12:00', '-'), ('Kartuzy', 18.20, 54.33, '1939-09-03T12:00', '-'), ('Tuchola', 17.86, 53.59, '1939-09-02T12:00', '-'),
 ('Swiecie', 18.45, 53.41, '1939-09-03T12:00', '-'), ('Chelmno', 18.42, 53.35, '1939-09-04T06:00', '-'), ('Grudziadz', 18.75, 53.48, '1939-09-04T12:00', '-'),
 ('Brodnica', 19.40, 53.26, '1939-09-03T18:00', '-'), ('Wabrzezno', 18.95, 53.28, '1939-09-04T18:00', '-'), ('Bydgoszcz', 18.01, 53.12, '1939-09-05T12:00', 'K'),
 ('Torun', 18.60, 53.01, '1939-09-07T12:00', '-'), ('Wejherowo', 18.24, 54.61, '1939-09-09T12:00', '-'), ('Puck', 18.41, 54.72, '1939-09-10T12:00', '-'),
 ('Wladyslawowo', 18.40, 54.79, '1939-09-11T12:00', '-'), ('Chalupy', 18.50, 54.76, '1939-09-12T12:00', '-'), ('Gdynia', 18.53, 54.52, '1939-09-13T18:00', 'W'), ('Rypin', 19.41, 53.07, '1939-09-06T12:00', '-'),
 ('Lipno', 19.18, 52.84, '1939-09-07T18:00', '-'), ('Wloclawek', 19.07, 52.65, '1939-09-13T12:00', '-'), ('Inowroclaw', 18.26, 52.80, '1939-09-09T12:00', '-'),
 # Greater Poland, which the Poznan Army left in the first days to go east (W): Klecko taken the evening of 8 Sep (W); Wagrowiec,
 # Mogilno by the days of the massacres there (7, 11 Sep, W); Kostrzyn 10 Sep (W); Sieradz by 4 Sep (K); Uniejow by 6 Sep (W)
 ('Leszno', 16.57, 51.84, '1939-09-02T18:00', '-'), ('Rawicz', 16.86, 51.61, '1939-09-02T12:00', '-'), ('Wolsztyn', 16.12, 52.12, '1939-09-03T12:00', '-'),
 ('Miedzychod', 15.89, 52.60, '1939-09-03T12:00', '-'), ('Czarnkow', 16.56, 52.90, '1939-09-04T12:00', '-'), ('Krotoszyn', 17.43, 51.70, '1939-09-03T18:00', '-'),
 ('Ostrow Wlkp', 17.81, 51.65, '1939-09-04T12:00', '-'), ('Kalisz', 18.09, 51.76, '1939-09-04T12:00', '-'), ('Kepno', 17.99, 51.28, '1939-09-02T06:00', '-'),
 ('Wielun', 18.57, 51.22, '1939-09-01T18:00', '-'), ('Sieradz', 18.73, 51.60, '1939-09-04T12:00', 'K'), ('Wagrowiec', 17.20, 52.81, '1939-09-07T12:00', 'W'),
 ('Szamotuly', 16.58, 52.61, '1939-09-07T12:00', '-'), ('Klecko', 17.43, 52.63, '1939-09-08T20:00', 'W'), ('Poznan', 16.93, 52.41, '1939-09-10T12:00', '-'),
 ('Kostrzyn', 17.23, 52.40, '1939-09-10T12:00', 'W'), ('Gniezno', 17.60, 52.53, '1939-09-11T12:00', '-'), ('Mogilno', 17.95, 52.66, '1939-09-11T12:00', 'W'),
 ('Wrzesnia', 17.57, 52.33, '1939-09-11T18:00', '-'), ('Slupca', 17.87, 52.29, '1939-09-12T12:00', '-'), ('Konin', 18.25, 52.22, '1939-09-12T18:00', '-'),
 ('Uniejow', 18.79, 52.05, '1939-09-06T12:00', 'W'), ('Turek', 18.50, 52.02, '1939-09-06T18:00', '-'), ('Kolo', 18.64, 52.20, '1939-09-13T12:00', '-'),
 # the Bzura: the Poles struck south from 9 Sep and took back Leczyca (10 Sep) and Lowicz (11 Sep) (K); the battle's main
 # clashes ended 18 Sep, the last of them reached Warsaw and Modlin through the Kampinos forest (W). Drawn: the ground stays
 # Polish until the battle is lost, '-'
 ('Leczyca', 19.20, 52.06, '1939-09-15T12:00', '-'), ('Kutno', 19.36, 52.23, '1939-09-16T12:00', '-'), ('Gostynin', 19.46, 52.43, '1939-09-15T18:00', '-'),
 ('Gabin', 19.73, 52.40, '1939-09-17T06:00', '-'), ('Lowicz', 19.94, 52.11, '1939-09-16T18:00', '-'), ('Sochaczew', 20.24, 52.23, '1939-09-18T06:00', '-'),
 ('Ilow', 19.98, 52.34, '1939-09-18T06:00', '-'), ('Brochow', 20.27, 52.30, '1939-09-18T18:00', '-'), ('Kampinos', 20.46, 52.27, '1939-09-19T12:00', '-'),
 ('Lomianki', 20.88, 52.33, '1939-09-20T06:00', '-'),
 # Silesia and Krakow: the battles at Pszczyna and Jordanow 1-2 Sep and Wegierska Gorka 1-3 Sep (W); Czestochowa, Sosnowiec,
 # Siewierz by 4 Sep (W: massacres there that day); Kazimierza Wielka 5 Sep; Krakow 6 Sep (W); Starachowice 7 Sep (W)
 ('Cieszyn', 18.63, 49.75, '1939-09-01T12:00', '-'), ('Rybnik', 18.54, 50.10, '1939-09-02T06:00', '-'), ('Pszczyna', 18.95, 49.98, '1939-09-02T18:00', 'W'),
 ('Bielsko', 19.04, 49.82, '1939-09-03T12:00', '-'), ('Wegierska Gorka', 19.11, 49.61, '1939-09-03T18:00', 'W'), ('Zywiec', 19.19, 49.69, '1939-09-04T06:00', '-'),
 ('Jordanow', 19.83, 49.65, '1939-09-02T18:00', 'W'), ('Nowy Targ', 20.03, 49.48, '1939-09-02T06:00', '-'), ('Myslenice', 19.94, 49.83, '1939-09-04T12:00', '-'),
 ('Katowice', 19.02, 50.26, '1939-09-04T06:00', '-'), ('Chorzow', 18.95, 50.30, '1939-09-04T06:00', '-'), ('Sosnowiec', 19.13, 50.29, '1939-09-04T12:00', 'W'),
 ('Siewierz', 19.23, 50.47, '1939-09-03T18:00', 'W'), ('Czestochowa', 19.12, 50.81, '1939-09-03T12:00', 'W'), ('Zawiercie', 19.42, 50.49, '1939-09-04T12:00', '-'),
 ('Olkusz', 19.56, 50.28, '1939-09-05T06:00', '-'), ('Chrzanow', 19.40, 50.14, '1939-09-05T06:00', '-'), ('Krakow', 19.945, 50.065, '1939-09-06T12:00', 'W'),
 ('Wieliczka', 20.06, 49.99, '1939-09-06T18:00', '-'), ('Limanowa', 20.42, 49.71, '1939-09-05T18:00', '-'), ('Nowy Sacz', 20.69, 49.62, '1939-09-06T12:00', '-'),
 ('Bochnia', 20.43, 49.97, '1939-09-07T06:00', '-'), ('Tarnow', 20.99, 50.01, '1939-09-07T18:00', '-'), ('Gorlice', 21.16, 49.65, '1939-09-07T12:00', '-'),
 ('Jaslo', 21.47, 49.75, '1939-09-08T12:00', '-'), ('Krosno', 21.77, 49.69, '1939-09-09T06:00', '-'), ('Dukla', 21.68, 49.56, '1939-09-08T06:00', '-'),
 ('Sanok', 22.20, 49.56, '1939-09-09T18:00', '-'), ('Lesko', 22.33, 49.47, '1939-09-10T12:00', '-'), ('Debica', 21.41, 50.05, '1939-09-08T12:00', '-'),
 ('Mielec', 21.42, 50.29, '1939-09-08T18:00', '-'), ('Rzeszow', 22.00, 50.04, '1939-09-10T12:00', '-'), ('Kazimierza Wielka', 20.49, 50.27, '1939-09-05T18:00', 'W'),
 ('Miechow', 20.01, 50.36, '1939-09-05T12:00', '-'), ('Pinczow', 20.53, 50.52, '1939-09-06T12:00', '-'), ('Busko', 20.72, 50.47, '1939-09-07T06:00', '-'),
 ('Szczucin', 21.07, 50.31, '1939-09-08T18:00', '-'), ('Jedrzejow', 20.30, 50.64, '1939-09-06T06:00', '-'), ('Kielce', 20.63, 50.87, '1939-09-06T18:00', '-'),
 # the middle: Lodz 9 Sep, the outskirts of Warsaw (Ochota) 8 Sep, Skierniewice 10 Sep; Mszczonow and Ciepielow by 8 Sep,
 # Piaseczno and Rawa Mazowiecka by 10 Sep, Karczew (by Otvotsk, across the Vistula) by 11 Sep (W: massacres); Radom's pocket
 # gave up 12 Sep (D); Sandomierz 12 Sep (W)
 ('Radomsko', 19.45, 51.07, '1939-09-03T18:00', '-'), ('Belchatow', 19.37, 51.37, '1939-09-04T18:00', '-'), ('Piotrkow', 19.70, 51.41, '1939-09-05T18:00', '-'),
 ('Tomaszow Maz', 20.01, 51.53, '1939-09-06T12:00', '-'), ('Opoczno', 20.28, 51.38, '1939-09-06T18:00', '-'), ('Konskie', 20.41, 51.19, '1939-09-07T06:00', '-'),
 ('Pabianice', 19.35, 51.66, '1939-09-07T12:00', '-'), ('Lodz', 19.457, 51.759, '1939-09-09T06:00', 'W'), ('Zgierz', 19.41, 51.86, '1939-09-09T12:00', '-'),
 ('Brzeziny', 19.75, 51.80, '1939-09-08T12:00', '-'), ('Rawa Maz', 20.25, 51.76, '1939-09-08T06:00', 'W'), ('Skierniewice', 20.15, 51.96, '1939-09-10T12:00', 'W'),
 ('Mszczonow', 20.52, 51.97, '1939-09-08T06:00', 'W'), ('Grojec', 20.87, 51.87, '1939-09-08T06:00', '-'), ('Piaseczno', 21.02, 52.07, '1939-09-09T12:00', 'W'),
 ('Warsaw-Ochota', 20.86, 52.17, '1939-09-08T12:00', 'W'), ('Gora Kalwaria', 21.21, 51.98, '1939-09-10T12:00', '-'), ('Karczew', 21.25, 52.08, '1939-09-11T06:00', 'W'),
 ('Otvotsk', 21.26, 52.105, '1939-09-12T18:00', '-'), ('Starachowice', 21.07, 51.04, '1939-09-07T12:00', 'W'), ('Radom', 21.15, 51.40, '1939-09-07T18:00', '-'),
 ('Ilza', 21.24, 51.16, '1939-09-09T18:00', '-'), ('Ostrowiec', 21.39, 50.93, '1939-09-08T12:00', '-'), ('Ciepielow', 21.58, 51.25, '1939-09-08T06:00', 'W'),
 ('Zwolen', 21.59, 51.36, '1939-09-10T06:00', '-'), ('Kozienice', 21.55, 51.58, '1939-09-10T12:00', '-'), ('Opatow', 21.42, 50.80, '1939-09-09T06:00', '-'),
 ('Sandomierz', 21.75, 50.68, '1939-09-12T12:00', 'W'), ('Tarnobrzeg', 21.68, 50.57, '1939-09-12T06:00', '-'),
 # north of Warsaw: Mlawa held to the morning of 4 Sep (H: the last defenders left at 07:00); Rozan left in the night of 5/6 Sep
 # (W); Wyszkow by 9 Sep (W: massacre); Modlin approached 11 Sep (W)
 ('Dzialdowo', 20.18, 53.24, '1939-09-01T18:00', '-'), ('Mlawa', 20.38, 53.11, '1939-09-04T07:00', 'H'), ('Przasnysz', 20.88, 53.02, '1939-09-03T18:00', '-'),
 ('Myszyniec', 21.35, 53.38, '1939-09-02T12:00', '-'), ('Makow', 21.10, 52.86, '1939-09-05T18:00', '-'), ('Ciechanow', 20.62, 52.88, '1939-09-05T12:00', '-'),
 ('Sierpc', 19.67, 52.86, '1939-09-06T12:00', '-'), ('Plock', 19.71, 52.55, '1939-09-09T12:00', '-'), ('Plonsk', 20.37, 52.62, '1939-09-08T06:00', '-'),
 ('Rozan', 21.40, 52.89, '1939-09-06T03:00', 'W'), ('Pultusk', 21.08, 52.70, '1939-09-07T12:00', '-'), ('Nasielsk', 20.80, 52.59, '1939-09-08T18:00', '-'),
 ('Wyszkow', 21.46, 52.59, '1939-09-09T06:00', 'W'), ('Serock', 21.07, 52.51, '1939-09-10T06:00', '-'), ('Modlin-north', 20.62, 52.50, '1939-09-11T12:00', 'W'),
 ('Legionowo', 20.93, 52.40, '1939-09-13T12:00', '-'), ('Radzymin', 21.18, 52.42, '1939-09-13T06:00', '-'), ('Warsaw-Praga', 21.17, 52.28, '1939-09-15T12:00', 'D'),
 ('Ostroleka', 21.58, 53.08, '1939-09-09T12:00', '-'), ('Kolno', 21.93, 53.41, '1939-09-07T12:00', '-'), ('Wizna', 22.38, 53.19, '1939-09-10T12:00', '-'),
 ('Lomza', 22.07, 53.18, '1939-09-12T12:00', '-'), ('Ostrow Maz', 21.89, 52.80, '1939-09-10T12:00', '-'), ('Grajewo', 22.45, 53.65, '1939-09-10T18:00', '-'),
 ('Zambrow', 22.25, 52.99, '1939-09-12T18:00', '-'), ('Wysokie Maz', 22.52, 52.92, '1939-09-12T06:00', '-'), ('Monki', 22.80, 53.40, '1939-09-14T12:00', '-'),
 ('Bialystok', 23.162, 53.133, '1939-09-15T12:00', '-'), ('Ciechanowiec', 22.50, 52.68, '1939-09-12T18:00', '-'), ('Bransk', 22.84, 52.74, '1939-09-13T06:00', '-'),
 ('Wysokie Lit', 23.52, 52.25, '1939-09-15T06:00', '-'), ('Sokolka', 23.50, 53.41, '1939-09-17T12:00', '-'), ('Bielsk Podl', 23.19, 52.77, '1939-09-13T18:00', '-'),
 ('Hajnowka', 23.58, 52.74, '1939-09-15T12:00', '-'), ('Kamieniec', 23.82, 52.40, '1939-09-14T12:00', '-'), ('Brest', 23.686, 52.098, '1939-09-17T06:00', 'W'),
 ('Kobryn', 24.36, 52.21, '1939-09-18T12:00', '-'),
 # east of Warsaw and the Lublin side: Lublin 18 Sep (W); Kock, where Kleeberg's group fought 2-6 Oct and gave up on the 6th
 # (W, K)
 ('Minsk Maz', 21.56, 52.18, '1939-09-13T12:00', '-'), ('Kaluszyn', 21.81, 52.21, '1939-09-13T18:00', '-'), ('Wegrow', 22.02, 52.40, '1939-09-12T18:00', '-'),
 ('Sokolow Podl', 22.24, 52.41, '1939-09-13T18:00', '-'), ('Siedlce', 22.29, 52.17, '1939-09-14T12:00', '-'), ('Garwolin', 21.62, 51.90, '1939-09-13T06:00', '-'),
 ('Lukow', 22.39, 51.93, '1939-09-16T06:00', '-'), ('Miedzyrzec', 22.78, 51.98, '1939-09-16T12:00', '-'), ('Biala Podl', 23.13, 52.03, '1939-09-16T18:00', '-'),
 ('Deblin', 21.85, 51.56, '1939-09-14T18:00', '-'), ('Pulawy', 21.97, 51.42, '1939-09-15T06:00', '-'), ('Krasnik', 22.22, 50.92, '1939-09-16T12:00', '-'),
 ('Lublin', 22.568, 51.247, '1939-09-18T12:00', 'W'), ('Janow Lub', 22.41, 50.71, '1939-09-16T06:00', '-'), ('Bilgoraj', 22.72, 50.54, '1939-09-16T18:00', '-'),
 ('Krasnystaw', 23.17, 50.98, '1939-09-19T12:00', '-'), ('Zamosc', 23.25, 50.72, '1939-09-17T18:00', '-'), ('Lubartow', 22.61, 51.46, '1939-09-20T12:00', '-'),
 # (round Kock, where Kleeberg's group came from the east at the end of September: German only after it gave up, '-')
 ('Radzyn', 22.62, 51.78, '1939-10-06T18:00', '-'), ('Parczew', 22.90, 51.64, '1939-10-07T12:00', '-'), ('Ostrow Lub', 22.85, 51.49, '1939-10-07T06:00', '-'),
 # the south-east: the San crossed by Przemysl 10 Sep, the fortress 15 Sep, Lemberg reached 12 Sep (W, D); the German line on the
 # evening of 17 Sep (RU, the Kiev district's order): south-east of Sambor, west of Lemberg, east of Jaworow, the road Tomaszow -
 # Lubycza - Rawa Ruska, Komarno, Janow (there by then: Komarno and Janow, on the way the Germans came to Lemberg on the 12th, '-'
 # earlier)
 ('Jaroslaw', 22.68, 50.02, '1939-09-11T12:00', '-'), ('Radymno', 22.82, 49.94, '1939-09-12T12:00', '-'), ('Przemysl', 22.77, 49.78, '1939-09-15T12:00', 'W'),
 ('Lubaczow', 23.12, 50.16, '1939-09-14T18:00', '-'), ('Ustrzyki', 22.59, 49.43, '1939-09-11T06:00', '-'), ('Chyrow', 22.85, 49.53, '1939-09-11T12:00', '-'),
 ('Sambor', 23.20, 49.52, '1939-09-11T18:00', '-'), ('Turka', 23.03, 49.15, '1939-09-16T12:00', '-'), ('Drohobycz', 23.51, 49.35, '1939-09-17T12:00', '-'),
 ('Boryslaw', 23.42, 49.29, '1939-09-17T06:00', '-'), ('Komarno', 23.70, 49.62, '1939-09-13T12:00', '-'), ('Grodek', 23.65, 49.79, '1939-09-12T18:00', '-'), ('Rudki', 23.49, 49.65, '1939-09-12T06:00', '-'), ('Mosciska', 23.12, 49.80, '1939-09-13T12:00', '-'),
 ('Lemberg-west', 23.93, 49.84, '1939-09-12T18:00', 'W'), ('Janow', 23.73, 49.92, '1939-09-14T12:00', '-'), ('Jaworow', 23.39, 49.94, '1939-09-15T18:00', 'RU'),
 ('Tomaszow Lub', 23.42, 50.45, '1939-09-17T18:00', 'RU'), ('Lubycza', 23.52, 50.34, '1939-09-17T18:00', 'RU'), ('Rawa Ruska', 23.61, 50.23, '1939-09-17T18:00', 'RU'),
 ('Zolkiew', 23.97, 50.05, '1939-09-18T18:00', '-'), ('Belz', 24.01, 50.38, '1939-09-19T12:00', '-'),
]
# the spearheads: a filling-in between scattered towns blunts a fast, narrow advance (the ground beside the road is later, so
# the road's towns came out late), so along these roads the days are given every few km, between the towns on them ('-' the
# towns between). The 1st Mountain Division from Sanok by Sambor and Grodek to Lemberg, reached 12 Sep (W); Guderian's corps from
# Wizna (10 Sep) to Brest, attacked 14 Sep (D); the 4th Panzer Division to the outskirts of Warsaw, 8 Sep (W); north up the
# Warta from Sieradz to Uniejow (by 6 Sep, W); from Radom to Ciepielow (by 8 Sep, W)
ROUTES = [[(22.20, 49.56, '1939-09-09T18:00'), (22.85, 49.53, '1939-09-11T06:00'), (23.20, 49.52, '1939-09-11T18:00'), (23.49, 49.65, '1939-09-12T03:00'),
           (23.65, 49.79, '1939-09-12T09:00'), (23.93, 49.84, '1939-09-12T18:00')],
          [(22.38, 53.19, '1939-09-10T12:00'), (22.30, 53.03, '1939-09-11T12:00'), (22.52, 52.92, '1939-09-12T00:00'), (22.84, 52.74, '1939-09-12T18:00'),
           (23.19, 52.77, '1939-09-13T12:00'), (23.82, 52.40, '1939-09-14T06:00'), (23.70, 52.15, '1939-09-14T18:00')],
          [(19.12, 50.81, '1939-09-03T12:00'), (19.45, 51.07, '1939-09-04T06:00'), (19.70, 51.41, '1939-09-05T12:00'), (20.01, 51.53, '1939-09-06T12:00'),
           (20.25, 51.76, '1939-09-07T12:00'), (20.52, 51.97, '1939-09-08T00:00'), (20.86, 52.17, '1939-09-08T12:00')],
          [(18.73, 51.60, '1939-09-04T12:00'), (18.79, 52.05, '1939-09-06T12:00')],
          [(21.15, 51.40, '1939-09-07T18:00'), (21.58, 51.25, '1939-09-08T06:00')]]
# where the Germans never got: the Soviets took it from the Poles (RU). Each is given a day a little after the Soviets came (so
# the Soviets are first there, and the times between it and the German towns stay gentle: at day 60 they were pulled far up)
NEVER = [('Suwalki', 22.93, 54.10, 28), ('Augustow', 22.98, 53.84, 28), ('Sejny', 23.35, 54.11, 28), ('Grodno', 23.83, 53.68, 25), ('Wolkowysk', 24.47, 53.16, 25),
         ('Lida', 25.30, 53.89, 25), ('Vilna', 25.28, 54.69, 25), ('Slonim', 25.32, 53.09, 25), ('Baranowicze', 26.02, 53.13, 25), ('Pruzany', 24.46, 52.56, 25),
         ('Pinsk', 26.07, 52.11, 25), ('Kowel', 24.72, 51.21, 25), ('Lutsk', 25.33, 50.75, 25), ('Wlodzimierz', 24.33, 50.85, 25), ('Hrubieszow', 23.89, 50.81, 32),
         ('Chelm', 23.47, 51.13, 32), ('Wlodawa', 23.55, 51.55, 32), ('Sokal', 24.28, 50.48, 25), ('Lemberg', 24.03, 49.84, 25), ('Stryj', 23.85, 49.26, 25),
         ('Stanislawow', 24.71, 48.92, 25), ('Tarnopol', 25.59, 49.55, 25), ('Zloczow', 24.90, 49.81, 25), ('Kolomyja', 25.04, 48.53, 25), ('Sarny', 26.60, 51.34, 25)]
# the pockets: Warsaw to its capitulation (signed 28 Sep, K), Modlin to the 29th (K), Kepa Oksywska to 19 Sep (K), Hel to 14:00 on
# 1 Oct (W), Kock to 6 Oct (W): at their last size in km, closing over the last ten hours ('-' the size)
GPOCKETS = [('Warsaw', 21.012, 52.23, '1939-09-28T12:00', 'K', 8), ('Modlin', 20.70, 52.43, '1939-09-29T08:00', 'K', 5),
            ('Kepa Oksywska', 18.50, 54.565, '1939-09-19T12:00', 'K', 4), ('Hel', 18.80, 54.61, '1939-10-01T14:00', 'W', 17),
            ('Kock', 22.45, 51.64, '1939-10-06T10:00', 'W', 14)]
# and round three of them, the days the Germans closed in on each side: Warsaw from the south-west 8 Sep (W: Ochota), the east
# (Praga) 15 Sep (D, K); the north-west stayed open to the Kampinos forest, through which the last of the Bzura armies came, to
# 19-20 Sep (W); Modlin approached from the north 11 Sep (W); Kock ('-': German on its west side once they were over the Vistula,
# its east side after Kleeberg gave up). The rest '-'
GRINGS = [('Warsaw', 21.012, 52.23, 9.5, [(0, '1939-09-13T12:00'), (45, '1939-09-13T06:00'), (90, '1939-09-15T12:00'), (135, '1939-09-13T12:00'),
                                          (180, '1939-09-09T12:00'), (225, '1939-09-08T12:00'), (270, '1939-09-09T18:00'), (315, '1939-09-19T18:00')]),
          ('Modlin', 20.70, 52.43, 6.0, [(0, '1939-09-11T12:00'), (90, '1939-09-13T12:00'), (135, '1939-09-16T00:00'), (180, '1939-09-19T18:00'),
                                         (225, '1939-09-19T12:00'), (270, '1939-09-18T12:00'), (315, '1939-09-13T00:00')]),
          ('Kock', 22.45, 51.64, 15.5, [(0, '1939-10-06T18:00'), (90, '1939-10-07T00:00'), (180, '1939-09-21T00:00'), (225, '1939-09-18T00:00'),
                                        (270, '1939-09-16T12:00'), (315, '1939-09-17T12:00')])]
STOWNS = [
 # the Soviets, with the hours (RU): crossing at 05:00 on 17 Sep; in Polesie the next day
 ('Dokszyce', 27.77, 54.89, '1939-09-17T08:00', 'RU'), ('Wolozyn', 26.53, 54.09, '1939-09-17T12:00', 'RU'), ('Dunilowicze', 27.23, 55.06, '1939-09-17T18:00', 'RU'),
 ('Molodeczno', 26.85, 54.31, '1939-09-17T19:00', 'RU'), ('Baranowicze', 26.02, 53.13, '1939-09-17T22:00', 'RU'), ('Nowogrodek', 25.82, 53.60, '1939-09-18T02:00', 'RU'),
 ('Rowne', 26.25, 50.62, '1939-09-17T18:00', 'RU'), ('Tarnopol', 25.59, 49.55, '1939-09-17T18:30', 'RU'), ('Czortkow', 25.80, 49.02, '1939-09-17T19:30', 'RU'),
 ('Horodenka', 25.50, 48.67, '1939-09-17T16:00', 'RU'), ('Postawy', 26.84, 55.11, '1939-09-18T07:00', 'RU'), ('Swieciany', 26.16, 55.14, '1939-09-18T14:00', 'RU'),
 ('Oszmiana', 25.94, 54.42, '1939-09-18T14:00', 'RU'), ('Krewo', 26.29, 54.31, '1939-09-18T18:00', 'RU'), ('Slonim', 25.32, 53.09, '1939-09-18T16:00', 'RU'),
 ('Dubno', 25.72, 50.42, '1939-09-18T07:00', 'RU'), ('Lutsk', 25.33, 50.75, '1939-09-18T17:00', 'RU'), ('Kolomyja', 25.04, 48.53, '1939-09-18T12:00', 'RU'),
 ('Monasterzyska', 25.18, 49.09, '1939-09-18T16:00', 'RU'), ('Halicz', 24.72, 49.12, '1939-09-18T22:00', 'RU'), ('Vilna', 25.28, 54.69, '1939-09-19T12:00', 'RU'),
 ('Lida', 25.30, 53.89, '1939-09-19T23:00', 'RU'), ('Lachwa', 27.10, 52.22, '1939-09-19T11:00', 'RU'), ('Zloczow', 24.90, 49.81, '1939-09-19T08:00', 'RU'),
 ('Lemberg-east', 24.15, 49.84, '1939-09-19T02:00', 'RU'), ('Stanislawow', 24.71, 48.92, '1939-09-19T12:00', '-'), ('Wolkowysk', 24.47, 53.16, '1939-09-20T04:00', 'RU'),
 ('Grodno-south', 23.83, 53.64, '1939-09-20T13:00', 'RU'), ('Sokolka', 23.50, 53.41, '1939-09-20T14:00', 'RU'), ('Kobryn', 24.36, 52.21, '1939-09-20T18:00', 'RU'),
 ('Pruzany', 24.46, 52.56, '1939-09-20T20:00', 'RU'), ('Pinsk', 26.07, 52.11, '1939-09-20T19:00', 'RU'), ('Grodno', 23.83, 53.68, '1939-09-21T18:00', 'K'),
 ('Kowel', 24.72, 51.21, '1939-09-21T04:00', 'RU'), ('Sarny', 26.60, 51.34, '1939-09-21T12:00', 'RU'), ('Stryj', 23.85, 49.26, '1939-09-21T12:00', 'RU'),
 ('Brest', 23.686, 52.098, '1939-09-22T06:00', 'RU'), ('Bialystok', 23.162, 53.133, '1939-09-22T12:00', 'W'), ('Lemberg', 24.03, 49.84, '1939-09-22T15:00', 'RU'),
 ('Wlodzimierz', 24.33, 50.85, '1939-09-22T12:00', 'RU'), ('Sokal', 24.28, 50.48, '1939-09-22T18:00', 'RU'), ('Augustow', 22.98, 53.84, '1939-09-23T20:20', 'RU'),
 ('Suwalki', 22.93, 54.10, '1939-09-24T14:30', 'RU'), ('Sejny', 23.35, 54.11, '1939-09-24T06:00', '-'), ('Luboml', 24.04, 51.23, '1939-09-24T12:00', 'RU'),
 ('Hrubieszow', 23.89, 50.81, '1939-09-24T16:00', 'RU'), ('Drohobycz', 23.51, 49.35, '1939-09-24T12:00', 'RU'), ('Boryslaw', 23.42, 49.29, '1939-09-24T12:00', 'RU'),
 ('Bielsk Podl', 23.19, 52.77, '1939-09-25T13:00', 'RU'), ('Bransk', 22.84, 52.74, '1939-09-25T13:00', 'RU'), ('Zolkiew', 23.97, 50.05, '1939-09-25T18:00', 'RU'),
 ('Sambor', 23.20, 49.52, '1939-09-25T18:00', '-'), ('Wysokie Maz', 22.52, 52.92, '1939-09-26T18:00', 'RU'), ('Biala Podl', 23.13, 52.03, '1939-09-26T18:00', 'RU'),
 ('Rawa Ruska', 23.61, 50.23, '1939-09-26T12:00', 'RU'), ('Turka', 23.03, 49.15, '1939-09-26T17:00', 'RU'), ('Zamosc', 23.25, 50.72, '1939-09-26T18:00', '-'),
 ('Krasnobrod', 23.21, 50.55, '1939-09-26T12:00', '-'), ('Chelm', 23.47, 51.13, '1939-09-27T12:00', '-'), ('Nur', 22.32, 52.67, '1939-09-27T18:00', 'RU'),
 ('Czyzew', 22.31, 52.80, '1939-09-27T18:00', 'RU'), ('Szack', 23.93, 51.49, '1939-09-27T16:00', 'RU'), ('Jaworow', 23.39, 49.94, '1939-09-27T12:00', 'RU'),
 ('Wlodawa', 23.55, 51.55, '1939-09-28T18:00', '-'), ('Lubaczow', 23.12, 50.16, '1939-09-28T12:00', 'RU'), ('Cieszanow', 23.13, 50.25, '1939-09-28T12:00', 'RU'),
 ('Chyrow', 22.85, 49.53, '1939-09-28T12:00', 'RU'), ('Piaski', 22.85, 51.14, '1939-09-28T12:00', 'RU'), ('Sokolow Podl', 22.24, 52.41, '1939-09-28T19:30', 'RU'),
 ('Siedlce', 22.29, 52.17, '1939-09-29T08:00', 'RU'), ('Lukow', 22.39, 51.93, '1939-09-29T08:00', 'RU'), ('Malkinia', 22.03, 52.70, '1939-09-29T19:00', 'RU'),
 ('Przemysl', 22.77, 49.78, '1939-09-29T09:00', 'RU'),
]
SPOCKETS = [('Lemberg', 24.03, 49.84, '1939-09-22T15:00', 'RU', 7)]
# back to the Germans in October (the order to pull back came on 2 Oct; the Germans in Zamosc again on 8 Oct and in Chelm on
# 8-9 Oct, the last Soviet units gone 8-9 Oct: przewodnicyzamosc.pl, zamosconline.pl; Germans at the new line everywhere by the
# evening of 13 Oct (RU). Suwalki German from 6 Oct, handed over formally on the 12th (dwutygodniksuwalski.pl))
BTOWNS = [('Zamosc', 23.25, 50.72, '1939-10-08T12:00', 'Z'), ('Chelm', 23.47, 51.13, '1939-10-09T06:00', 'Z'), ('Suwalki', 22.93, 54.10, '1939-10-07T00:00', '-'),
          ('Siedlce', 22.29, 52.17, '1939-10-06T00:00', '-'), ('Biala Podl', 23.13, 52.03, '1939-10-10T12:00', '-'), ('Hrubieszow', 23.89, 50.81, '1939-10-11T12:00', '-'),
          ('Wlodawa', 23.55, 51.55, '1939-10-11T00:00', '-')]
B_WEST, B_EAST, S_WEST, S_EAST = day('1939-10-05T06:00'), day('1939-10-12T18:00'), day('1939-10-06T00:00'), day('1939-10-09T00:00')
G_CROSS, SK_CROSS, S_CROSS, S_POLESIE = day('1939-09-01T04:45'), day('1939-09-01T05:00'), day('1939-09-17T05:00'), day('1939-09-18T12:00')
# ---- harmonic fill on a grid of half the size: each place takes the average of the places round it, the known ones fixed
F = 2; h2, w2 = H // F, W // F
def down(m): return m[:h2 * F, :w2 * F].reshape(h2, F, w2, F).mean((1, 3))
def solve(L2, KV):
    KV = KV.copy()
    # (a piece of ground with nothing known in it, an island or a speck: the nearest known time, fixed)
    lab2, nl = nd.label(L2); hasK = np.zeros(nl + 1, bool); hasK[np.unique(lab2[L2 & ~np.isnan(KV)])] = True; hasK[0] = False
    iso = L2 & ~hasK[lab2]
    if iso.any():
        _, (ny, nx) = nd.distance_transform_edt(np.isnan(KV), return_indices=True); KV[iso] = KV[ny, nx][iso]
    U = L2 & np.isnan(KV); idx = -np.ones((h2, w2), np.int64); idx[U] = np.arange(U.sum()); n_ = int(U.sum())
    rows, cols = [], []; rhs = np.zeros(n_); deg = np.zeros(n_)
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        a = np.zeros((h2, w2), bool); a[max(0, -dy):h2 - max(0, dy), max(0, -dx):w2 - max(0, dx)] = True
        ys, xs = np.nonzero(U & a); yn, xn = ys + dy, xs + dx; ok = L2[yn, xn]; ys, xs, yn, xn = ys[ok], xs[ok], yn[ok], xn[ok]
        i_ = idx[ys, xs]; np.add.at(deg, i_, 1); j_ = idx[yn, xn]; uk = j_ >= 0
        rows.append(i_[uk]); cols.append(j_[uk]); np.add.at(rhs, i_[~uk], KV[yn[~uk], xn[~uk]])
    A = sp.csr_matrix((-np.ones(sum(len(r) for r in rows)), (np.concatenate(rows), np.concatenate(cols))), shape=(n_, n_)) + sp.diags(np.maximum(deg, 1e-9))
    out = KV.copy(); t_ = time.time(); out[U] = spl.spsolve(A.tocsc(), rhs); print('  solved', n_, 'cells in', round(time.time() - t_, 1), 's;', int(iso.sum()), 'cells in pieces with nothing known', flush=True)
    return out
def up(T2, L2):                                              # back to the full grid
    _, (ny, nx) = nd.distance_transform_edt(~L2, return_indices=True); t = cv2.resize(T2[ny, nx].astype(np.float32), (w2 * F, h2 * F), interpolation=cv2.INTER_LINEAR)
    return np.pad(t, ((0, H - h2 * F), (0, W - w2 * F)), mode='edge')
Y2, X2 = np.mgrid[0:h2, 0:w2]; LO2, LA2 = lonlat(X2 * F + 0.5 * F, Y2 * F + 0.5 * F)
def disc(lo, la, r_km, L2):
    x, y = px(lo, la) / F; r = max(r_km / (kmr * F), 1.01); dd = np.hypot(X2 + 0.5 - x, Y2 + 0.5 - y); return (dd <= r) & L2, dd, r
def ring(mask_full, L2):                                     # cells of L2 next to mask (on the half grid)
    return cv2.dilate((down(mask_full) > 0).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & L2
def ring_known(KV, L2, lo, la, r_km, dirs):
    """a ring round a siege, 1.5 km wide, r_km out: the days the Germans closed in on each side (dirs: bearing from north, day),
    between them by the bearing"""
    x, y = px(lo, la) / F; dd = np.hypot(X2 + 0.5 - x, Y2 + 0.5 - y) * kmr * F; m = (dd >= r_km) & (dd <= r_km + 1.5) & L2
    ang = np.degrees(np.arctan2(X2 + 0.5 - x, -(Y2 + 0.5 - y))) % 360
    b = np.array([q[0] for q in dirs] + [dirs[0][0] + 360.0]); v = np.array([day(q[1]) for q in dirs] + [day(dirs[0][1])])
    a2 = np.where(ang < b[0], ang + 360, ang); KV[m] = np.interp(a2, b, v)[m]
def put_routes(KV, routes, L2):
    for rt in routes:
        for (lo0, la0, d0), (lo1, la1, d1) in zip(rt, rt[1:]):
            a, b = px(lo0, la0) / F, px(lo1, la1) / F; n = int(np.linalg.norm(b - a) * 2) + 2
            for f in np.linspace(0, 1, n):
                x, y = np.floor(a + (b - a) * f).astype(int)
                if 0 <= x < w2 and 0 <= y < h2 and L2[y, x]: KV[y, x] = day(d0) + (day(d1) - day(d0)) * f
def put_towns(KV, towns, L2, r_km=1.5, pockets=()):
    for nm, lo, la, d, src in towns:
        m, _, _ = disc(lo, la, r_km, L2)
        if not m.any(): print('    town off its ground, left out:', nm); continue
        KV[m] = day(d)
    for nm, lo, la, d, src, rk in pockets:
        m, dd, r = disc(lo, la, rk, L2); KV[m] = (day(d) - 0.4 * dd / r)[m]
# the Germans
LG = down(POL) >= 0.5
KG = np.full((h2, w2), np.nan)
SLOV = ff(('Slovakia',)) & ~POL
bG = ring(GH, LG); bS = ring(SLOV, LG)
KG[bG] = G_CROSS; KG[bS] = SK_CROSS
KG[bG & (LO2 > 22.62) & (LA2 > 53.6)] = 28.0             # (East Prussia's border with the Suwalki region, east of Grajewo: no attack there)
for nm, lo, la, v in NEVER:
    m, _, _ = disc(lo, la, 3, LG); KG[m] = v
for nm, lo, la, r_, dirs in GRINGS: ring_known(KG, LG, lo, la, r_, dirs)
put_routes(KG, ROUTES, LG)
put_towns(KG, GTOWNS, LG, pockets=GPOCKETS)
print('Germans:', flush=True); TG2 = solve(LG, KG)
# the Soviets, over all the ground they ever held
LS = down(SOVF) >= 0.5
KS = np.full((h2, w2), np.nan)
bU = ring(SH, LS); KS[bU] = np.where((LA2 > 51.4) & (LA2 < 52.4), S_POLESIE, S_CROSS)[bU]
wl = ring(POL & FG & ~SOVF, LS) & (down(S29) > 0)            # their furthest line by Lublin, where they were stopped
KS[wl] = day('1939-09-29T18:00')
put_towns(KS, STOWNS, LS, pockets=SPOCKETS)
print('Soviets:', flush=True); TS2 = solve(LS, KS)
TG = up(TG2, LG)
import os
DBG = [t for t in GTOWNS if t[0] in os.environ.get('DBG', '').split(',')]
def dbg(lbl, Tm):
    if DBG: print('   dbg', lbl, ' '.join(f'{n}:{float(np.median(Tm[int(round(px(lo, la)[1])) - 1:int(round(px(lo, la)[1])) + 2, int(round(px(lo, la)[0])) - 1:int(round(px(lo, la)[0])) + 2])) - day(d):+.2f}' for n, lo, la, d, _ in DBG), flush=True)
dbg('harmonic', TG)
TG = np.where(FG & ~SOVF, np.minimum(TG, B_EAST), TG).astype(np.float32)   # (ground the Germans end up with, by the 13th at the latest)
TS = np.where(SOVF, up(TS2, LS), np.inf).astype(np.float32)
# who comes first
GF = POL & ((TG < TS) | ~SOVF); SF = POL & ~GF                         # (SF: all inside SOVF)
print('first German', round(GF.sum() * kmr * kmr), 'km2; first Soviet', round(SF.sum() * kmr * kmr), 'km2; handed over',
      round((GF & SOVF).sum() * kmr * kmr), 'km2', flush=True)
# ---- no ground changes hands before the side taking it reaches it over land (as in zones1940.py)
BIG = np.float32(1e4)
def reach(T, area, src):
    """each place's time raised to the latest time on the best way to it over land from src: the way whose latest time is
    earliest"""
    Hh, Ww = T.shape; Wp = Ww + 2
    A_ = np.zeros((Hh + 2, Wp), bool); A_[1:-1, 1:-1] = area; S_ = np.zeros_like(A_); S_[1:-1, 1:-1] = src
    Tp = np.full((Hh + 2, Wp), BIG, np.float64); Tp[1:-1, 1:-1] = np.where(area, T, BIG)
    seed = np.flatnonzero((cv2.dilate(S_.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & A_).ravel())
    aflat = bytearray(A_.ravel().astype(np.uint8).tobytes()); tl = Tp.ravel().tolist(); R_ = [float(BIG)] * len(tl); done = bytearray(len(tl))
    heap = [(tl[i], i) for i in seed.tolist()]
    for r, i in heap: R_[i] = r
    heapq.heapify(heap); offs = (-Wp - 1, -Wp, -Wp + 1, -1, 1, Wp - 1, Wp, Wp + 1); pop, push_ = heapq.heappop, heapq.heappush
    while heap:
        r, i = pop(heap)
        if done[i]: continue
        done[i] = 1
        for o in offs:
            j = i + o
            if aflat[j] and not done[j]:
                tj = tl[j]; nr = r if r > tj else tj
                if nr < R_[j]: R_[j] = nr; push_(heap, (nr, j))
    out = np.array(R_, np.float32).reshape(Hh + 2, Wp)[1:-1, 1:-1]; left = area & (out >= BIG); out[left] = T[left]
    return out
t_ = time.time(); TG = np.where(GF, reach(TG, GF, GH), TG).astype(np.float32); print('reach, Germans', round(time.time() - t_), 's', flush=True); dbg('reach', TG)
TS0 = np.where(GF & SOVF, np.maximum(TS, TG + 0.3), TS)
t_ = time.time(); TS = np.where(SOVF, reach(np.where(SOVF, TS0, 0).astype(np.float32), SOVF, SH), np.inf).astype(np.float32); print('reach, Soviets', round(time.time() - t_), 's', flush=True)
# ---- specks: a piece of Polish ground under 10 km2 cut off by the occupiers is taken from its edges, 60 km a day. (At 600 km2,
# as in France, it took the ground round a town taken later than the towns round it, which the filling-in leaves as a shrinking
# island, a day or two early: Poznan, Kolo, Kampinos. Such an island shrinks steadily to its town's day, and the speed limit
# below closes its last few km from the edges)
TT = np.where(GF, TG, TS).astype(np.float32); TT[~POL] = -1
PK = np.zeros((H, W), bool)
for nm, lo, la, d, src, rk in GPOCKETS + SPOCKETS:
    x, y = np.round(px(lo, la)).astype(int); PK[y - 1:y + 2, x - 1:x + 2] = True
AMAX, AMIN = 10 / (kmr * kmr), 10 / (kmr * kmr); t_ = time.time(); npk = 0
for t in np.arange(1.5, float(np.nanmax(TT[POL])), 0.05):
    free = TT > t; lb, nf = nd.label(free, structure=np.ones((3, 3)))
    if nf < 2: continue
    area = np.bincount(lb.ravel()); small = area < AMAX; small[0] = False
    if not small[1:].any(): continue
    occ = cv2.dilate(((TT <= t) & POL | GH | (SH & (t >= S_CROSS))).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    touch = np.zeros(nf + 1, bool); touch[np.unique(lb[occ & free])] = True
    keep = np.zeros(nf + 1, bool); keep[np.unique(lb[PK & free])] = True
    for i in np.nonzero(small & touch & (~keep | (area < AMIN)))[0]:
        sl = nd.find_objects((lb == i).astype(np.uint8))[0]; sl = (slice(max(0, sl[0].start - 1), sl[0].stop + 1), slice(max(0, sl[1].start - 1), sl[1].stop + 1))
        m_ = lb[sl] == i; d_ = nd.distance_transform_edt(~occ[sl]) * kmr
        TT[sl][m_] = np.minimum(TT[sl][m_], t + d_[m_] / 60); npk += 1
TG = np.where(GF, np.minimum(TG, TT), TG).astype(np.float32); TS = np.where(SF, np.minimum(TS, TT), TS).astype(np.float32)
print('small pockets closed:', npk, 'in', round(time.time() - t_), 's', flush=True); dbg('pockets', TG)
# ---- back to the Germans in October
LB = down(BACK) >= 0.5
KB = np.full((h2, w2), np.nan)
eW = ring(POL & FG & ~BACK, LB); eE = ring(POL & FS, LB) | ring(SH, LB)
KB[eW & (LA2 < 53.5)] = B_WEST; KB[eE & (LA2 < 53.5)] = B_EAST
KB[eW & (LA2 >= 53.5)] = S_EAST; KB[ring(GH, LB) & (LA2 >= 53.5)] = S_WEST; KB[eE & (LA2 >= 53.5)] = S_EAST
put_towns(KB, BTOWNS, LB)
print('back:', flush=True); TB = np.where(BACK, up(solve(LB, KB), LB), 0).astype(np.float32)
TB = np.where(BACK, np.maximum(TB, TS + 0.5), 0).astype(np.float32)
TB = np.where(BACK, reach(TB, BACK, (POL & FG & ~BACK) | GH), 0).astype(np.float32)
# ---- the pace, and a speed limit (as in zones1940.py): the clip's clock gives each half day the time its fronts need to slide
# at about P px a frame on the picture, never less than the base pace; then what is still faster is held to PLIM px a frame.
# The war view: camera 3.573 on the w1939pl layer (0.1); before 6 Sep the camera is close on Otvotsk and pulls back, and the
# fronts are off the picture
P, PLIM, BASE, SMAX = 2.0, 2.6, 0.32, 1.4
NB = 100; SPD = np.full(NB, BASE)
# the camera's zoom and what is on the picture, half day by half day, from the clip as last built (out/pl1939_clip.json; run
# this, journey.py pl1939, then this again): the clip opens close on Otvotsk and Warsaw (camera 12.5, a grid pixel 2.5 px on
# the picture, against 0.7 in the war view), with the fronts in East Prussia and the west already on it
PXB = np.full(NB, 3.573 * 0.1 / R); ONB = [None] * NB
try:
    CJ = json.load(open('out/pl1939_clip.json')); Ly = [l for l in CJ['layers'] if l['canvas'] == 'w1939pl'][0]
    fd = np.array(CJ['frames']['date']) / 86400000.0 - (t0 - datetime.datetime(1970, 1, 1)).total_seconds() / 86400; cam = np.array(CJ['frames']['cam'])[:, :3]
    gx = (Ly['x0'] + Ly['s'] / R * (np.arange(W) + 0.5)); gy = (Ly['y0'] + Ly['s'] / R * (np.arange(H) + 0.5))
    for b_ in range(NB):
        f = np.nonzero((fd >= b_ / 2) & (fd < b_ / 2 + 0.5))[0]
        if not f.size: continue
        f = f[np.argmax(cam[f, 2])]; cx, cy, s_ = cam[f]; PXB[b_] = s_ * Ly['s'] / R
        sx = s_ * (gx - cx) + 960; sy = s_ * (gy - cy) + 540; ONB[b_] = ((sy > -40) & (sy < 1120))[:, None] & ((sx > -40) & (sx < 1960))[None, :]
    print('camera from the last clip: a grid pixel', ' '.join(f'{v:.1f}' for v in PXB[:30]), 'px over the first 15 days', flush=True)
except FileNotFoundError: print('no clip yet: the war view throughout', flush=True)
PXCELL = PXB
def front_pace(Tm, area):
    w = nd.gaussian_filter(area.astype(np.float32), 4); Ts = nd.gaussian_filter(np.where(area, Tm, 0).astype(np.float32), 4) / np.maximum(w, 1e-6)
    gy, gx = np.gradient(Ts); v = 1 / np.maximum(np.hypot(gx, gy), 1e-4); spd = np.full(NB, BASE)
    for b_ in range(NB):
        m = area & (Tm >= b_ / 2) & (Tm < b_ / 2 + 0.5) & (w > 0.9)
        if ONB[b_] is not None: m &= ONB[b_]
        if m.sum() > 200: spd[b_] = max(BASE, float(np.percentile(v[m], 90)) * PXCELL[b_] / (P * 60))
    return spd
def smooth_pace(s):
    s = nd.maximum_filter1d(np.minimum(s, SMAX), 3); return np.clip(nd.gaussian_filter1d(s, 1.0), BASE, SMAX)
def push(T0, area, src):
    """each place no sooner than its earliest neighbour plus the time to cross it at the speed allowed then (SPD)"""
    Hh, Ww = T0.shape; Wp = Ww + 2
    A_ = np.zeros((Hh + 2, Wp), bool); A_[1:-1, 1:-1] = area; S_ = np.zeros_like(A_); S_[1:-1, 1:-1] = src & ~area
    Tp = np.full((Hh + 2, Wp), BIG, np.float64); Tp[1:-1, 1:-1] = np.where(area, T0, BIG)
    aflat = bytearray(A_.ravel().astype(np.uint8).tobytes()); tl = Tp.ravel().tolist(); D_ = [float(BIG)] * len(tl); done = bytearray(len(tl))
    cs = (PLIM * 60 * SPD / PXCELL).tolist()
    heap = [(0.0, i) for i in np.flatnonzero(S_.ravel()).tolist()]
    for _, i in heap: D_[i] = 0.0
    lb_, nI = nd.label(A_, structure=np.ones((3, 3))); tch = np.zeros(nI + 1, bool)
    tch[np.unique(lb_[cv2.dilate(S_.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & A_])] = True
    for c_ in np.nonzero(~tch[1:])[0] + 1:                  # (a piece the source does not touch: from its own first place)
        cells = np.flatnonzero((lb_ == c_).ravel()); i = int(cells[np.argmin(Tp.ravel()[cells])]); D_[i] = tl[i]; heap.append((tl[i], i))
    heapq.heapify(heap); offs = ((-Wp - 1, 1.41421), (-Wp, 1.0), (-Wp + 1, 1.41421), (-1, 1.0), (1, 1.0), (Wp - 1, 1.41421), (Wp, 1.0), (Wp + 1, 1.41421)); pop, pu = heapq.heappop, heapq.heappush
    nb_ = len(cs) - 1
    while heap:
        r, i = pop(heap)
        if done[i]: continue
        done[i] = 1
        v_ = cs[min(nb_, max(0, int(r * 2)))]
        for o, c in offs:
            j = i + o
            if aflat[j] and not done[j]:
                tj = tl[j]; nr = r + c / v_
                if tj > nr: nr = tj
                if nr < D_[j]: D_[j] = nr; pu(heap, (nr, j))
    D = np.array(D_, np.float32).reshape(Hh + 2, Wp)[1:-1, 1:-1]; got = area & (D < BIG)
    return np.where(got, D, T0).astype(np.float32)
def flat_km2(Tm, area):
    gy, gx = np.gradient(np.where(area, Tm, np.nan)); v = 1 / np.maximum(np.hypot(gx, gy), 1e-9)
    lim = (PLIM * 60 * SPD / PXCELL)[np.clip((np.nan_to_num(Tm) * 2).astype(int), 0, NB - 1)]
    return round(float((area & (v > lim * 1.5)).sum()) * kmr * kmr)
SPD = smooth_pace(np.maximum.reduce([front_pace(TG, GF), front_pace(np.where(SOVF, TS, 0), SOVF), front_pace(TB, BACK)]))
t_ = time.time(); f0 = flat_km2(TG, GF); TG = np.where(GF, push(TG, GF, GH), TG).astype(np.float32)
dbg('push', TG); print('speed limit, Germans:', f0, 'km2 too fast before,', flat_km2(TG, GF), 'after, in', round(time.time() - t_), 's', flush=True)
TSx = np.where(GF & SOVF, np.maximum(TS, TG + 0.3), TS)
t_ = time.time(); f0 = flat_km2(np.where(SOVF, TSx, 0), SOVF); TS = np.where(SOVF, push(np.where(SOVF, TSx, 0).astype(np.float32), SOVF, SH), np.inf).astype(np.float32)
print('speed limit, Soviets:', f0, 'km2 too fast before,', flat_km2(np.where(SOVF, TS, 0), SOVF), 'after, in', round(time.time() - t_), 's', flush=True)
TB = np.where(BACK, np.maximum(TB, TS + 0.5), 0).astype(np.float32); f0 = flat_km2(TB, BACK)
TB = np.where(BACK, push(TB, BACK, (POL & FG & ~BACK) | GH), 0).astype(np.float32)
print('speed limit, October:', f0, 'km2 too fast before,', flat_km2(TB, BACK), 'after', flush=True)
json.dump({'day0': t0.date().isoformat(), 'step': 0.5, 'sec_per_day': [round(float(x), 4) for x in SPD],
           'about': 'seconds of the clip for each day of the war, by half days from day0 (zones1939.py: the fronts at most 2 px a frame)'}, open('out/zones1939_pace.json', 'w'))
print('pace: base', BASE, 's a day; 1 Sep - 13 Oct takes', round(float(SPD[2:88].sum() * 0.5), 1), 's; slowest', round(float(SPD.max()), 2), 's a day', flush=True)
# ---- checks: towns against their days
def at(Tm, lo, la):
    x, y = np.round(px(lo, la)).astype(int); w = Tm[y - 1:y + 2, x - 1:x + 2]; w = w[np.isfinite(w) & (w > 0) & (w < BIG)]; return float(np.median(w)) if w.size else float('nan')
for nm, tl_, Tm, A in (('German', GTOWNS, TG, GF), ('Soviet', STOWNS, TS, SOVF), ('back', BTOWNS, TB, BACK)):
    err = [(n, at(np.where(A, Tm, np.nan), lo, la) - day(d)) for n, lo, la, d, s in tl_]
    bad = [e for e in err if not abs(e[1]) <= 0.5]
    print(f'{nm} towns off by over 12 hours: {len(bad)} of {len(err)}:', ' '.join(f'{n}:{e:+.1f}' for n, e in bad))
# ---- out
N = H * W; s0 = np.where(POL, 0, 255).astype(np.uint8); s0[GH] = 1; s0 = s0.reshape(-1)
ev_t = np.zeros((3, N), np.uint16); ev_s = np.full((3, N), 255, np.uint8)
def put(mask, Tm, v):
    idx_ = np.flatnonzero(mask.reshape(-1)); k_ = (ev_s[:, idx_] != 255).sum(0); tt = np.maximum(1, np.round(Tm.reshape(-1)[idx_] * 100)).astype(np.uint16)
    ev_t[k_, idx_] = tt; ev_s[k_, idx_] = v
put(GF, TG, 1); put(SOVF, np.where(SOVF, TS, 0), 2); put(BACK, TB, 1)
# the Soviet Union itself is the Soviets' on the grid from the crossing, so the front runs along its whole border
hs = SH.reshape(-1); ev_t[0, hs] = int(round(S_CROSS * 100)); ev_s[0, hs] = 2
LAST = int(np.ceil(max(float(TB[BACK].max()) if BACK.any() else 0, float(TS[SOVF].max())))) + 1
with open('out/zones1939.bin', 'wb') as fo:
    fo.write(np.array([W, H, int(R * 1000), LAST], np.int32).tobytes()); fo.write(s0.tobytes()); fo.write(ev_t.tobytes()); fo.write(ev_s.tobytes())
json.dump({'day0': t0.date().isoformat(), 'about': 'out/zones1939.bin: int32 W,H,R*1000,last day; uint8 state at day 0 (0 Poland, 1 Germany, 2 Soviet, 255 outside; Germany itself 1, the Soviet Union 2 from the crossing); uint16 x3 change times (1/100 day); uint8 x3 new states'}, open('out/zones1939.json', 'w'))
print('written', W, H, 'last day', LAST, flush=True)
def state_at(d):
    T_ = int(round(day(d) * 100)); st = s0.copy()
    for k_ in range(3):
        m_ = (ev_t[k_] > 0) & (ev_t[k_] <= T_); st[m_] = ev_s[k_][m_]
    return st.reshape(H, W)
st = state_at('1939-10-14'); bad = POL & ((FG & (st != 1)) | (FS & (st != 2)))
print('on 14 Oct not as the month map has it:', round(bad.sum() * kmr * kmr), 'km2')
tiles = []
for d in ('1939-09-02', '1939-09-04', '1939-09-06', '1939-09-08', '1939-09-10', '1939-09-12', '1939-09-14', '1939-09-16', '1939-09-17T18:00', '1939-09-19',
          '1939-09-21', '1939-09-23', '1939-09-25', '1939-09-27', '1939-09-29', '1939-10-01', '1939-10-04', '1939-10-07', '1939-10-10', '1939-10-14'):
    st = state_at(d); im = np.zeros((H, W, 3), np.uint8) + 235
    for v, c in {0: (215, 170, 120), 1: (140, 140, 140), 2: (80, 150, 90)}.items(): im[st == v] = c
    e = cv2.Canny((st.astype(np.int16) * 60 % 255).astype(np.uint8), 10, 30) > 0; im[e] = (20, 20, 20)
    for nm, lo, la in [('Warsaw', 21.012, 52.23), ('Krakow', 19.945, 50.065), ('Lodz', 19.457, 51.759), ('Brisk', 23.686, 52.098), ('Lemberg', 24.03, 49.84),
                       ('Bialystok', 23.162, 53.133), ('Vilna', 25.279, 54.687), ('Lublin', 22.568, 51.247), ('Poznan', 16.93, 52.41), ('Kock', 22.45, 51.64)]:
        x, y = px(lo, la).astype(int); cv2.circle(im, (x, y), 4, (0, 0, 0), -1); cv2.putText(im, nm, (x + 5, y - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(im, d, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 2); tiles.append(cv2.resize(im, (W // 3, H // 3)))
cv2.imwrite('out/zones1939_check.jpg', np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]), [cv2.IMWRITE_JPEG_QUALITY, 75])
