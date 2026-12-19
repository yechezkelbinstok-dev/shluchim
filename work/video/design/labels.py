# Country and region names for each frame, placed by longitude/latitude, written into the frame JSON in pixels.
import json, sys
from pyproj import Transformer
W, H = 1920, 1080
L = {
 'o1_birth':      [(26.6, 52.7, 'POLAND–LITHUANIA', 'c'), (36.0, 55.2, 'RUSSIAN EMPIRE', 'c')],
 'o2_lubavitch':  [(30.1, 54.62, 'POLAND–LITHUANIA', 'c'), (31.75, 55.25, 'RUSSIAN EMPIRE', 'c')],
 'o3_mezritch':   [(24.8, 53.3, 'POLAND–LITHUANIA', 'c'), (35.5, 55.0, 'RUSSIAN EMPIRE', 'c'), (23.2, 49.4, 'HABSBURG MONARCHY', 'c')],
 'a1_newyork':    [(-76.4, 42.6, 'UNITED STATES', 'c')],
 'a2_washington': [(-78.2, 40.9, 'UNITED STATES', 'c')],
 'w1929eu':      [(10.6, 51.0, 'GERMANY', 'c'), (2.4, 46.9, 'FRANCE', 'c'), (12.4, 43.3, 'ITALY', 'c'), (16.4, 49.5, 'CZECHOSLOVAKIA', 'c'), (14.6, 47.4, 'AUSTRIA', 'c'),
                   (19.6, 46.9, 'HUNGARY', 'c'), (19.0, 51.6, 'POLAND', 'c'), (24.2, 55.6, 'LITHUANIA', 'c'), (25.8, 56.75, 'LATVIA', 'c'), (19.6, 43.6, 'YUGOSLAVIA', 'c'),
                   (21.8, 39.6, 'GREECE', 'c'), (30.4, 29.4, 'EGYPT', 'c'), (25.2, 45.8, 'ROMANIA', 'c'), (33.0, 39.2, 'TURKEY', 'c'), (31.5, 53.6, 'SOVIET UNION', 'c'), (25.0, 42.7, 'BULGARIA', 'c')],
 'w1929il':      [(35.0, 31.2, 'BRITISH MANDATE', 'c'), (36.4, 31.5, 'TRANSJORDAN', 'c'), (33.7, 30.95, 'EGYPT', 'c'), (36.6, 33.25, 'SYRIA', 'c')],
 'w1929me':     [(30.6, 29.75, 'EGYPT', 'c'), (35.05, 30.9, 'BRITISH MANDATE', 'c'), (36.3, 31.0, 'TRANSJORDAN', 'c'), (36.55, 33.35, 'SYRIA', 'c')],
 'w1929dan':     [],
 'w1929il2':     [(35.0, 31.2, 'BRITISH MANDATE', 'c'), (36.4, 31.5, 'TRANSJORDAN', 'c'), (33.7, 30.95, 'EGYPT', 'c'), (36.6, 33.25, 'SYRIA', 'c')],
 'w1930us':      [(-78.0, 44.55, 'CANADA', 'c'), (-84.6, 39.0, 'UNITED STATES', 'c')],
 'a3_chicago':    [(-79.6, 45.3, 'CANADA', 'c'), (-84.2, 38.7, 'UNITED STATES', 'c')],
 'p1_arrest':     [(35.0, 58.6, 'RUSSIAN EMPIRE', 'c'), (21.6, 53.6, 'PRUSSIA', 'c'), (27.6, 53.2, 'PALE OF SETTLEMENT', 'pale')],
 'w1812':        [(38.6, 53.0, 'RUSSIAN EMPIRE', 'c'), (21.6, 52.2, 'DUCHY OF WARSAW', 'c'), (21.4, 54.35, 'PRUSSIA', 'c'), (23.4, 49.85, 'AUSTRIAN EMPIRE', 'c')],
 'w1940':        [(-100.0, 45.0, 'UNITED STATES', 'c'), (-2.0, 52.6, 'UNITED KINGDOM', 'c'), (2.5, 46.8, 'FRANCE', 'c'), (10.5, 51.0, 'GERMANY', 'c'),
                  (-3.8, 39.6, 'SPAIN', 'c'), (-8.0, 39.8, 'PORTUGAL', 'c'), (-72.0, 46.5, 'CANADA', 'c'), (-8.0, 53.2, 'IRELAND', 'c')],
 'w1940fr':      [(2.6, 47.2, 'FRANCE', 'c'), (-3.6, 39.9, 'SPAIN', 'c'), (-8.0, 39.6, 'PORTUGAL', 'c'), (8.6, 50.6, 'GERMANY', 'c'), (10.0, 44.6, 'ITALY', 'c'),
                  (8.0, 46.75, 'SWITZERLAND', 'c'), (4.6, 50.55, 'BELGIUM', 'c')],
 'w1939':        [(-100.0, 45.0, 'UNITED STATES', 'c'), (-2.0, 52.6, 'UNITED KINGDOM', 'c'), (2.5, 46.8, 'FRANCE', 'c'), (10.5, 51.0, 'GERMANY', 'c'),
                  (9.0, 61.5, 'NORWAY', 'c'), (15.5, 62.5, 'SWEDEN', 'c'), (-18.5, 64.8, 'ICELAND', 'c'), (-8.0, 53.2, 'IRELAND', 'c'), (-72.0, 46.5, 'CANADA', 'c')],
 'w1939eu':      [(10.5, 51.5, 'GERMANY', 'c'), (19.5, 52.6, 'POLAND', 'c'), (23.8, 55.5, 'LITHUANIA', 'c'), (25.5, 56.85, 'LATVIA', 'c'), (25.5, 58.75, 'ESTONIA', 'c'),
                  (15.6, 62.6, 'SWEDEN', 'c'), (8.6, 61.0, 'NORWAY', 'c'), (9.2, 56.1, 'DENMARK', 'c'), (26.5, 62.6, 'FINLAND', 'c'), (29.5, 54.0, 'SOVIET UNION', 'c')],
 'w1939pl':      [(15.2, 52.0, 'GERMANY', 'c'), (20.3, 52.9, 'POLAND', 'c'), (23.9, 55.45, 'LITHUANIA', 'c'), (26.3, 52.6, 'SOVIET UNION', 'c'), (19.6, 48.9, 'SLOVAKIA', 'c'),
                  (21.2, 54.45, 'EAST PRUSSIA', 'region')],
 'w1939ny':      [],
 # the 1929 main map (Mercator lon_0=-25, set C1929): America to Eretz Yisroel, under the sharper maps of the Riga-to-Riga clip
 'm1929':        [(-91.0, 36.0, 'UNITED STATES', 'c'), (-80.0, 50.5, 'CANADA', 'c'), (-2.0, 52.6, 'UNITED KINGDOM', 'c'), (-8.0, 53.2, 'IRELAND', 'c'),
                  (2.5, 46.8, 'FRANCE', 'c'), (-3.8, 39.6, 'SPAIN', 'c'), (-8.0, 39.8, 'PORTUGAL', 'c'), (10.6, 51.0, 'GERMANY', 'c'), (19.0, 51.6, 'POLAND', 'c'), (24.2, 55.6, 'LITHUANIA', 'c'), (25.8, 56.75, 'LATVIA', 'c'),
                  (12.4, 43.3, 'ITALY', 'c'), (31.5, 53.6, 'SOVIET UNION', 'c'), (33.0, 39.2, 'TURKEY', 'c'), (30.4, 27.5, 'EGYPT', 'c'), (-5.5, 31.5, 'MOROCCO', 'c'),
                  (2.5, 29.0, 'ALGERIA', 'c')],
 # the 1950 main map (the same Mercator, set C1950: the borders of June 1950), for the Rebbe's first years (journeys/nesius.py)
 'm1950':        [(-91.0, 36.0, 'UNITED STATES', 'c'), (-80.0, 50.5, 'CANADA', 'c'), (-2.0, 52.6, 'UNITED KINGDOM', 'c'), (-8.0, 53.2, 'IRELAND', 'c'),
                  (2.5, 46.8, 'FRANCE', 'c'), (-3.8, 39.6, 'SPAIN', 'c'), (-8.0, 39.8, 'PORTUGAL', 'c'), (9.3, 50.3, 'WEST GERMANY', 'c'), (12.6, 52.3, 'EAST GERMANY', 'c'),
                  (19.0, 52.0, 'POLAND', 'c'), (12.4, 43.3, 'ITALY', 'c'), (31.5, 53.6, 'SOVIET UNION', 'c'), (33.0, 39.2, 'TURKEY', 'c'), (30.4, 27.5, 'EGYPT', 'c'),
                  (-5.5, 31.5, 'MOROCCO', 'c'), (2.5, 29.0, 'ALGERIA', 'c'), (9.5, 34.0, 'TUNISIA', 'c'), (17.0, 27.0, 'LIBYA', 'c'), (21.8, 39.6, 'GREECE', 'c'),
                  (19.6, 43.6, 'YUGOSLAVIA', 'c'), (34.85, 30.9, 'BRITISH MANDATE', 'c'), (36.8, 31.2, 'JORDAN', 'c'), (38.5, 35.0, 'SYRIA', 'c'), (44.0, 33.0, 'IRAQ', 'c'),
                  (44.0, 24.0, 'SAUDI ARABIA', 'c'), (25.2, 45.8, 'ROMANIA', 'c'), (25.0, 42.7, 'BULGARIA', 'c'), (16.4, 49.5, 'CZECHOSLOVAKIA', 'c'), (14.6, 47.4, 'AUSTRIA', 'c'),
                  (19.6, 46.9, 'HUNGARY', 'c'), (8.2, 46.8, 'SWITZERLAND', 'c'), (4.6, 50.6, 'BELGIUM', 'c'), (5.6, 52.3, 'NETHERLANDS', 'c'), (15.5, 62.5, 'SWEDEN', 'c'),
                  (9.0, 61.5, 'NORWAY', 'c'), (9.2, 56.1, 'DENMARK', 'c'), (26.5, 62.6, 'FINLAND', 'c'), (20.0, 41.1, 'ALBANIA', 'c'), (30.0, 15.5, 'SUDAN', 'c')],
 # (the 1967 map: m1950's, out to Los Angeles, and the states of the Sahel, independent by then)
 'm1967':        [(-91.0, 36.0, 'UNITED STATES', 'c'), (-80.0, 50.5, 'CANADA', 'c'), (-2.0, 52.6, 'UNITED KINGDOM', 'c'), (-8.0, 53.2, 'IRELAND', 'c'),
                  (2.5, 46.8, 'FRANCE', 'c'), (-3.8, 39.6, 'SPAIN', 'c'), (-8.0, 39.8, 'PORTUGAL', 'c'), (9.3, 50.3, 'WEST GERMANY', 'c'), (12.6, 52.3, 'EAST GERMANY', 'c'),
                  (19.0, 52.0, 'POLAND', 'c'), (12.4, 43.3, 'ITALY', 'c'), (31.5, 53.6, 'SOVIET UNION', 'c'), (33.0, 39.2, 'TURKEY', 'c'), (30.4, 27.5, 'EGYPT', 'c'),
                  (-5.5, 31.5, 'MOROCCO', 'c'), (2.5, 29.0, 'ALGERIA', 'c'), (9.5, 34.0, 'TUNISIA', 'c'), (17.0, 27.0, 'LIBYA', 'c'), (21.8, 39.6, 'GREECE', 'c'),
                  (19.6, 43.6, 'YUGOSLAVIA', 'c'), (34.85, 30.9, 'BRITISH MANDATE', 'c'), (36.8, 31.2, 'JORDAN', 'c'), (38.5, 35.0, 'SYRIA', 'c'), (44.0, 33.0, 'IRAQ', 'c'),
                  (44.0, 24.0, 'SAUDI ARABIA', 'c'), (25.2, 45.8, 'ROMANIA', 'c'), (25.0, 42.7, 'BULGARIA', 'c'), (16.4, 49.5, 'CZECHOSLOVAKIA', 'c'), (14.6, 47.4, 'AUSTRIA', 'c'),
                  (19.6, 46.9, 'HUNGARY', 'c'), (8.2, 46.8, 'SWITZERLAND', 'c'), (4.6, 50.6, 'BELGIUM', 'c'), (5.6, 52.3, 'NETHERLANDS', 'c'), (15.5, 62.5, 'SWEDEN', 'c'),
                  (9.0, 61.5, 'NORWAY', 'c'), (9.2, 56.1, 'DENMARK', 'c'), (26.5, 62.6, 'FINLAND', 'c'), (20.0, 41.1, 'ALBANIA', 'c'), (30.0, 15.5, 'SUDAN', 'c'),
                  (-102.5, 24.5, 'MEXICO', 'c'), (-10.5, 20.5, 'MAURITANIA', 'c'), (-2.0, 17.5, 'MALI', 'c'), (9.0, 17.5, 'NIGER', 'c'), (18.8, 15.5, 'CHAD', 'c')],
 'w1915':         [(38.6, 53.6, 'RUSSIAN EMPIRE', 'c'), (21.4, 54.35, 'GERMAN EMPIRE', 'c'), (22.6, 48.6, 'AUSTRIA-HUNGARY', 'c')],
 'w1745':        [(34.0, 56.2, 'RUSSIAN EMPIRE', 'c'), (22.31, 56.97, 'COURLAND', 'c'), (21.2, 54.35, 'PRUSSIA', 'c'), (21.0, 47.49, 'AUSTRIA', 'c')],
 # (the Mitteler Rebbe's map: w1745 out to Bohemia, for his journey to Karlsbad in 1825)
 'w1813':        [(34.0, 56.2, 'RUSSIAN EMPIRE', 'c'), (21.2, 54.35, 'PRUSSIA', 'c'), (21.0, 47.49, 'AUSTRIA', 'c')],
 'p2_1915':       [(38.5, 53.2, 'RUSSIAN EMPIRE', 'c'), (21.4, 54.35, 'GERMAN EMPIRE', 'c'), (21.2, 48.75, 'AUSTRIA-HUNGARY', 'c')],
}
L['m1967w'] = L['m1967']   # (the same map with the borders after the Six-Day War, 11 June 1967)
L['m1979'] = L['m1967']    # (the same map with the borders of 26 May 1979: Sinai back to Egypt)
# (3 October 1990: one Germany, named in its middle)
L['m1990'] = [t for t in L['m1967'] if t[2] not in ('WEST GERMANY', 'EAST GERMANY')] + [(10.4, 51.1, 'GERMANY', 'c')]
# (the 1990s: each map the one before with the states of that day; the small ones (the Baltic states, Moldova, Slovenia,
#  Croatia, Bosnia, Macedonia, Slovakia and the rest) are left unnamed by the clips, as Denmark and Belgium are)
# (the SOVIET UNION's spot moved into Russia: at 31.5, 53.6 it now falls in Belarus, and the two names shared a piece)
L['m1991s'] = [t if t[2] != 'SOVIET UNION' else (45.0, 56.0, 'SOVIET UNION', 'c') for t in L['m1990']] + [(28.0, 53.6, 'BELARUS', 'c'), (24.0, 55.3, 'LITHUANIA', 'c'), (25.5, 56.9, 'LATVIA', 'c'), (25.6, 58.7, 'ESTONIA', 'c'),
                            (28.5, 47.2, 'MOLDOVA', 'c')]
