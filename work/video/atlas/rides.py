# Every train ride of the film on the railways open that day, one line for each stretch (a way back is the same line turned round).
#   python3 rides.py CLIP[:LEG,LEG...] ...   -> $S/atlas/rides/CLIP.LEG.json [[lon, lat], ...]
import sys, os, json, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rail, prep_common as pc, atlas as at
D = at.D + '/../rail'; OUT = at.D + '/rides'; os.makedirs(OUT, exist_ok=True)
S = dict(Rudnia=(31.093, 54.943), Smolensk=(32.02, 54.798), Roslavl=(32.89, 53.94), Bryansk=(34.42, 53.225), Orel=(36.115, 52.985), Kursk=(36.225, 51.752), Kharkov=(36.205, 49.99), Slavyansk=(37.53, 48.84), Nikitovka=(38.03, 48.35), Taganrog=(38.92, 47.235), Rostov=(39.69, 47.218),
 Tula=(37.58, 54.195), Moscow=(37.64, 55.733), MoscowN=(37.656, 55.777), Tver=(35.89, 56.835), Bologoye=(34.05, 57.88), Leningrad=(30.362, 59.93), Rybinsk=(38.84, 58.05), Yaroslavl=(39.83, 57.625), Kostroma=(40.93, 57.762),
 LenV=(30.308, 59.907), LenVarsh=(30.309, 59.908), Pskov=(28.35, 57.813), Ostrov=(28.35, 57.34), Pytalovo=(27.91, 57.065), Rezekne=(27.33, 56.505), Krustpils=(25.85, 56.51), Riga=(24.12, 56.946),
 Jelgava=(23.73, 56.64), Meitene=(23.58, 56.385), Siauliai=(23.32, 55.92), Taurage=(22.28, 55.25), Tilsit=(21.89, 55.075), Konigsberg=(20.495, 54.695), Elbing=(19.42, 54.15), Dirschau=(18.80, 54.095), Konitz=(17.56, 53.70), Schneidemuhl=(16.75, 53.147), Kustrin=(14.64, 52.585), Berlin=(13.435, 52.51), BerlinAnh=(13.382, 52.502), BerlinZoo=(13.332, 52.507),
 Posen=(16.91, 52.402), Kutno=(19.35, 52.228), FrankfurtO=(14.548, 52.336), Warsaw=(20.98, 52.228), WarsawV=(21.03, 52.256), Vilna=(25.284, 54.67), Dvinsk=(26.527, 55.874), Grodno=(23.848, 53.687), Bialystok=(23.133, 53.133),
 Prague=(14.435, 50.083), Vienna=(16.376, 48.22), ViennaS=(16.377, 48.186), Dresden=(13.732, 51.04), Tetschen=(14.21, 50.77), Udine=(13.242, 46.056), Trieste=(13.755, 45.64), Villach=(13.85, 46.617), Brno=(16.613, 49.19), Tabor=(14.676, 49.413), Gmund=(14.98, 48.767),
 Alexandria=(29.905, 31.193), Benha=(31.18, 30.46), Zagazig=(31.507, 30.585), Ismailia=(32.27, 30.6), Kantara=(32.309, 30.855), KantaraE=(32.322, 30.8555), Romani=(32.65, 30.99), Mazar=(33.38, 31.06), Arish=(33.80, 31.115), Rafah=(34.245, 31.285), Aza=(34.47, 31.505), Rechovos=(34.805, 31.893), Lod=(34.874, 31.945), Ramle=(34.877, 31.929), Yerushalayim=(35.2245, 31.7665), Cairo=(31.247, 30.063),
 Munich=(11.558, 48.14), Salzburg=(13.045, 47.813), Stuttgart=(9.182, 48.784), Karlsruhe=(8.40, 48.99), Oos=(8.19, 48.79), Ulm=(9.98, 48.40), Strasbourg=(7.735, 48.585), Nancy=(6.175, 48.69), Chalons=(4.35, 48.955), Paris=(2.36, 48.877), ParisSL=(2.325, 48.877), Rouen=(1.094, 49.449), LeHavre=(0.125, 49.493),
 NewYork=(-73.993, 40.75), NYGC=(-73.977, 40.753), Newark=(-74.164, 40.734), Trenton=(-74.755, 40.218), Philadelphia=(-75.182, 39.956), Wilmington=(-75.551, 39.737), Baltimore=(-76.615, 39.307), Washington=(-77.006, 38.897), Croton=(-73.882, 41.19), Peekskill=(-73.931, 41.285), Beacon=(-73.984, 41.506), Rhinecliff=(-73.951, 41.921), Hudson=(-73.797, 42.254), Poughkeepsie=(-73.938, 41.707), Albany=(-73.741, 42.641), Syracuse=(-76.17, 43.05), Buffalo=(-78.87, 42.88), Cleveland=(-81.694, 41.497), Toledo=(-83.54, 41.638), Elkhart=(-85.972, 41.68), Chicago=(-87.633, 41.875), Milwaukee=(-87.915, 43.035), Detroit=(-83.075, 42.33), Kalamazoo=(-85.585, 42.295), StLouis=(-90.208, 38.628),
 Indianapolis=(-86.16, 39.763), Columbus=(-83.0, 39.97), Pittsburgh=(-79.992, 40.445), Harrisburg=(-76.878, 40.262), Boston=(-71.055, 42.352), Providence=(-71.413, 41.829), NewLondon=(-72.093, 41.354), NewHaven=(-72.927, 41.298), Worcester=(-71.795, 42.262), Springfield=(-72.594, 42.106), Hartford=(-72.682, 41.769), FortWayne=(-85.138, 41.073), Decatur=(-88.948, 39.84),
 Bremerhaven=(8.58, 53.54), Bremen=(8.814, 53.083), Hannover=(9.741, 52.377), Lehrte=(9.975, 52.373), Stendal=(11.853, 52.595), Leipzig=(12.382, 51.345), Plauen=(12.13, 50.505), Eger=(12.38, 50.078), Marienbad=(12.678, 49.957), Pilsen=(13.388, 49.743),
 Brindisi=(17.94, 40.634), Bari=(16.87, 41.118), Ancona=(13.498, 43.607), Bologna=(11.343, 44.506), Verona=(10.982, 45.429), Brenner=(11.505, 47.003), Innsbruck=(11.401, 47.263), Nuremberg=(11.083, 49.446), Saalfeld=(11.373, 50.65), Halle=(11.987, 51.477),
 Czestochowa=(19.12, 50.808), Katowice=(19.017, 50.258), Oderberg=(18.335, 49.905), Olmutz=(17.277, 49.593), Aachen=(6.091, 50.768), Cologne=(6.959, 50.943), Liege=(5.567, 50.624), Namur=(4.862, 50.469), StQuentin=(3.297, 49.84),
 Stockholm=(18.058, 59.33), Goteborg=(11.973, 57.709), ParisLyon=(2.374, 48.844), Nevers=(3.151, 46.987), Moulins=(3.341, 46.559), Vichy=(3.417, 46.126), StGermain=(3.43, 46.21), Lyon=(4.826, 45.749), Marseille=(5.381, 43.303), Nice=(7.262, 43.705), Narbonne=(3.006, 43.19), Cerbere=(3.165, 42.44), Barcelona=(2.176, 41.38), Zaragoza=(-0.89, 41.65), Madrid=(-3.69, 40.406), Lisbon=(-9.12, 38.714), Toulouse=(1.453, 43.611), Badajoz=(-6.98, 38.89), Caceres=(-6.38, 39.46), ValenciaA=(-7.24, 39.4),
 Nikolaev=(32.02, 46.975), Dolinskaya=(32.77, 48.11), KrivoyRog=(33.35, 47.9), Yekaterinoslav=(35.015, 48.477), Cherbourg=(-1.62, 49.633), Caen=(-0.348, 49.176))
