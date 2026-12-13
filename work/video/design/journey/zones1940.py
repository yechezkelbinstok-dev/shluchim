# Who holds France and the Low Countries, day by day, May - June 1940, on the w1940fr map grid (half its resolution).
# Rewritten Dec 13 after the owner ("you just had Nazis appearing from the sea... you have to do this properly"). The old version
# was traced from the owner's "World War II Every Day" video, and that trace turned out to be unusable: even on 24 June it has
# only about 70% of Belgium and the Netherlands Axis-held, and on 5 June only 4% of France, when all the north was taken; the
# patching that made up for it turned pieces of the Channel coast German days early and left specks all over.
# Now: the moment each piece of ground turns German is worked out from the days the towns fell (the list below, with sources),
# the days the fronts stood still (the Somme and the Aisne, the Maginot Line), and the days the Germans crossed the border.
# Between them it is filled in smoothly over the land (each place takes the average of the places round it), so the front moves
# steadily, never in steps, and never crosses the sea; then no ground turns German before German ground reaches it over land.
# The zone the Germans held after the armistice (north and west of the demarcation line, data/history-demarcation-1940.geojson)
# and, from 19 June, the ground they took south of it (Vichy, Lyon, Clermont-Ferrand, Saint-Etienne) and gave up again between
# 26 June and 7 July. From 26 June the rest of France takes the Vichy colour; the Atlantic coast south of the Gironde turns
# German as they arrive (26-27 June).
# Output: out/zones1940.bin (0 France, 1 Germany, 2 Vichy France), out/zones1940_T.npy (the day each pixel turns German) and a
# check sheet, out/zones1940_check.jpg.
import json, sys, datetime, numpy as np, cv2, scipy.ndimage as nd
from pyproj import Transformer
from shapely.geometry import Polygon
from shapely.ops import unary_union
S = {s['name']: s for s in json.load(open('frames.json'))}['w1940fr']; R = 0.5
T = Transformer.from_crs('EPSG:4326', S['proj'], always_xy=True); xc, yc = T.transform(*S['center']); k = S['k'] / 1000
# the grid reaches PY map pixels above the w1940fr map (to 54 N), so all of the Netherlands and its border with Germany are on
# it; journey.py hands this offset to journey.html (out/zones1940.json 'off')
PY = 660
W, H = int(S['W'] * R), int((S['H'] + PY) * R)
def px(lo, la): x, y = T.transform(np.asarray(lo), np.asarray(la)); return np.stack([(S['W'] / 2 + (x - xc) * k) * R, (S['H'] / 2 - (y - yc) * k + PY) * R], -1)
def raster(polys):
    m = np.zeros((H, W), np.uint8)
    for p in polys:
        rings = [np.round(px(*np.array(r).T)).astype(np.int32) for r in p]
        cv2.fillPoly(m, [rings[0]], 1)
        for h in rings[1:]: cv2.fillPoly(m, [h], 0)
    return m.astype(bool)
FILM = json.load(open('../film/ww2_zone_borders.json'))   # = data/history-ww2-zone-borders.json (setup_workdir.sh puts it there)
FRA = raster([rr for f in FILM['sets']['S1940-06']['f'] if f['n'] == 'France' for rr in f['r']])
# the Low Countries too (the Germans came into France through them): Belgium and Luxembourg from the same border set, the
# Netherlands (unchanged since 1929) from the film's 1929 set
LOW = raster([rr for f in FILM['sets']['S1940-06']['f'] if f['n'] in ('Belgium', 'Luxembourg') for rr in f['r']]
             + [rr for f in json.load(open('../film/film.json'))['sets']['C1929']['f'] if f['n'] == 'Netherlands' for rr in f['r']]) & ~FRA
POL = FRA | LOW                                             # (named POL as in the 1939 script: the ground the zones cover)
km = 1 / (S['k'] * R)                                       # km per grid pixel
disk = lambda r_km: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r_km / km) + 1,) * 2)
def clean(m, close_km=6, open_km=5, hole_km2=4000):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, disk(close_km)).astype(bool)
    lab, n = nd.label(~m); sizes = nd.sum(np.ones_like(m), lab, range(1, n + 1))           # fill holes (not the outside)
    for i, sz in enumerate(sizes, 1):
        if sz * km * km < hole_km2 and not (lab == i)[[0, -1], :].any() and not (lab == i)[:, [0, -1]].any(): m[lab == i] = True
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, disk(open_km)).astype(bool)
    return m

t0 = datetime.datetime(1940, 5, 7)                          # day 0 of the zone file (as before; journey.py reads it from the json)
day = lambda d: (datetime.datetime.fromisoformat(d) - t0).total_seconds() / 86400
kmr = km * np.cos(np.radians(47))                          # km per grid pixel on the ground in France (the map is Mercator)
SIDE = {'Germany': 1, 'Nazi Germany': 1}
OUT = np.full((H, W), 255, np.uint8)
for f in FILM['sets']['S1940-06']['f']:
    if f['n'] in SIDE: OUT[raster(f['r'])] = SIDE[f['n']]
GH_ALL = ~POL & (OUT == 1); GH = GH_ALL                    # Germany itself, German from the start: the one big piece. (The border
lab_, n_ = nd.label(GH, structure=np.ones((3, 3)))          # set's Germany also leaves some 50 specks of a pixel or two along the
GH = lab_ == 1 + int(np.argmax(nd.sum(GH, lab_, range(1, n_ + 1))))   # French coasts, Boulogne, Brittany, Arcachon: the old trace spread
                                                            # German ground out of them, from the sea)
LAND = raster([rr for f in FILM['sets']['S1940-06']['f'] for rr in f['r']]) | POL
SEA = ~LAND
# ---- the zone held after the armistice (in force 25 June 1940): north and west of the demarcation line, and the Low Countries
from shapely.geometry import shape as shp, LineString as LS, Point
from shapely.ops import split
line = shp(json.load(open('../film/demarcation_1940.geojson'))['features'][0]['geometry'])
if line.geom_type == 'MultiLineString':
    from shapely.ops import linemerge; line = linemerge(line)