L['m1991d'] = [t for t in L['m1991s'] if t[2] != 'SOVIET UNION'] + [(31.2, 49.0, 'UKRAINE', 'c'), (45.0, 56.0, 'RUSSIA', 'c'), (21.7, 41.6, 'MACEDONIA', 'c')]
L['m1992'] = [t for t in L['m1991d'] if t[2] != 'YUGOSLAVIA'] + [(20.8, 43.9, 'YUGOSLAVIA', 'c'), (14.9, 46.1, 'SLOVENIA', 'c'), (16.0, 45.3, 'CROATIA', 'c'),
                                                                  (17.8, 44.2, 'BOSNIA', 'c')]
L['m1993'] = [t for t in L['m1992'] if t[2] != 'CZECHOSLOVAKIA'] + [(15.3, 49.8, 'CZECH REPUBLIC', 'c'), (19.5, 48.7, 'SLOVAKIA', 'c')]
L['m2006'] = [t for t in L['m1993'] if t[2] != 'YUGOSLAVIA'] + [(20.8, 43.9, 'SERBIA', 'c'), (19.3, 42.8, 'MONTENEGRO', 'c')]
L['m2008'] = L['m2006'] + [(20.9, 42.6, 'KOSOVO', 'c')]
L['m2014'] = L['m2008']
L['g1947'] = []   # (the world map: its countries are named by the clip as they come and go, world_borders.py)
REGIONS = [(24.6, 55.35, 'LITHUANIA', 0), (28.7, 54.05, 'WHITE RUSSIA', 0), (23.0, 56.72, 'COURLAND', 0), (26.3, 50.85, 'VOLHYNIA', 0),
           (27.8, 48.95, 'PODOLIA', 0), (33.4, 50.45, 'UKRAINE', 0), (24.2, 49.6, 'GALICIA', 1772)]