R_B = 'Riga Jelgava Meitene Siauliai Taurage Tilsit Konigsberg Elbing Dirschau Konitz Schneidemuhl Kustrin Berlin'
# clip: {leg: (day, stations) or the leg it is the way back of, as -(n + 1)}; 'o0.1': leg 1 of the first of 'others'
R = {
 'rashab': {1: ('1915-10-24', 'Rudnia Smolensk Roslavl Bryansk Orel'), 2: ('1915-11-02', 'Orel Kursk Kharkov Slavyansk Nikitovka Taganrog Rostov'), 'o0.0': ('1909-04-01', 'Nikolaev Dolinskaya KrivoyRog Yekaterinoslav')},
 'frierdiker_rebbe': {0: ('1924-06-03', 'Rostov Taganrog Nikitovka Slavyansk Kharkov'), 1: ('1924-06-04', 'Kharkov Kursk Orel Tula Moscow'), 2: ('1924-06-04', 'MoscowN Tver Bologoye Leningrad'), 3: ('1927-07-03', 'Leningrad Bologoye Rybinsk Yaroslavl Kostroma'), 4: -4, 5: ('1927-10-20', 'LenVarsh Pskov Ostrov Pytalovo Rezekne Krustpils Riga'), 6: ('1928-11-25', 'Riga Krustpils Dvinsk Vilna Grodno Bialystok WarsawV'), 7: -7,
    'o0.0': ('1927-10-19', 'Yekaterinoslav Kharkov Kursk Orel Tula Moscow MoscowN Tver Bologoye Leningrad'), 'o0.1': ('1927-10-25', 'LenVarsh Pskov Ostrov Pytalovo Rezekne Krustpils Riga'), 'o0.2': ('1928-03-14', R_B), 'o0.3': ('1928-11-23', 'Berlin Kustrin Posen Kutno Warsaw'), 'o0.4': ('1928-12-12', 'WarsawV Bialystok Grodno Vilna Dvinsk Krustpils Riga'), 'o0.5': ('1929-01-21', R_B)},
 'rr1930': {0: ('1929-07-30', R_B), 1: ('1929-07-31', 'BerlinAnh Dresden Tetschen Prague Tabor Gmund Vienna'), 2: ('1929-08-01', 'ViennaS Villach Udine Trieste'), 5: ('1929-08-07', 'Alexandria Benha Zagazig Ismailia Kantara'), 6: ('1929-08-07', 'Kantara KantaraE Romani Mazar Arish'), 7: ('1929-08-08', 'Arish Rafah Aza Rechovos Lod Ramle Yerushalayim'),
    25: ('1929-08-22', 'Lod Rechovos Aza Rafah Arish'), 26: -7, 27: ('1929-08-22', 'Kantara Ismailia Zagazig Benha Cairo Benha Alexandria'), 29: ('1929-08-27', 'Trieste Udine Villach Salzburg Munich Ulm Stuttgart Karlsruhe Oos'), 30: ('1929-09-09', 'Oos Strasbourg Nancy Chalons Paris'), 31: ('1929-09-11', 'ParisSL Rouen LeHavre'),
    33: ('1929-12-15', 'NewYork Newark Trenton Philadelphia'), 34: ('1930-01-12', 'Philadelphia Wilmington Baltimore'), 35: ('1930-01-27', 'Baltimore Washington'), 36: -36,  38: ('1930-02-08', 'NYGC Croton Peekskill Beacon Poughkeepsie Rhinecliff Hudson Albany Syracuse Buffalo Cleveland Toledo Elkhart Chicago'), 39: ('1930-03-09', 'Chicago Milwaukee'), 40: -40, 41: ('1930-04-27', 'Chicago Kalamazoo Detroit'), 42: ('1930-05-04', 'Detroit Decatur StLouis'),
    43: ('1930-05-12', 'StLouis Indianapolis Columbus Pittsburgh Harrisburg Philadelphia Trenton Newark NewYork'), 44: ('1930-06-15', 'NYGC NewHaven NewLondon Providence Boston'), 45: ('1930-06-29', 'Boston Worcester'), 46: ('1930-06-29', 'Worcester Springfield'), 47: ('1930-06-30', 'Springfield Hartford NewHaven NYGC'), 
    51: ('1930-07-23', 'Bremerhaven Bremen Hannover'), 52: ('1930-07-23', 'Hannover Lehrte Stendal BerlinZoo'), 53: ('1930-08-10', 'BerlinAnh Leipzig Plauen Eger Marienbad'), 54: -54, 55: -1, 'o1.0': ('1929-08-08', 'Brindisi Bari Ancona Bologna Verona Brenner Innsbruck Munich Nuremberg Saalfeld Halle BerlinAnh')},
 'poland': {0: ('1933-07-04', 'Riga Krustpils Dvinsk Vilna Grodno Bialystok WarsawV'), 1: ('1933-07-06', 'Warsaw Czestochowa Katowice Oderberg Olmutz Prague Pilsen Marienbad'), 2: -2, 5: ('1939-12-14', 'Warsaw Kutno Posen FrankfurtO Berlin'), 6: ('1939-12-16', 'Berlin Kustrin Schneidemuhl Konitz Dirschau Elbing Konigsberg Tilsit Taurage Siauliai Meitene Jelgava Riga'), 8: ('1940-03-05', 'Stockholm Goteborg'),
    'o0.0': ('1933-03-09', 'BerlinZoo Stendal Hannover Cologne Aachen Liege Namur StQuentin Paris')},
 'france': {0: ('1940-06-10', 'ParisLyon Nevers Moulins StGermain Vichy'), 1: ('1940-08-22', 'Vichy StGermain Lyon Marseille Nice'), 2: ('1941-04-16', 'Nice Marseille'), 3: -3, 4: ('1941-05-12', 'Nice Marseille'), 5: ('1941-06-06', 'Marseille Narbonne Cerbere Barcelona Zaragoza Madrid ValenciaA Lisbon')},
 'chicago': {0: ('1942-01-24', 'NYGC Croton Peekskill Beacon Poughkeepsie Rhinecliff Hudson Albany Syracuse Buffalo Cleveland Toledo Elkhart Chicago'), 1: -1},
 'paris': {1: ('1947-06-09', 'ParisSL Rouen LeHavre')},
}
# the Palestine Railways' line that nobody has mapped: Kantara East (over the canal by ferry) to where the old line in the Sinai is mapped, and
# El Arish - Rafah - Gaza - Deir Suneid, read off the Survey of Palestine's 1:20,000 sheets (from Rafah on; before it by Sheikh Zuweid, straight)
EXTRA = [[(32.309, 30.855), (32.322, 30.8555), (32.345, 30.863), (32.40, 30.8855), (32.49073, 30.918405)],
 [(34.049826, 31.16819), (34.078, 31.184), (34.108, 31.203), (34.145, 31.2265), (34.176, 31.2435), (34.200, 31.2550), (34.215, 31.2605), (34.231, 31.2625), (34.242, 31.2660), (34.2515, 31.2740), (34.2565, 31.2805), (34.2592, 31.2895), (34.2606, 31.2968), (34.2648, 31.3030), (34.2735, 31.3090), (34.2790, 31.3155),
  (34.2820, 31.3210), (34.2885, 31.3295), (34.2950, 31.3360), (34.3030, 31.3435), (34.3110, 31.3515), (34.3180, 31.3590), (34.3260, 31.3665), (34.3370, 31.3780), (34.3445, 31.3890), (34.3520, 31.4000), (34.3580, 31.4070), (34.3665, 31.4165), (34.3800, 31.4300), (34.4000, 31.4465), (34.4200, 31.4655), (34.4400, 31.4790),
  (34.4530, 31.4925), (34.4620, 31.4995), (34.4665, 31.5045), (34.4750, 31.5110), (34.4890, 31.5190), (34.5000, 31.5245), (34.5080, 31.5260), (34.5150, 31.5320), (34.5250, 31.5370), (34.5370, 31.5385), (34.5395, 31.5430), (34.5415, 31.5500), (34.5460, 31.5610), (34.5510, 31.5710), (34.5560, 31.5810), (34.5635, 31.5905), (34.5690, 31.6000), (34.5740, 31.6105), (34.5785, 31.6200)]]
