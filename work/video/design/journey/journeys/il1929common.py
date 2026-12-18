# The Frierdiker Rebbe's journey to Eretz Yisroel, 22 Tammuz - 6 Elul 5689 (30 Jul - 11 Sep 1929): what the three parts share.
# Stops, dates and how he travelled: data/veyadata route eretz (62 stops; his secretary's diary, Sefer HaSichos 5688-91,
# Sefer HaToldos, Derher). Rails: Natural Earth railroads; the Sinai line of 1929 (Kantara - Romani - Bir el-Abd - Mazar -
# El Arish), long gone, is drawn through its stations. Roads in Eretz Yisroel: Natural Earth's main roads (they follow the
# roads of the Mandate). Times of day are given where the diary has them (Berlin 7:20 am; the sleeper from Berlin 22:50;
# Vienna 1 pm to 9 pm); elsewhere a plain daytime.
PLACES = {
 'Riga': (24.106, 56.949), 'Meitene': (23.67, 56.416), 'Siauliai': (23.32, 55.93), 'Tilsit': (21.88, 55.08), 'Königsberg': (20.51, 54.71),
 'Dirschau': (18.78, 54.09), 'Schneidemühl': (16.73, 53.15), 'Berlin': (13.405, 52.52), 'Prague': (14.421, 50.088), 'Vienna': (16.373, 48.208),
 'Udine': (13.2346, 46.0711), 'Trieste': (13.777, 45.65), 'Brindisi': (17.946, 40.638), 'Alexandria': (29.919, 31.2), 'Benha': (31.1833, 30.4667),
 'Kantara': (32.312, 30.857), 'Romani': (32.62, 31.03), 'Bir el-Abd': (33.01, 31.02), 'Mazar': (33.37, 31.06), 'El Arish': (33.80, 31.13),
 'Rafah': (34.25, 31.29), 'Aza': (34.46, 31.50), 'Rechovos': (34.811, 31.894), 'Be’er Yaakov': (34.838, 31.9425), 'Lod': (34.888, 31.951),
 'Battir': (35.136, 31.7306), 'Yerushalayim': (35.222, 31.778), 'Shechem': (35.262, 32.222), 'Afula': (35.289, 32.607), 'Teveria': (35.531, 32.793),
 'Tzfas': (35.496, 32.966), 'Meron': (35.44, 32.981), 'Kever Rochel': (35.2022, 31.7193), 'Migdal Eder': (35.119, 31.646), 'Chevron': (35.1107, 31.5247),
 'Motza': (35.16, 31.7925), 'Mikveh Yisroel': (34.7757, 32.0336), 'Tel Aviv': (34.7661, 32.0748), 'Yaffo': (34.752, 32.053), 'Petach Tikva': (34.886, 32.089),
 'Bnei Brak': (34.834, 32.084), 'Cairo': (31.236, 30.044), 'Munich': (11.5755, 48.1372), 'Baden-Baden': (8.241, 48.761), 'Paris': (2.352, 48.857),
 'Le Havre': (0.108, 49.494)}
SINAI = ['Romani', 'Bir el-Abd', 'Mazar']
# by sea: Lloyd Triestino's way, down the Adriatic, out by the Strait of Otranto, south of Greece and Crete to Alexandria
ADRIATIC = [(13.70, 45.58), (13.45, 45.15), (14.25, 44.35), (15.65, 43.25), (16.85, 42.15), (17.75, 41.0), (17.96, 40.655)]
TO_ALEX = [(18.30, 40.35), (19.05, 39.75), (19.65, 38.55), (20.85, 37.0), (22.35, 35.85), (24.1, 34.55), (26.6, 33.1), (28.8, 31.75), (29.86, 31.215)]
FROM_ALEX = [(29.86, 31.215), (28.6, 31.95), (26.2, 33.55), (23.65, 35.05), (21.15, 36.75), (19.85, 38.4), (19.15, 39.85), (18.6, 40.6), (17.4, 41.8), (16.2, 42.95), (14.75, 44.0), (13.75, 44.9), (13.55, 45.35), (13.72, 45.62)]
TINT = {'Weimar Republic': '#c9d7ec', 'Free City of Danzig': '#c9d7ec', 'Second Polish Republic': '#f1d0c2', 'Republic of Lithuania': '#e8dcc0',
        'Republic of Latvia': '#d8e2c8', 'Union of Soviet Socialist Republics': '#b9d2ac', 'Czechoslovakia': '#e2d4ea', 'Republic of Austria': '#efe0b4',
        'Kingdom of Hungary': '#e6d8c4', 'Kingdom of Italy': '#d6e4d0', 'Kingdom of Yugoslavia': '#efd9cf', 'Second Hellenic Republic': '#d3e0ef',
        'Republic of Turkey': '#dccbe8', 'Kingdom of Egypt': '#f0dcc4', 'British Africa': '#e9e2c4', 'French Third Republic': '#f0e0cc',
        'Kingdom of Romania': '#e6dcef', 'Kingdom of Bulgaria': '#f0d6c0', 'Kingdom of Belgium': '#e4e4d2', 'Netherlands': '#e4e4d2', 'Luxembourg': '#e4e4d2',
        'Albania': '#ead8d8', 'French Mandate for Syria and Lebanon': '#e2dcea', 'Kingdom of Hejaz and Nejd': '#efe4d0', 'Italian Africa': '#d6e4d0', 'Swiss Confederation': '#ecd6d6'}
NETS_EU = {'rail': [('../ne_roads/rail_eu.geojson', 1.0)]}
NETS_IL = {'rail': [('../ne_roads/rail_eu.geojson', 1.0)], 'car': [('../ne_roads/roads_il1933.geojson', 1.0)]}   # motor roads of 1933 (data/roads_1933_palestine)
LEAVE = 'He leaves Eretz Yisroel, and travels through Europe to sail for America'