SPECS = {s['name']: s for s in json.load(open('frames.json'))}
for n in sys.argv[1:]:
    s = SPECS[n]; T = Transformer.from_crs('EPSG:4326', s['proj'], always_xy=True); xc, yc = T.transform(*s['center']); k = s['k'] / 1000
    W, H = s.get('W', 1920), s.get('H', 1080)
    F = json.load(open(f'out/{n}.json')); F['labels'] = []
    for lon, lat, t, kind in L.get(n, []):
        x, y = T.transform(lon, lat); F['labels'].append([round(W / 2 + (x - xc) * k), round(H / 2 - (y - yc) * k), t, kind])
    import re as _re; yr = int(_re.findall(r'\d{4}', F['en'])[-1])
    for lon, lat, t, since in REGIONS:
        if yr >= 1945: break                                                  # (the old regions' names: not on the maps after the war)
        if yr < since or t in {l[2] for l in F['labels']}: continue          # a region named like a country of the year (Lithuania, 1929) goes
        x, y = T.transform(lon, lat); px, py = W / 2 + (x - xc) * k, H / 2 - (y - yc) * k
        if 120 < px < W - 120 and 40 < py < H - 170 and not (px < 700 and py < 200): F['labels'].append([round(px), round(py), t, 'region'])
    json.dump(F, open(f'out/{n}.json', 'w'), separators=(',', ':'), ensure_ascii=False); print(n, F['labels'])