c = list(line.coords); ext = LS([(c[0][0] + (c[0][0] - c[1][0]) * 30, c[0][1] + (c[0][1] - c[1][1]) * 30)] + c + [(c[-1][0] + (c[-1][0] - c[-2][0]) * 30, c[-1][1] + (c[-1][1] - c[-2][1]) * 30)])
fr = unary_union([Polygon(rr[0], rr[1:]).buffer(0) for f in FILM['sets']['S1940-06']['f'] if f['n'] == 'France' for rr in f['r']])
parts = list(split(fr.buffer(0), ext).geoms)
ANCH = [Point(*q) for q in [(2.352, 48.857), (-0.579, 44.838), (-1.559, 43.483), (-4.486, 48.39), (7.752, 48.573), (3.057, 50.63), (5.041, 47.322), (0.689, 47.394)]]
occ = unary_union([p for p in parts if any(p.contains(q) for q in ANCH) or (p.centroid.x < -1 and p.centroid.y > 43.3 and p.area < 0.2)])
def polys_of(g): return [[list(q.exterior.coords)] + [list(i.coords) for i in q.interiors] for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon']
OCC = ((raster(polys_of(occ)) & FRA) | LOW) & POL
print('occupied zone', round(OCC.sum() * kmr * kmr), 'km2 of', round(POL.sum() * kmr * kmr))
# ---- what is known. (src: W = Wikipedia: "Battle of France", "Fall Rot", "German invasion of the Netherlands", "German invasion
# of Belgium (1940)", "Battle of Dunkirk", fr "Bataille de France", fr "Juin 1940", de "Westfeldzug"; D = French Ministry of the
# Armed Forces, Chemins de memoire, "L'invasion"; R = Archives de Rennes; L = Liberation, 8 Oct 1997, "Bordeaux, 1er juillet 1940". '-' = worked out, not recorded: placed by where the
# town lies between documented ones and by the line it lay on, so the front moves as the sources describe)
TOWNS = [
 # the Netherlands: the IJsselmeer reached the first day (W de); Moerdijk by the 9th Panzer 12 May (W de); North Brabant almost all
 # taken 14 May; the army's surrender the evening of 14 May, Rotterdam bombed that day; The Hague 15 May; Zeeland: Tholen 16 May,
 # Walcheren the evening of 17 May, North Beveland 18 May, Zeelandic Flanders all taken by 27 May (W)
 ('Groningen', 6.57, 53.22, '1940-05-10T18:00', '-'), ('Leeuwarden', 5.80, 53.20, '1940-05-11T06:00', '-'), ('Zwolle', 6.09, 52.51, '1940-05-10T14:00', 'W'),
 ('Kampen', 5.91, 52.56, '1940-05-10T18:00', 'W'), ('Arnhem', 5.90, 51.98, '1940-05-10T12:00', '-'), ('Nijmegen', 5.86, 51.84, '1940-05-10T09:00', '-'),
 ('Amersfoort', 5.39, 52.16, '1940-05-14T12:00', '-'), ('Rhenen', 5.57, 51.96, '1940-05-13T12:00', '-'), ('Utrecht', 5.12, 52.09, '1940-05-15T10:00', '-'),
 ('Amsterdam', 4.90, 52.37, '1940-05-15T16:00', '-'), ('Haarlem', 4.64, 52.38, '1940-05-15T18:00', '-'), ('Den Helder', 4.76, 52.96, '1940-05-16T12:00', '-'),
 ('The Hague', 4.30, 52.08, '1940-05-15T12:00', 'W'), ('Rotterdam', 4.48, 51.92, '1940-05-14T18:00', 'W'), ('Dordrecht', 4.67, 51.81, '1940-05-13T18:00', '-'),
 ('Moerdijk', 4.63, 51.70, '1940-05-12T12:00', 'W'), ('Den Bosch', 5.30, 51.69, '1940-05-11T18:00', '-'), ('Eindhoven', 5.48, 51.44, '1940-05-11T12:00', '-'),
 ('Tilburg', 5.09, 51.56, '1940-05-12T06:00', '-'), ('Waalwijk', 5.07, 51.68, '1940-05-12T06:00', '-'), ('Breda', 4.78, 51.59, '1940-05-13T18:00', '-'), ('Bergen op Zoom', 4.29, 51.49, '1940-05-14T18:00', 'W'),
 ('Tholen', 4.22, 51.53, '1940-05-16T12:00', 'W'), ('Goes', 3.89, 51.50, '1940-05-16T18:00', '-'), ('Middelburg', 3.61, 51.50, '1940-05-17T20:00', 'W'),
 ('Vlissingen', 3.57, 51.45, '1940-05-17T22:00', 'W'), ('Zierikzee', 3.92, 51.65, '1940-05-17T12:00', '-'), ('Kortgene', 3.80, 51.55, '1940-05-18T12:00', 'W'),
 ('Terneuzen', 3.83, 51.33, '1940-05-24T12:00', '-'), ('Sluis', 3.39, 51.31, '1940-05-27T12:00', 'W'), ('Hulst', 4.05, 51.28, '1940-05-22T12:00', '-'),
 ('Maastricht', 5.69, 50.85, '1940-05-10T08:00', '-'), ('Venlo', 6.17, 51.37, '1940-05-10T08:00', '-'),
 # Luxembourg, taken 10 May (W fr); Belgium: Eben-Emael 11 May, the Belgians back behind the Namur-Antwerp line the evening of
 # 11 May; the Allies back to the Senne the night of 16/17 May, the Dendre 17/18, the Scheldt 18/19; Brussels 17 May; Antwerp
 # 18/19 May; on the Lys Nevele, Tielt and Izegem fell 26 May; the Belgian surrender 04:00 28 May, the army round Bruges (W)
 ('Luxembourg', 6.13, 49.61, '1940-05-10T12:00', 'W'), ('Arlon', 5.81, 49.68, '1940-05-10T14:00', '-'), ('Bastogne', 5.72, 50.00, '1940-05-10T18:00', '-'), ('Esch', 5.98, 49.50, '1940-05-10T12:00', '-'),
 ('Dudelange', 6.09, 49.48, '1940-05-10T12:00', '-'), ('Virton', 5.53, 49.57, '1940-05-11T06:00', '-'), ('Florenville', 5.31, 49.70, '1940-05-11T12:00', '-'),
 ('Neufchateau', 5.43, 49.84, '1940-05-11T06:00', '-'), ('Bouillon', 5.07, 49.79, '1940-05-11T20:00', '-'), ('Marche', 5.34, 50.23, '1940-05-11T18:00', '-'),
 ('Eben-Emael', 5.67, 50.80, '1940-05-11T12:00', 'W'), ('Tongeren', 5.46, 50.78, '1940-05-11T18:00', '-'), ('Hasselt', 5.34, 50.93, '1940-05-11T18:00', '-'),
 ('Liege', 5.57, 50.63, '1940-05-12T12:00', '-'), ('Diest', 5.05, 50.99, '1940-05-12T18:00', '-'), ('Hannut', 5.08, 50.67, '1940-05-13T12:00', '-'),
 ('Turnhout', 4.95, 51.32, '1940-05-13T12:00', '-'), ('Lier', 4.57, 51.13, '1940-05-16T18:00', '-'), ('Leuven', 4.70, 50.88, '1940-05-16T20:00', '-'),
 ('Wavre', 4.61, 50.72, '1940-05-16T18:00', '-'), ('Gembloux', 4.69, 50.56, '1940-05-16T12:00', '-'), ('Namur', 4.87, 50.47, '1940-05-15T18:00', '-'),
 ('Dinant', 4.91, 50.26, '1940-05-13T18:00', 'W'), ('Givet', 4.83, 50.14, '1940-05-14T12:00', 'D'), ('Charleroi', 4.44, 50.41, '1940-05-16T12:00', '-'),
 ('Mechelen', 4.48, 51.03, '1940-05-17T06:00', '-'), ('Brussels', 4.352, 50.847, '1940-05-17T12:00', 'W'), ('Antwerp', 4.40, 51.22, '1940-05-18T18:00', 'W'),
 ('Mons', 3.95, 50.45, '1940-05-17T18:00', '-'), ('Aalst', 4.04, 50.94, '1940-05-18T12:00', '-'), ('Ninove', 4.02, 50.83, '1940-05-18T12:00', '-'),
 ('Ath', 3.78, 50.63, '1940-05-19T06:00', '-'), ('Sint-Niklaas', 4.14, 51.16, '1940-05-19T18:00', '-'), ('Oudenaarde', 3.61, 50.85, '1940-05-22T12:00', '-'),
 ('Tournai', 3.39, 50.61, '1940-05-22T18:00', '-'), ('Ghent', 3.72, 51.05, '1940-05-24T12:00', '-'), ('Kortrijk', 3.26, 50.83, '1940-05-25T12:00', '-'),
 ('Eeklo', 3.56, 51.19, '1940-05-26T12:00', '-'), ('Nevele', 3.55, 51.04, '1940-05-26T12:00', 'W'), ('Tielt', 3.33, 51.00, '1940-05-26T14:00', 'W'),
 ('Izegem', 3.21, 50.92, '1940-05-26T16:00', 'W'), ('Roeselare', 3.12, 50.95, '1940-05-27T12:00', '-'), ('Bruges', 3.22, 51.21, '1940-05-28T10:00', 'W'),
 ('Ypres', 2.88, 50.85, '1940-05-28T18:00', '-'), ('Diksmuide', 2.86, 51.03, '1940-05-28T18:00', '-'), ('Ostend', 2.92, 51.23, '1940-05-28T18:00', '-'),
 ('Nieuwpoort', 2.75, 51.13, '1940-05-29T18:00', '-'), ('Veurne', 2.66, 51.07, '1940-05-31T12:00', '-'), ('De Panne', 2.59, 51.10, '1940-06-01T12:00', '-'),
 ('Bray-Dunes', 2.52, 51.07, '1940-06-02T12:00', '-'),
 # France to the Channel: the Meuse at Sedan the evening of 12 May; the Meuse crossed at Dinant, Givet, Monthermé and Sedan 13-14 May
 # (D); Montcornet 15 May (W de); Stonne lost for the last time the evening of 17 May (W); the coast at Noyelles 20 May; Boulogne
 # 25 May, Calais 13:30 26 May (docks the 27th); the Scheldt front between Wavrechain-sous-Faulx and Bruille-Saint-Amand to 27 May;
 # Lille 31 May; by 3 June the Germans 3 km from Dunkirk, taken the morning of 4 June (W, D)
 ('Sedan', 4.94, 49.70, '1940-05-12T22:00', 'W'), ('Montherme', 4.74, 49.88, '1940-05-14T12:00', 'D'), ('Charleville', 4.72, 49.77, '1940-05-15T06:00', '-'),
 ('Hirson', 4.08, 49.92, '1940-05-15T18:00', '-'), ('Montcornet', 4.02, 49.69, '1940-05-15T18:00', 'W'), ('Stonne', 4.92, 49.55, '1940-05-17T20:00', 'W'),
 ('Vervins', 3.91, 49.83, '1940-05-16T06:00', '-'), ('Maubeuge', 3.97, 50.28, '1940-05-18T06:00', '-'), ('Avesnes', 3.93, 50.12, '1940-05-16T18:00', '-'),
 ('Guise', 3.63, 49.90, '1940-05-17T12:00', '-'), ('Le Cateau', 3.54, 50.10, '1940-05-17T08:00', '-'), ('Laon', 3.62, 49.56, '1940-05-17T18:00', '-'),
 ('Saint-Quentin', 3.29, 49.85, '1940-05-18T12:00', '-'), ('Cambrai', 3.24, 50.18, '1940-05-18T18:00', '-'), ('Bapaume', 2.85, 50.10, '1940-05-19T12:00', '-'),
 ('Doullens', 2.34, 50.16, '1940-05-20T12:00', '-'), ('Albert', 2.65, 50.00, '1940-05-20T06:00', '-'), ('Auxi-le-Chateau', 2.12, 50.23, '1940-05-20T18:00', '-'),
 ('Saint-Riquier', 1.95, 50.13, '1940-05-20T18:00', '-'), ('Noyelles', 1.71, 50.18, '1940-05-20T20:00', 'W'), ('Arras', 2.78, 50.29, '1940-05-24T06:00', '-'),
 ('Hesdin', 2.04, 50.37, '1940-05-22T06:00', '-'), ('Montreuil', 1.76, 50.46, '1940-05-22T12:00', '-'), ('Saint-Pol', 2.33, 50.38, '1940-05-22T12:00', '-'),
 ('Boulogne', 1.61, 50.73, '1940-05-25T18:00', 'D'), ('Saint-Omer', 2.25, 50.75, '1940-05-23T18:00', '-'), ('Calais', 1.86, 50.95, '1940-05-26T14:00', 'W'),
 ('Gravelines', 2.13, 50.99, '1940-05-27T12:00', '-'), ('Bethune', 2.64, 50.53, '1940-05-25T12:00', '-'), ('Lens', 2.83, 50.43, '1940-05-26T12:00', '-'),
 ('Douai', 3.08, 50.37, '1940-05-27T12:00', '-'), ('Valenciennes', 3.52, 50.36, '1940-05-27T06:00', 'W'), ('Conde', 3.59, 50.45, '1940-05-26T18:00', '-'),
 ('Saint-Amand', 3.43, 50.45, '1940-05-27T08:00', '-'), ('Orchies', 3.24, 50.47, '1940-05-27T18:00', '-'), ('Hazebrouck', 2.54, 50.72, '1940-05-28T06:00', '-'),
 ('Armentieres', 2.88, 50.69, '1940-05-28T18:00', '-'), ('Cassel', 2.49, 50.80, '1940-05-30T06:00', '-'), ('Roubaix', 3.18, 50.69, '1940-05-28T18:00', '-'),
 ('Lille', 3.057, 50.63, '1940-05-31T22:00', 'D'), ('Bergues', 2.43, 50.97, '1940-06-02T18:00', '-'),
 ('Marquise', 1.70, 50.81, '1940-05-23T06:00', '-'), ('Samer', 1.75, 50.64, '1940-05-22T12:00', '-'), ('Lumbres', 2.12, 50.71, '1940-05-22T18:00', '-'),
 ('Guines', 1.87, 50.87, '1940-05-23T12:00', '-'), ('Fruges', 2.13, 50.52, '1940-05-22T06:00', '-'), ('Aire-sur-la-Lys', 2.40, 50.64, '1940-05-24T06:00', '-'), ('Desvres', 1.83, 50.67, '1940-05-22T18:00', '-'), ('Ardres', 1.98, 50.85, '1940-05-23T12:00', '-'),
 ('Wormhout', 2.47, 50.88, '1940-05-28T12:00', '-'), ('Poperinge', 2.73, 50.85, '1940-05-29T12:00', '-'), ('Hondschoote', 2.58, 50.98, '1940-06-01T12:00', '-'),
 ('Bourbourg', 2.20, 50.95, '1940-05-30T12:00', '-'), ('Mardyck', 2.26, 51.02, '1940-06-02T18:00', '-'), ('Zuydcoote', 2.49, 51.06, '1940-06-03T12:00', '-'), ('Dunkirk', 2.38, 51.03, '1940-06-04T09:00', 'W'),
 # the second offensive: across the Somme from dawn 5 June, broken at Condé-Folie, Dury and Roye; the Seine at Rouen 9 June; on the
 # Aisne from 9 June at Rethel; St Valery-en-Caux 12 June; Reims, Épernay, Châlons-sur-Marne, Provins, Saint-Dizier and Troyes
 # taken 11-14 June; Paris the morning of 14 June, the front that day by Provins, Corbeil and Rambouillet; Orléans 16 June;
 # Besançon the evening of 16 June; Colmar, Sélestat and Mulhouse 17 June; Pontarlier 17 June, Belfort 18 June; Rennes early
 # 18 June; Cherbourg 18-19 June; the Cher 19 June; Brest 19-20 June; Angoulême 24 June (W, D, R)
 ('Conde-Folie', 1.98, 50.01, '1940-06-05T18:00', 'D'), ('Dury', 2.27, 49.85, '1940-06-06T12:00', 'D'), ('Roye', 2.79, 49.70, '1940-06-06T12:00', 'D'),
 ('Poix', 1.98, 49.78, '1940-06-06T18:00', '-'), ('Forges-les-Eaux', 1.54, 49.61, '1940-06-07T18:00', '-'), ('Montdidier', 2.57, 49.65, '1940-06-07T12:00', '-'),
 ('Le Treport', 1.37, 50.06, '1940-06-08T12:00', '-'), ('Dieppe', 1.08, 49.92, '1940-06-09T18:00', '-'), ('Beauvais', 2.08, 49.43, '1940-06-09T12:00', '-'),
 ('Noyon', 3.00, 49.58, '1940-06-08T18:00', '-'), ('Compiegne', 2.83, 49.42, '1940-06-10T12:00', '-'), ('Soissons', 3.32, 49.38, '1940-06-08T18:00', '-'),
 ('Rouen', 1.10, 49.44, '1940-06-09T12:00', 'W'), ('Buchy', 1.36, 49.58, '1940-06-08T18:00', '-'), ('Yvetot', 0.75, 49.62, '1940-06-10T06:00', '-'),
 ('Veulettes', 0.60, 49.85, '1940-06-10T18:00', '-'), ('Fecamp', 0.37, 49.76, '1940-06-11T12:00', '-'), ('Saint-Valery-en-Caux', 0.71, 49.87, '1940-06-12T10:00', 'W'),
 ('Le Havre', 0.11, 49.49, '1940-06-13T12:00', '-'), ('Evreux', 1.15, 49.02, '1940-06-13T12:00', '-'), ('Pontoise', 2.10, 49.05, '1940-06-13T06:00', '-'),
 ('Rethel', 4.37, 49.51, '1940-06-10T06:00', 'D'), ('Reims', 4.03, 49.26, '1940-06-11T18:00', 'D'), ('Chateau-Thierry', 3.40, 49.05, '1940-06-11T18:00', '-'),
 ('Epernay', 3.96, 49.04, '1940-06-12T12:00', 'D'), ('Chalons-sur-Marne', 4.36, 48.96, '1940-06-12T18:00', 'D'), ('Meaux', 2.88, 48.96, '1940-06-13T06:00', '-'),
 ('Vouziers', 4.70, 49.40, '1940-06-11T12:00', '-'), ('Sainte-Menehould', 4.90, 49.09, '1940-06-12T18:00', '-'), ('Saint-Dizier', 4.95, 48.64, '1940-06-13T18:00', 'D'),
 ('Bar-le-Duc', 5.16, 48.77, '1940-06-14T12:00', '-'), ('Paris', 2.352, 48.857, '1940-06-14T06:00', 'W'), ('Provins', 3.30, 48.56, '1940-06-14T18:00', 'W'),
 ('Corbeil', 2.48, 48.61, '1940-06-14T18:00', 'W'), ('Rambouillet', 1.83, 48.64, '1940-06-14T18:00', 'W'), ('Troyes', 4.08, 48.30, '1940-06-14T18:00', 'D'),
 ('Verdun', 5.38, 49.16, '1940-06-15T12:00', '-'), ('Chaumont', 5.14, 48.11, '1940-06-15T12:00', '-'), ('Langres', 5.33, 47.86, '1940-06-15T18:00', '-'),
 ('Sens', 3.28, 48.20, '1940-06-15T06:00', '-'), ('Auxerre', 3.57, 47.80, '1940-06-15T18:00', '-'), ('Chartres', 1.49, 48.45, '1940-06-15T18:00', '-'),
 ('Gray', 5.59, 47.45, '1940-06-16T06:00', '-'), ('Besancon', 6.02, 47.24, '1940-06-16T20:00', 'D'), ('Dijon', 5.04, 47.32, '1940-06-17T06:00', '-'),
 ('Orleans', 1.91, 47.90, '1940-06-16T12:00', 'W'), ('Gien', 2.63, 47.69, '1940-06-16T18:00', 'W'), ('Pontarlier', 6.35, 46.90, '1940-06-17T12:00', 'W'),
 ('Belfort', 6.86, 47.64, '1940-06-18T12:00', 'W'), ('Vesoul', 6.15, 47.62, '1940-06-17T12:00', '-'), ('Montbeliard', 6.80, 47.51, '1940-06-18T06:00', '-'),
 ('Colmar', 7.36, 48.08, '1940-06-17T12:00', 'W'), ('Selestat', 7.45, 48.26, '1940-06-17T18:00', 'W'), ('Mulhouse', 7.34, 47.75, '1940-06-17T18:00', 'W'),
 ('Sarreguemines', 7.07, 49.11, '1940-06-15T12:00', '-'), ('Saint-Avold', 6.70, 49.10, '1940-06-16T06:00', '-'), ('Metz', 6.18, 49.12, '1940-06-17T12:00', 'D'),
 ('Thionville', 6.17, 49.36, '1940-06-17T18:00', '-'), ('Longuyon', 5.60, 49.44, '1940-06-13T18:00', '-'), ('Longwy', 5.77, 49.52, '1940-06-14T06:00', '-'),
 ('Montmedy', 5.37, 49.52, '1940-06-13T12:00', '-'), ('Nancy', 6.18, 48.69, '1940-06-18T12:00', 'D'), ('Sarrebourg', 7.05, 48.73, '1940-06-18T12:00', '-'),
 ('Luneville', 6.50, 48.59, '1940-06-19T06:00', 'D'), ('Saverne', 7.36, 48.74, '1940-06-19T06:00', '-'), ('Strasbourg', 7.75, 48.58, '1940-06-19T12:00', 'D'),
 ('Haguenau', 7.79, 48.82, '1940-06-19T18:00', '-'), ('Wissembourg', 7.94, 49.04, '1940-06-19T18:00', '-'), ('Bitche', 7.43, 49.05, '1940-06-20T12:00', '-'),
 ('Toul', 5.89, 48.68, '1940-06-20T12:00', 'D'), ('Epinal', 6.45, 48.17, '1940-06-20T12:00', 'D'), ('Saint-Die', 6.95, 48.28, '1940-06-21T12:00', '-'),
 ('Gerardmer', 6.88, 48.07, '1940-06-22T12:00', '-'), ('Remiremont', 6.59, 48.02, '1940-06-21T18:00', '-'),
 ('Alencon', 0.09, 48.43, '1940-06-17T12:00', 'D'), ('Lisieux', 0.23, 49.15, '1940-06-17T12:00', '-'), ('Caen', -0.37, 49.18, '1940-06-18T12:00', '-'),
 ('Le Mans', 0.20, 48.00, '1940-06-17T18:00', 'D'), ('Laval', -0.77, 48.07, '1940-06-18T06:00', 'D'),
 ('Mayenne', -0.62, 48.30, '1940-06-17T22:00', '-'), ('Fougeres', -1.20, 48.35, '1940-06-18T03:00', '-'), ('Saint-Lo', -1.09, 49.12, '1940-06-18T18:00', '-'),
 ('Cherbourg', -1.62, 49.64, '1940-06-19T06:00', 'W'), ('Rennes', -1.68, 48.11, '1940-06-18T07:00', 'R'), ('Saint-Malo', -2.01, 48.65, '1940-06-18T18:00', '-'),
 ('Saint-Brieuc', -2.76, 48.51, '1940-06-19T06:00', '-'), ('Morlaix', -3.83, 48.58, '1940-06-19T18:00', '-'), ('Brest', -4.49, 48.39, '1940-06-20T06:00', 'W'),
 ('Quimper', -4.10, 48.00, '1940-06-20T12:00', '-'), ('Vannes', -2.76, 47.66, '1940-06-20T06:00', '-'), ('Lorient', -3.37, 47.75, '1940-06-21T06:00', '-'),
 ('Blois', 1.33, 47.59, '1940-06-18T06:00', '-'), ('Vierzon', 2.07, 47.22, '1940-06-19T12:00', 'W'), ('Tours', 0.69, 47.39, '1940-06-20T06:00', '-'),
 ('Angers', -0.55, 47.47, '1940-06-19T18:00', '-'), ('Saumur', -0.08, 47.26, '1940-06-20T18:00', '-'), ('Nantes', -1.55, 47.22, '1940-06-19T18:00', '-'),
 ('Saint-Nazaire', -2.21, 47.27, '1940-06-21T12:00', '-'), ('Cholet', -0.88, 47.06, '1940-06-21T12:00', '-'), ('Poitiers', 0.34, 46.58, '1940-06-22T12:00', '-'),
 ('Niort', -0.46, 46.32, '1940-06-22T18:00', '-'), ('La Roche-sur-Yon', -1.43, 46.67, '1940-06-22T12:00', '-'), ('La Rochelle', -1.15, 46.16, '1940-06-23T12:00', '-'),
 ('Rochefort', -0.96, 45.94, '1940-06-23T18:00', '-'), ('Angouleme', 0.16, 45.65, '1940-06-24T12:00', 'W'), ('Cognac', -0.33, 45.70, '1940-06-24T12:00', '-'),
 ('Royan', -1.03, 45.62, '1940-06-24T12:00', '-'), ('Chalon-sur-Saone', 4.85, 46.78, '1940-06-18T12:00', '-'), ('Moulins', 3.33, 46.57, '1940-06-18T18:00', 'M'),
 ('Nevers', 3.16, 46.99, '1940-06-17T18:00', '-'), ('Bourges', 2.40, 47.08, '1940-06-19T12:00', 'B'), ('Chatellerault', 0.55, 46.82, '1940-06-21T18:00', '-'),
 # after the armistice, on into the rest of the occupied zone: the first Germans in Bordeaux 27 June (Liberation's chronicle of
 # the occupation of Bordeaux runs 'from 27 June 1940'; the occupation in full from 1 July); the Basque coast 27 June (W)
 ('Blaye', -0.66, 45.13, '1940-06-26T06:00', '-'), ('Libourne', -0.24, 44.92, '1940-06-26T12:00', '-'), ('Bordeaux', -0.58, 44.84, '1940-06-27T06:00', 'L'),
 ('Arcachon', -1.17, 44.66, '1940-06-27T18:00', '-'), ('Mont-de-Marsan', -0.50, 43.89, '1940-06-27T12:00', '-'), ('Dax', -1.05, 43.71, '1940-06-27T16:00', '-'),
 ('Bayonne', -1.47, 43.49, '1940-06-27T20:00', '-'), ('Hendaye', -1.78, 43.36, '1940-06-27T23:00', 'W'),
 # past the later demarcation line, before the cease-fire (00:35 on 25 June), the ground they gave up again (BEY below). (src: B =
 # "Battle for France", day by day, ron84z.neocities.org/40/06/bff40-48: Vichy and Roanne taken 19 June, Lyon outflanked; Montlucon,
 # Riom and Thiers entered 20 June; Issoudun and Chateauroux behind them by the morning of 23 June, the Creuse not crossed;
 # Saint-Etienne taken the morning of 24 June, the outskirts of Tournon and Andance reached, Aix-les-Bains taken, Les Echelles
 # given up at 20:20 on 24 June, the Isere not crossed at Voreppe. P = Presses universitaires de Grenoble (pug.fr/extract/4184)
 # and Lyon Capitale: the Germans in Lyon 19 June. C = the Musee de la Resistance, Clermont-Ferrand: the Germans there 21 June)
 ('Vichy', 3.426, 46.128, '1940-06-19T18:00', 'B'), ('Roanne', 4.07, 46.04, '1940-06-19T18:00', 'B'), ('Lyon', 4.835, 45.764, '1940-06-19T20:00', 'P'),
 ('Macon', 4.83, 46.31, '1940-06-19T12:00', '-'), ('Villefranche', 4.72, 45.99, '1940-06-19T16:00', '-'), ('Bourg-en-Bresse', 5.23, 46.21, '1940-06-19T18:00', '-'),
 ('Gannat', 3.20, 46.10, '1940-06-20T06:00', '-'), ('Montlucon', 2.60, 46.34, '1940-06-20T12:00', 'B'), ('Riom', 3.11, 45.89, '1940-06-20T14:00', 'B'),
 ('Thiers', 3.55, 45.86, '1940-06-20T16:00', 'B'), ('Clermont-Ferrand', 3.08, 45.78, '1940-06-21T09:00', 'C'), ('Amberieu', 5.36, 45.96, '1940-06-21T06:00', '-'),
 ('Vienne', 4.87, 45.53, '1940-06-21T12:00', '-'), ('Issoudun', 1.99, 46.95, '1940-06-21T18:00', 'B'), ('Chateauroux', 1.69, 46.81, '1940-06-22T12:00', 'B'),
 ('Bellegarde', 5.83, 46.11, '1940-06-22T12:00', '-'), ('Voiron', 5.59, 45.36, '1940-06-23T12:00', '-'), ('Argenton', 1.52, 46.60, '1940-06-23T18:00', '-'),
 ('Saint-Etienne', 4.39, 45.44, '1940-06-24T08:00', 'B'), ('Annonay', 4.67, 45.24, '1940-06-24T12:00', '-'), ('Andance', 4.80, 45.24, '1940-06-24T10:00', 'B'),
 ('Tournon', 4.83, 45.09, '1940-06-24T16:00', 'B'), ('Aix-les-Bains', 5.91, 45.69, '1940-06-24T12:00', 'B'), ('Les Echelles', 5.75, 45.44, '1940-06-24T20:00', 'B'),
]
# the furthest the Germans got past the demarcation line at the cease-fire (B; between the towns above, '-'): west to east, from
# the occupied zone by Chatellerault along the Creuse, south of Montlucon, Clermont-Ferrand, Thiers and Saint-Etienne, to the
# Rhone at Tournon, the Isere above Voreppe, Les Echelles, Aix-les-Bains, and north to the Swiss border west of Geneva
FURTH = [(0.4, 46.9), (0.81, 46.79), (1.06, 46.63), (1.52, 46.56), (1.85, 46.35), (2.25, 46.2), (2.6, 46.24), (2.85, 46.0), (2.95, 45.72),
         (3.15, 45.68), (3.5, 45.75), (3.68, 45.79), (3.9, 45.6), (4.3, 45.37), (4.55, 45.19), (4.79, 45.19), (4.86, 45.07), (5.0, 45.12),
         (5.3, 45.25), (5.63, 45.29), (5.75, 45.42), (5.85, 45.6), (5.94, 45.65), (5.97, 45.85), (5.9, 46.05), (5.96, 46.13)]
# they gave it up again from 26 June (B: "Other units withdraw to the demarcation line, evacuating Chateauroux, Montlucon, Clermont-
# Ferrand, Thiers, Vichy, Saint-Etienne, Roanne, Annonay, Vienne, Lyons ... and Macon"), the Auvergne first: the French
# government came to Clermont-Ferrand on 29 June and to Vichy on 1 July (M = Moulins, "Moulins sous l'Occupation", 2021, and the
# Puy-de-Dome council), so the Germans had left by then ('-' 28 June); Lyon last, in the night of 6-7 July (P). Between, '-'
WITHDRAW = [('Chateauroux', 1.69, 46.81, '1940-06-27T12:00', '-'), ('Montlucon', 2.60, 46.34, '1940-06-27T18:00', '-'), ('Clermont-Ferrand', 3.08, 45.78, '1940-06-27T12:00', '-'),
            ('Vichy', 3.426, 46.128, '1940-06-28T06:00', '-'), ('Thiers', 3.55, 45.86, '1940-06-28T00:00', '-'), ('Roanne', 4.07, 46.04, '1940-07-02T12:00', '-'),
            ('Saint-Etienne', 4.39, 45.44, '1940-07-03T12:00', '-'), ('Vienne', 4.87, 45.53, '1940-07-05T12:00', '-'), ('Aix-les-Bains', 5.91, 45.69, '1940-07-05T00:00', '-'),
            ('Lyon', 4.835, 45.764, '1940-07-07T00:00', 'P'), ('Villefranche', 4.72, 45.99, '1940-07-07T03:00', '-'), ('Bourg-en-Bresse', 5.23, 46.21, '1940-07-07T03:00', '-'),
            ('Macon', 4.83, 46.31, '1940-07-07T06:00', '-')]
# and the ground south of the line that the Germans had taken by the cease-fire and gave up again in the following days (FURTH,
# WITHDRAW below): German from the day they got there, French (the Vichy colour) from the day they left. (Before, the advance
# stopped dead at the line, as if the Germans were colouring in a shape drawn in advance: the owner, Dec 13)
FREEZ = FRA & ~OCC
BEY = raster(polys_of(Polygon(FURTH + [(6.1, 46.25), (6.1, 49.5), (-1.0, 49.5), (-1.0, 46.9)]).buffer(0))) & FREEZ   # (closed through Geneva: not the Chablais)
print('past the line at the cease-fire', round(BEY.sum() * kmr * kmr), 'km2')
# the fronts that stood still. The Somme, the Crozat canal, the Ailette and the Aisne (the Weygand line), from the sea to the
# Maginot Line: the Germans on its north bank from 18-20 May (from the east), over it from 5 June on the Somme, 7-8 June by
# Soissons, 9-10 June by Rethel (D, W), and the Maginot Line from Montmédy east, given up 13-16 June ('-' all along: the days at
# each point are placed between the documented ones). Each point: lon, lat, the day the north side was reached, the day the
# Germans crossed
WEYGAND = [(1.6, 50.19, '1940-05-20T20:00', '1940-06-07T18:00'), (1.83, 50.105, '1940-05-20T17:00', '1940-06-06T12:00'),
           (2.0, 50.0, '1940-05-20T14:00', '1940-06-05T12:00'), (2.17, 49.94, '1940-05-20T10:00', '1940-06-05T18:00'),
           (2.3, 49.89, '1940-05-20T06:00', '1940-06-06T06:00'), (2.52, 49.91, '1940-05-19T22:00', '1940-06-06T12:00'),
           (2.72, 49.94, '1940-05-19T14:00', '1940-06-06T18:00'), (2.93, 49.93, '1940-05-19T08:00', '1940-06-07T00:00'),
           (3.07, 49.75, '1940-05-19T00:00', '1940-06-07T06:00'), (3.2, 49.71, '1940-05-18T18:00', '1940-06-07T12:00'),
           (3.22, 49.62, '1940-05-18T14:00', '1940-06-07T18:00'), (3.45, 49.52, '1940-05-18T06:00', '1940-06-08T06:00'),
           (3.7, 49.46, '1940-05-17T20:00', '1940-06-09T00:00'), (3.95, 49.42, '1940-05-17T08:00', '1940-06-09T12:00'),
           (4.2, 49.47, '1940-05-16T20:00', '1940-06-09T18:00'), (4.37, 49.51, '1940-05-16T12:00', '1940-06-10T00:00'),
           (4.62, 49.48, '1940-05-16T16:00', '1940-06-10T12:00'), (4.85, 49.5, '1940-05-17T20:00', '1940-06-11T00:00'),
           (5.15, 49.5, '1940-05-15T12:00', '1940-06-12T00:00'), (5.37, 49.53, '1940-05-13T12:00', '1940-06-13T00:00'),
           (5.6, 49.45, '1940-05-11T12:00', '1940-06-13T12:00'), (5.9, 49.47, '1940-05-10T18:00', '1940-06-14T06:00'),
           (6.17, 49.43, '1940-05-10T12:00', '1940-06-15T12:00'), (6.36, 49.47, '1940-05-10T10:00', '1940-06-16T00:00')]
# the border with Germany: crossed into the Low Countries at dawn 10 May (04:35). Into France: the Saar between Saint-Avold
# and Sarralbe 14 June (Operation Tiger), the Rhine between Schoenau and Neuf-Brisach 15 June (Kleiner Baer) (W, D); the rest
# of the border once the Maginot Line behind it was given up (worked out: 16 June by Thionville and Bitche, 17 June down the
# Rhine to Basel, 19 June from Strasbourg to Lauterbourg). Along the borders with Belgium and Luxembourg from Montmedy east
# (the Maginot Line) the Germans stood at the border until 13-16 June, as on the Weygand line above
def border_day(lo, la):
    if la > 48.95:
        return day('1940-06-19T12:00') if lo >= 7.7 else day('1940-06-16T12:00') if lo >= 7.4 else day('1940-06-14T18:00') if lo >= 6.6 else day('1940-06-16T00:00')
    return day('1940-06-15T12:00') if 47.95 < la < 48.35 else day('1940-06-17T06:00') if la <= 47.95 else day('1940-06-19T06:00')
LOWDAY = day('1940-05-10T04:35')
TI = Transformer.from_crs(S['proj'], 'EPSG:4326', always_xy=True)
def lonlat(X, Y): return TI.transform((np.asarray(X, float) / R - S['W'] / 2) / k + xc, yc - (np.asarray(Y, float) / R - PY - S['H'] / 2) / k)
# ---- the times, worked out on a grid of twice the size (1.7 km on the ground): each place takes the average of the places
# round it, the known ones fixed (a harmonic function: smooth, and with no place German before all the ground round it, except
# at the known ones, so the front only moves on from German ground). The coast is no barrier and no source.
F = 2; h2, w2 = H // F, W // F
def down(m): return m[:h2 * F, :w2 * F].reshape(h2, F, w2, F).mean((1, 3))
DOM = OCC | BEY
L2 = down(DOM) > 0; GER2 = down(GH) > 0; L2 &= ~(GER2 & (down(DOM) < 0.5)); FRA2 = L2 & (down(FRA & DOM) >= down(LOW & DOM)); LOW2 = L2 & ~FRA2
Y2, X2 = np.nonzero(L2); LO2, LA2 = lonlat(X2 * F + 0.5, Y2 * F + 0.5)
KV = np.full((h2, w2), np.nan, np.float32); KP = np.zeros((h2, w2), np.int8)          # the known times, and which kind (priority)
def known(mask, val, pri):
    m = mask & L2 & (KP <= pri); KV[m] = np.broadcast_to(val, KV.shape)[m] if np.ndim(val) else val; KP[m] = pri
# 1. along the border with Germany
lon2 = np.full((h2, w2), np.nan); lat2 = np.full((h2, w2), np.nan); lon2[Y2, X2] = LO2; lat2[Y2, X2] = LA2
nb = cv2.dilate(GER2.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & L2
bd = np.where(FRA2, np.vectorize(border_day)(np.nan_to_num(lon2), np.nan_to_num(lat2)), LOWDAY).astype(np.float32)
known(nb, bd, 1)
# the Maginot Line along Belgium and Luxembourg from Montmedy east: the French side of the border, at the day it was crossed
WL = np.array([w[0] for w in WEYGAND]); WX = np.array([day(w[3]) for w in WEYGAND]); WN = np.array([day(w[2]) for w in WEYGAND])
nbL = cv2.dilate(LOW2.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & FRA2 & (np.nan_to_num(lon2) > 5.25)
known(nbL, np.interp(np.nan_to_num(lon2), WL, WX).astype(np.float32), 2)
# and the Belgian and Luxembourg side of the same border, from Bouillon east, German from 10-12 May (from the towns there)
nbB = cv2.dilate(FRA2.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & LOW2 & (np.nan_to_num(lon2) > 4.95)
known(nbB, np.interp(np.nan_to_num(lon2), [4.95, 5.07, 5.31, 5.53, 5.81, 6.0, 6.4], [day(d) for d in ('1940-05-12T06:00', '1940-05-11T20:00', '1940-05-11T12:00', '1940-05-11T06:00', '1940-05-10T14:00', '1940-05-10T12:00', '1940-05-10T10:00')]).astype(np.float32), 2)
# 2. the Weygand line: the ground 3-5 km north of it German from the day the Germans reached it, the ground 3-5 km south from
# the day they crossed (between, the front stands on the line). North of the Maginot Line part, east of 5.25 E, it is the border
def kmpx(la): return km * F * np.cos(np.radians(la))                                    # km per grid cell here
P = np.array([px(lo, la) for lo, la, *_ in WEYGAND]) / F - 0.25                        # (grid cell centres)
P = np.vstack([P[0] + (P[0] - P[1]) / np.linalg.norm(P[0] - P[1]) * 8, P])             # on into the Somme bay
tN = np.r_[WN[0], WN]; tX = np.r_[WX[0], WX]; LON = np.r_[WL[0] - 0.1, WL]
for i in range(len(P) - 1):
    a, b = P[i], P[i + 1]; L_ = np.linalg.norm(b - a); t = (b - a) / L_; n = np.array([t[1], -t[0]])
    if n[1] > 0: n = -n                                                                 # n points north (up)
    for f in np.linspace(0, 1, int(L_ * 4) + 2):
        q = a + (b - a) * f; lo = LON[i] + (LON[i + 1] - LON[i]) * f; la = 49.6; dk = kmpx(la)
        for d in np.arange(3, 5.01, 0.5):
            for side, tv in ((1, tN[i] + (tN[i + 1] - tN[i]) * f), (-1, tX[i] + (tX[i + 1] - tX[i]) * f)):
                x, y = np.round(q + side * n * d / dk).astype(int)
                if not (0 <= x < w2 and 0 <= y < h2) or not L2[y, x]: continue
                if side == 1 and FRA2[y, x] and lo > 5.25: continue
                if KP[y, x] <= 3: KV[y, x] = tv; KP[y, x] = 3
# 3. the towns, the few grid cells within 1.5 km of each (on its own side of the border)
# the pockets shown, at their last (worked out) size in km: Dunkirk, and the French Second Army Group in the Vosges. (Lille,
# Calais, Boulogne and Saint-Valery-en-Caux held out a few days too, but in pockets a few km across, specks at the clip's scale:
# they go with the ground round them)
POCKET_R = {'Dunkirk': 5, 'Gerardmer': 12}
used = []; FRENCH = set(n for n in [t[0] for t in TOWNS][[t[0] for t in TOWNS].index('Sedan'):] if n not in ('Poperinge',)) | {'Givet', 'Bray-Dunes'}
for nm, lo, la, d, src in TOWNS:
    x, y = px(lo, la) / F - 0.25; r = 1.5 / kmpx(la); yy_, xx_ = np.ogrid[:h2, :w2]
    m = ((xx_ - x) ** 2 + (yy_ - y) ** 2 <= max(r, 1.01) ** 2) & L2
    m &= FRA2 if nm in FRENCH else LOW2
    if not m.any(): print('  town not in the occupied zone, left out:', nm); continue
    if nm in POCKET_R:                                      # a real pocket: its last size, gone over the last 10 hours
        r = POCKET_R[nm] / kmpx(la); dd = np.sqrt((xx_ - x) ** 2 + (yy_ - y) ** 2); m = (dd <= r) & L2 & (FRA2 if nm in FRENCH else LOW2)
        known(m, (day(d) - 0.4 * dd / r).astype(np.float32), 4)
    else: known(m, day(d), 4)
    used.append((nm, lo, la, day(d), src))
print('known cells', int((KP > 0).sum()), 'of', int(L2.sum()), '; towns', len(used))
# pieces of ground with nothing known in them (islands off the coast) take the nearest known time
lab, nl = nd.label(L2); hasK = np.zeros(nl + 1, bool); hasK[np.unique(lab[KP > 0])] = True; hasK[0] = False
_, (ny, nx) = nd.distance_transform_edt(KP == 0, return_indices=True)
iso = L2 & ~hasK[lab]; KV[iso] = KV[ny, nx][iso]; KP[iso] = 1
U = L2 & (KP == 0); idx = -np.ones((h2, w2), np.int64); idx[U] = np.arange(U.sum()); n_ = int(U.sum())
import scipy.sparse as sp, scipy.sparse.linalg as spl
rows, cols, vals = [], [], []; rhs = np.zeros(n_); deg = np.zeros(n_)
for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
    a = np.zeros((h2, w2), bool); a[max(0, -dy):h2 - max(0, dy), max(0, -dx):w2 - max(0, dx)] = True
    src_ = U & a; ys, xs = np.nonzero(src_); yn, xn = ys + dy, xs + dx; ok = L2[yn, xn]; ys, xs, yn, xn = ys[ok], xs[ok], yn[ok], xn[ok]
    i_ = idx[ys, xs]; np.add.at(deg, i_, 1); j_ = idx[yn, xn]; uk = j_ >= 0
    rows.append(i_[uk]); cols.append(j_[uk]); np.add.at(rhs, i_[~uk], KV[yn[~uk], xn[~uk]])
A = sp.csr_matrix((-np.ones(sum(len(r) for r in rows)), (np.concatenate(rows), np.concatenate(cols))), shape=(n_, n_)) + sp.diags(deg)
import time; t_ = time.time(); sol = spl.spsolve(A.tocsc(), rhs); print('solved', n_, 'cells in', round(time.time() - t_, 1), 's', flush=True)
T2 = np.where(L2, KV, np.nan).astype(np.float32); T2[U] = sol
def up(m2):                                                 # back to the full grid, from one side of the border only
    _, (ny, nx) = nd.distance_transform_edt(~m2, return_indices=True); t = cv2.resize(T2[ny, nx], (w2 * F, h2 * F), interpolation=cv2.INTER_LINEAR)
    return np.pad(t, ((0, H - h2 * F), (0, W - w2 * F)), mode='edge')
TH = np.where(FRA, up(L2 & FRA2), up(L2 & LOW2)).astype(np.float32)
# ---- no ground turns German before German ground reaches it over land: each place's time is at least the latest time on the
# best way to it over land from Germany (found by labelling, in steps of 0.05 day). Islands are reached from the nearest coast,
# six hours after it
BIG = np.float32(1e4)
def reach(T, area, src):
    """each place's time raised to the latest time on the best way to it over land from src: the way whose latest time is
    earliest (worked out exactly, cell by cell, in order of time). (It was done by labelling at steps of 0.05 day, which set
    the times on that step: with the clip's 0.055 day a frame, the front then moved twice as far every tenth frame, a stutter
    the owner saw: Dec 13)"""
    import heapq
    Hh, Ww = T.shape; Wp = Ww + 2
    A_ = np.zeros((Hh + 2, Wp), bool); A_[1:-1, 1:-1] = area; S_ = np.zeros_like(A_); S_[1:-1, 1:-1] = src
    Tp = np.full((Hh + 2, Wp), BIG, np.float64); Tp[1:-1, 1:-1] = np.where(area, T, BIG)
    seed = np.flatnonzero((cv2.dilate(S_.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & A_).ravel())
    aflat = bytearray(A_.ravel().astype(np.uint8).tobytes()); tl = Tp.ravel().tolist(); R_ = [float(BIG)] * len(tl); done = bytearray(len(tl))
    heap = [(tl[i], i) for i in seed.tolist()]
    for r, i in heap: R_[i] = r
    heapq.heapify(heap); offs = (-Wp - 1, -Wp, -Wp + 1, -1, 1, Wp - 1, Wp, Wp + 1); pop, push = heapq.heappop, heapq.heappush
    while heap:
        r, i = pop(heap)
        if done[i]: continue
        done[i] = 1
        for o in offs:
            j = i + o
            if aflat[j] and not done[j]:
                tj = tl[j]; nr = r if r > tj else tj
                if nr < R_[j]: R_[j] = nr; push(heap, (nr, j))
    return np.array(R_, np.float32).reshape(Hh + 2, Wp)[1:-1, 1:-1]
# ---- the pace, and a speed limit. On the picture a front must slide, a pixel or two a frame, never sweep or jump (the owner,
# Dec 13: "I hate jumps"; with one pace for the whole war the fast days, the Netherlands and Belgium on 10-12 May, the dash
# to the coast, Brittany and the Rhone in mid June and the end of the pull-back, swept 5 to 7 px a frame). So the clip's clock
# gives each half day the time its front needs: the fast end of the front's speed that half day (90th percentile, from the
# times smoothed over a few km) at P px a frame, never less than the base pace; the quiet days keep the base pace. The
# pace is written out (out/zones1940_pace.json) and journeys/fr1940.py builds its clock from it. Then what is still faster
# than that on the picture (a patch with one time: the reach above gives every place cut off behind a later place that
# same later time) is held to it: each place no sooner than its earliest neighbour plus the time to cross at the speed
# allowed then (forward only: pulled back from the free south too, the pockets, Dunkirk and the Vosges, went a week early)
PXCELL = 2.727 * 0.125 / R                                  # screen px a grid cell in fr1940's view of France (camera 2.727, layer 0.125)
P, PLIM, BASE, SMAX = 2.0, 2.6, 0.302, 1.0                 # px a frame aimed at, held to; seconds a day at the base pace, at most
# (at most a second a day: the run down the Atlantic coast to Hendaye, 26-27 June, would otherwise crawl at 3 s a day; it is
# spread by the speed limit instead, the coast towns some hours later)
NB = 140; SPD = np.full(NB, BASE)                           # seconds a day for each half day from day 0
def front_pace(T, area):
    w = nd.gaussian_filter(area.astype(np.float32), 4); Ts = nd.gaussian_filter(np.where(area, T, 0).astype(np.float32), 4) / np.maximum(w, 1e-6)
    gy, gx = np.gradient(Ts); v = 1 / np.maximum(np.hypot(gx, gy), 1e-4); sp = np.full(NB, BASE)
    for b_ in range(NB):
        m = area & (T >= b_ / 2) & (T < b_ / 2 + 0.5) & (w > 0.9)
        if m.sum() > 200: sp[b_] = max(BASE, float(np.percentile(v[m], 90)) * PXCELL / (P * 60))
    return sp
def smooth_pace(sp):
    sp = nd.maximum_filter1d(np.minimum(sp, SMAX), 3); return np.clip(nd.gaussian_filter1d(sp, 1.0), BASE, SMAX)
def push(T0, area, src, rev=None):
    """each place no sooner than its earliest neighbour plus the time to cross it at the speed allowed then (SPD); rev: the
    times are counted back from rev (the pull)"""
    import heapq
    Hh, Ww = T0.shape; Wp = Ww + 2
    A_ = np.zeros((Hh + 2, Wp), bool); A_[1:-1, 1:-1] = area; S_ = np.zeros_like(A_); S_[1:-1, 1:-1] = src & ~area
    Tp = np.full((Hh + 2, Wp), BIG, np.float64); Tp[1:-1, 1:-1] = np.where(area, T0, BIG)
    aflat = bytearray(A_.ravel().astype(np.uint8).tobytes()); tl = Tp.ravel().tolist(); D_ = [float(BIG)] * len(tl); done = bytearray(len(tl))
    cs = (PLIM * 60 * SPD / PXCELL).tolist()                # cells a day allowed in each half day
    heap = [(0.0, i) for i in np.flatnonzero(S_.ravel()).tolist()]
    for _, i in heap: D_[i] = 0.0
    # a piece of ground the sources do not touch over land (an island: Zeeland, Re, Oleron) spreads from its own first place
    lab_, nI = nd.label(A_, structure=np.ones((3, 3))); tch = np.zeros(nI + 1, bool)
    tch[np.unique(lab_[cv2.dilate(S_.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & A_])] = True
    for c_ in np.nonzero(~tch[1:])[0] + 1:
        cells = np.flatnonzero((lab_ == c_).ravel()); i = int(cells[np.argmin(Tp.ravel()[cells])]); D_[i] = tl[i]; heap.append((tl[i], i))
    heapq.heapify(heap); offs = ((-Wp - 1, 1.41421), (-Wp, 1.0), (-Wp + 1, 1.41421), (-1, 1.0), (1, 1.0), (Wp - 1, 1.41421), (Wp, 1.0), (Wp + 1, 1.41421)); pop, pu = heapq.heappop, heapq.heappush
    nb_ = len(cs) - 1
    while heap:
        r, i = pop(heap)
        if done[i]: continue
        done[i] = 1
        rd = r if rev is None else rev - r; v_ = cs[min(nb_, max(0, int(rd * 2)))]
        for o, c in offs:
            j = i + o
            if aflat[j] and not done[j]:
                tj = tl[j]; nr = r + c / v_
                if tj > nr: nr = tj
                if nr < D_[j]: D_[j] = nr; pu(heap, (nr, j))
    D = np.array(D_, np.float32).reshape(Hh + 2, Wp)[1:-1, 1:-1]; got = area & (D < BIG)
    return np.where(got, D, T0).astype(np.float32), got
def limit(T0, area, src_fwd, src_back, end):
    D1, r1 = push(np.where(area, T0, 0).astype(np.float32), area, src_fwd)
    D2, r2 = push(np.where(area, end - T0, 0).astype(np.float32), area, src_back, rev=end); D2 = end - D2
    TL = np.where(r1 & r2, (D1 + D2) / 2, np.where(r1, D1, np.where(r2, D2, T0))).astype(np.float32)
    TL, _ = push(np.where(area, TL, 0).astype(np.float32), area, src_fwd)
    return np.where(area, TL, T0).astype(np.float32)
def flat_km2(T, area):                                      # ground whose front is faster on the picture than PLIM px a frame (a check)
    gy, gx = np.gradient(np.where(area, T, np.nan)); v = 1 / np.maximum(np.hypot(gx, gy), 1e-9)
    lim = (PLIM * 60 * SPD / PXCELL)[np.clip((np.nan_to_num(T) * 2).astype(int), 0, NB - 1)]
    return round(float((area & (v > lim * 1.5)).sum()) * kmr * kmr)
t_ = time.time(); TR = reach(TH, DOM, GH); print('reach', round(time.time() - t_), 's', flush=True)
for it in range(10):                                        # islands, one ring out at a time
    left = DOM & (TR >= BIG)
    if not left.any(): break
    lab_, nI = nd.label(left, structure=np.ones((3, 3))); held_ = (DOM & (TR < BIG)) | GH
    dist, (iy, ix) = nd.distance_transform_edt(~held_, return_indices=True); src_t = np.where(GH, 0, TR)[iy, ix]
    for i in range(1, nI + 1):
        m_ = lab_ == i
        if dist[m_].min() * km > 30: continue
        TR[m_] = np.maximum(TH[m_], float(src_t[m_][np.argmin(dist[m_])]) + 0.25)
    print('  islands round', it + 1, nI, 'pieces', round(left.sum() * kmr * kmr), 'km2')
left = DOM & (TR >= BIG); TR[left] = TH[left]; print('  not reached, own times:', round(left.sum() * kmr * kmr), 'km2')
# ---- pockets. Where a town fell a little later than the ground round it, a speck of French ground is left inside the German
# area. Only the pockets above stay, and the islands of Zeeland (taken on their own days): any other piece of French ground
# under 600 km2 cut off from the rest of France (by German ground, or German ground and the sea) is taken from its edges, 60 km
# a day; and a pocket that stays, once it is down to 40 km2 (it would otherwise linger as a speck round its town)
POCKETS = [px(lo, la).round().astype(int) for nm, lo, la, d, src in TOWNS if nm in POCKET_R or nm in ('Middelburg', 'Vlissingen', 'Kortgene', 'Zierikzee', 'Tholen', 'Goes')]
PK = np.zeros((H, W), bool)
for x, y in POCKETS: PK[y - 1:y + 2, x - 1:x + 2] = True
Tf = np.where(DOM, TR, np.where(POL, BIG, -1)).astype(np.float32); Tf[GH] = -1; AMAX = 600 / (kmr * kmr); AMIN = 40 / (kmr * kmr); t_ = time.time(); npk = 0
for t in np.arange(3.2, float(TR[DOM].max()), 0.05):
    free = Tf > t; lab_, nf = nd.label(free, structure=np.ones((3, 3)))
    if nf < 2: continue
    area = np.bincount(lab_.ravel()); small = area < AMAX; small[0] = False
    if not small[1:].any(): continue
    ger = cv2.dilate(((Tf <= t) & (Tf >= -0.5) | GH).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    touch = np.zeros(nf + 1, bool); touch[np.unique(lab_[ger & free])] = True
    keep = np.zeros(nf + 1, bool); keep[np.unique(lab_[PK & free])] = True
    for i in np.nonzero(small & touch & (~keep | (area < AMIN)))[0]:
        sl = nd.find_objects((lab_ == i).astype(np.uint8))[0]; sl = (slice(max(0, sl[0].start - 1), sl[0].stop + 1), slice(max(0, sl[1].start - 1), sl[1].stop + 1))
        m_ = lab_[sl] == i; d_ = nd.distance_transform_edt(~ger[sl]) * kmr   # (from the German side only, not from the sea)
        Tf[sl][m_] = np.minimum(Tf[sl][m_], t + d_[m_] / 60); npk += 1
TR = np.where(DOM, np.minimum(TR, Tf), TR).astype(np.float32)
print('small pockets closed:', npk, 'in', round(time.time() - t_), 's')
t_ = time.time(); SPD = smooth_pace(front_pace(TR, DOM & (TR < BIG))); fb = flat_km2(TR, DOM & (TR < BIG))
TR, _ = push(TR, DOM & (TR < BIG), GH)
print('speed limit on the advance:', fb, 'km2 too fast before,', flat_km2(TR, DOM), 'after, in', round(time.time() - t_), 's', flush=True)
def at(T, lo, la):
    x, y = np.round(px(lo, la)).astype(int); w = T[y - 1:y + 2, x - 1:x + 2][DOM[y - 1:y + 2, x - 1:x + 2]]; return float(np.median(w)) if w.size else float('nan')
err = [(nm, at(TR, lo, la) - d, at(TH, lo, la) - d) for nm, lo, la, d, src in used]
bad = [e for e in err if abs(e[1]) > 0.25]
print('towns off by over 6 hours:', len(bad), ' '.join(f'{n}:{e:+.2f}({h:+.2f})' for n, e, h in bad))
print('raised by the reach: ', round((DOM & (TR > TH + 0.1)).sum() * kmr * kmr), 'km2, by up to', round(float(np.max(np.where(DOM, TR - TH, 0))), 2), 'days')
lab_, nR = nd.label(DOM & (TR > TH + 0.5), structure=np.ones((3, 3)))
for i in range(1, nR + 1):
    yy_, xx_ = np.nonzero(lab_ == i)
    if len(yy_) * kmr * kmr < 20: continue
    lo_, la_ = lonlat(xx_.mean(), yy_.mean()); print(f'  raised: {len(yy_) * kmr * kmr:.0f} km2 at {float(lo_):.2f},{float(la_):.2f} by up to {float((TR - TH)[lab_ == i].max()):.1f} days, from day {float(TH[lab_ == i].min()):.1f}')
def pace(T):                                                # ground taken in each half day, in thousand km2
    h = np.histogram(T[DOM], bins=np.arange(3, 53.01, 0.5))[0] * kmr * kmr / 1000; return ' '.join(f'{v:.0f}' for v in h)
print('taken per half day from 10 May:', pace(TR))
np.save('out/zones1940_T.npy', np.where(DOM, TR, np.nan).astype(np.float32)); np.save('out/zones1940_TH.npy', np.where(DOM, TH, np.nan).astype(np.float32))
# ---- out: German from its time; the rest of France (under the Vichy government) takes the lighter colour from 26 June
VICHY = day('1940-06-26')
(fx0, fy0), (fx1, fy1) = px(6.8, 54.0), px(8.6, 53.4); FRIS = np.zeros((H, W), bool); FRIS[int(fy0):int(fy1) + 1, int(fx0):int(fx1) + 1] = True
N = H * W; s0 = np.where(POL, 0, 255).astype(np.uint8); s0[GH | (GH_ALL & FRIS)] = 1; s0 = s0.reshape(-1)   # (and Germany's own islands)
ev_t = np.zeros((3, N), np.uint16); ev_s = np.full((3, N), 255, np.uint8)
def put(mask, T, v):
    idx_ = np.flatnonzero(mask.reshape(-1)); k_ = (ev_s[:, idx_] != 255).sum(0); tt = np.maximum(1, np.round(T.reshape(-1)[idx_] * 100)).astype(np.uint16)
    ev_t[k_, idx_] = tt; ev_s[k_, idx_] = v
# ---- the ground past the line, given up again (WITHDRAW): each place's day worked out as for the advance (the average of the
# places round it), between the far edge (the Germans left it first: 26 June in the west, 1-2 July in the Rhone valley, '-')
# and the line (last: 28 June in the west, 7 July by Lyon and Macon, '-'), with the towns fixed; then no ground goes back to
# the French before French ground reaches it (so no French island opens inside the German area)
def solve(dom, KV_):
    U_ = dom & np.isnan(KV_); idx = -np.ones((H, W), np.int64); idx[U_] = np.arange(U_.sum()); n_ = int(U_.sum())
    rows, cols = [], []; rhs = np.zeros(n_); deg = np.zeros(n_)
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        a = np.zeros((H, W), bool); a[max(0, -dy):H - max(0, dy), max(0, -dx):W - max(0, dx)] = True
        ys, xs = np.nonzero(U_ & a); yn, xn = ys + dy, xs + dx; ok = dom[yn, xn]; ys, xs, yn, xn = ys[ok], xs[ok], yn[ok], xn[ok]
        i_ = idx[ys, xs]; np.add.at(deg, i_, 1); j_ = idx[yn, xn]; uk = j_ >= 0
        rows.append(i_[uk]); cols.append(j_[uk]); np.add.at(rhs, i_[~uk], KV_[yn[~uk], xn[~uk]])
    A = sp.csr_matrix((-np.ones(sum(len(r) for r in rows)), (np.concatenate(rows), np.concatenate(cols))), shape=(n_, n_)) + sp.diags(np.maximum(deg, 1e-9))
    out = KV_.copy(); out[U_] = spl.spsolve(A.tocsc(), rhs); return out
YY_, XX_ = np.mgrid[0:H, 0:W]; LOf, _ = lonlat(XX_[BEY], YY_[BEY]); LON_B = np.full((H, W), np.nan); LON_B[BEY] = LOf
KW = np.full((H, W), np.nan)
d1 = lambda d: day(d)
edgeF = BEY & cv2.dilate((FREEZ & ~BEY).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
edgeL = BEY & cv2.dilate(OCC.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
KW[edgeF] = np.interp(LON_B[edgeF], [0, 3.9, 4.3, 4.7, 6.5], [d1('1940-06-26T06:00'), d1('1940-06-26T18:00'), d1('1940-07-01T00:00'), d1('1940-07-02T12:00'), d1('1940-07-02T12:00')])
KW[edgeL] = np.interp(LON_B[edgeL], [0, 3.0, 3.9, 4.3, 4.6, 6.5], [d1('1940-06-28T00:00'), d1('1940-06-28T12:00'), d1('1940-07-03T00:00'), d1('1940-07-05T12:00'), d1('1940-07-07T06:00'), d1('1940-07-07T06:00')])
for nm, lo, la, d, src in WITHDRAW:
    x, y = px(lo, la); m = ((XX_ - x) ** 2 + (YY_ - y) ** 2 <= (1.5 / kmr) ** 2) & BEY
    if not m.any(): print('  withdrawal town not past the line, left out:', nm); continue
    KW[m] = day(d)
t_ = time.time(); TW = solve(BEY, KW).astype(np.float32); TW = np.maximum(TW, TR + 0.5)
TW = np.where(BEY, reach(np.where(BEY, TW, 0).astype(np.float32), BEY, FREEZ & ~BEY), 0).astype(np.float32)
lw = BEY & (TW >= BIG); TW[lw] = d1('1940-07-07T06:00')
SPD = smooth_pace(np.maximum(SPD, front_pace(TW, BEY)))      # (and the pull-back's own pace)
fb = flat_km2(TW, BEY); TW = limit(TW, BEY, FREEZ & ~BEY, OCC, float(TW[BEY].max()) + 1); TW = np.maximum(TW, TR + 0.5)
json.dump({'day0': t0.date().isoformat(), 'step': 0.5, 'sec_per_day': [round(float(x), 4) for x in SPD],
           'about': 'seconds of the clip for each day of the war, by half days from day0 (zones1940.py: the front at most 2 px a frame)'}, open('out/zones1940_pace.json', 'w'))
print('pace: base', BASE, 's a day; war days 2.75-63.5 take', round(float(SPD[5:127].sum() * 0.5), 1), 's; slowest', round(float(SPD.max()), 2), 's a day')
print('speed limit on the withdrawal:', fb, 'km2 too fast before,', flat_km2(TW, BEY), 'after')
print('withdrawal: from', round(float(TW[BEY].min()), 2), 'to', round(float(TW[BEY].max()), 2), 'in', round(time.time() - t_), 's;', int(lw.sum()), 'cells not reached')
for nm, lo, la, d, src in WITHDRAW: print(f'   {nm}: {at(TW, lo, la) - day(d):+.2f}' if BEY[tuple(np.round(px(lo, la)).astype(int)[::-1])] else '', end='')
print()
# the Atlantic coast south of the Gironde, given to the occupied zone but reached only after the cease-fire, takes the Vichy
# colour with the rest of free France on 26 June and goes German as the Germans arrive (so no line is drawn ahead of them)
late = OCC & (TR > VICHY); print('reached after the armistice:', round(late.sum() * kmr * kmr), 'km2')
put(late, np.full((H, W), VICHY, np.float32), 2); put(DOM, TR, 1); put(BEY, TW, 2); put(POL & ~DOM, np.full((H, W), VICHY, np.float32), 2)
LAST = int(np.ceil(max(float(TR[DOM].max()), VICHY, float(TW[BEY].max())))) + 1
with open('out/zones1940.bin', 'wb') as fo:
    fo.write(np.array([W, H, int(R * 1000), LAST], np.int32).tobytes()); fo.write(s0.tobytes()); fo.write(ev_t.tobytes()); fo.write(ev_s.tobytes())
json.dump({'day0': t0.date().isoformat(), 'off': [0, -PY], 'about': 'off: top left of the grid in w1940fr map pixels. out/zones1940.bin: int32 W,H,R*1000,last day; uint8 state at day 0 (0 France, 1 Germany (Germany itself too), 2 Vichy France, 255 outside); uint16 x3 change times (1/100 day); uint8 x3 new states'}, open('out/zones1940.json', 'w'))
print('written', W, H, 'last day', LAST)
# check sheet: the states on 20 days, with towns
def state_at(d):
    T_ = int(round(day(d) * 100)); st = s0.copy()
    for k_ in range(3):
        m_ = (ev_t[k_] > 0) & (ev_t[k_] <= T_); st[m_] = ev_s[k_][m_]
    return st.reshape(H, W)
COL = {0: (215, 170, 120), 1: (140, 140, 140), 2: (190, 190, 200)}
tiles = []
for d in ('1940-05-10T12:00', '1940-05-13', '1940-05-16', '1940-05-19', '1940-05-22', '1940-05-26', '1940-05-31', '1940-06-05', '1940-06-09', '1940-06-12',
          '1940-06-15', '1940-06-18', '1940-06-20', '1940-06-22', '1940-06-24', '1940-06-26T12:00', '1940-06-28', '1940-07-01', '1940-07-04', '1940-07-08'):
    st = state_at(d); im = np.zeros((H, W, 3), np.uint8) + 235
    for v, c in COL.items(): im[st == v] = c
    e = cv2.Canny((st.astype(np.int16) * 60 % 255).astype(np.uint8), 10, 30) > 0; im[e] = (20, 20, 20)
    for nm, lo, la in [('Paris', 2.352, 48.857), ('Brussels', 4.352, 50.847), ('Amsterdam', 4.90, 52.37), ('Vichy', 3.426, 46.128), ('Lyon', 4.835, 45.764), ('Clermont', 3.08, 45.78),
                       ('Bordeaux', -0.579, 44.838), ('Dunkirk', 2.38, 51.03), ('Sedan', 4.94, 49.70), ('Lille', 3.057, 50.63), ('Brest', -4.49, 48.39)]:
        x, y = px(lo, la).astype(int); cv2.circle(im, (x, y), 4, (0, 0, 0), -1); cv2.putText(im, nm, (x + 5, y - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(im, d, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 0), 2); tiles.append(cv2.resize(im, (W // 3, H // 3)))
cv2.imwrite('out/zones1940_check.jpg', np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]), [cv2.IMWRITE_JPEG_QUALITY, 75])