# legs that are another's line turned round, or lines joined: a way back is drawn on the very same line
WAY = {'rr1930': {37: [(34, -1), (33, -1)], 48: [(33, 1), (34, 1), (35, 1)], 49: [(35, -1), (34, -1), (33, -1)], 10: [(9, -1), (8, -1, None, (35.5415, 32.7902))], 11: [(8, -1, (35.5415, 32.7902))], 15: [(14, -1), (13, -1), (12, -1)], 20: [(19, -1, (34.752, 32.054))],
    270: [(27, 1, (31.2469, 30.0626))], 271: [(27, 1, None, (31.2469, 30.0626))]}}      # (270, 271: to Cairo, and from there on; film.ALSO)
def load(clip, k):
    p = f'{OUT}/{clip}.{k}.json'; return np.array(json.load(open(p)), float) if os.path.exists(p) else None
def way(clip, k):
    w = WAY.get(clip, {}).get(k)
    if not w:
        v = R.get(clip, {}).get(k); w = [(-v - 1, -1)] if isinstance(v, int) else [(k, 1)]
    o = []
    for j, d, *cut in w:
        P = load(clip, j)
        if P is None: return None
        for c, side in zip(cut, (0, 1)):                                   # (only as far as a place on it, or only from there)
            if c: i = int(np.argmin(rail.km(P, np.array(c)))); P = P[i:] if side else P[:i + 1]
        o.append(P[::d])
    return np.concatenate(o)
if __name__ == '__main__':
    for a in sys.argv[1:]:
        clip, _, only = a.partition(':'); only = only.split(',') if only else None; o = {}
        for k, v in R[clip].items():
            if isinstance(v, int) or (only and str(k) not in only): continue
            day, st = v; Q = st.split(); X = np.array([S[q] for q in Q]); box = (X[:, 0].min() - 2, X[:, 1].min() - 1.5, X[:, 0].max() + 2, X[:, 1].max() + 1.5); g = rail.Rail(D, day, box, extra=EXTRA if box[0] < 33 < box[2] and box[1] < 31 < box[3] else ()); P, i = g.ride([S[q] for q in Q])
            print(clip, k, Q[0], '>', Q[-1], day, i if P is None else f"{i['km']} km (straight {i['straight']}), jumps {[(a, tuple(map(float, b))) for a, b in i['jumps']]}, longest piece {i['longest']}, off {[(q, w) for q, w in zip(Q, i['off']) if w > .8]}", flush=True)
            if P is not None: json.dump(np.round(P, 5).tolist(), open(f'{OUT}/{clip}.{k}.json', 'w'))
