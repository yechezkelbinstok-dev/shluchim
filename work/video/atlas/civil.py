# The Russian Civil War, November 1917 to March 1921 (the owner, note 22): who holds what on any day, drawn over Russia's land. No ready day-by-day map of it was found (Dec 21, 23),
# so it is built from the days its towns changed hands: each campaign has its towns and dates and the farthest it came; between the towns the days run on smoothly, and the front is their level line.
#   python3 civil.py            -> $S/atlas/fronts/civil.npz, a check of every town against its dates, and pictures in $S/names/civil_*.jpg
import sys, os, json, math, pickle, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atlas as at, prep_common as pc, countries as co
from fronts import day, smin, smax
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
ST = 4.0; BOX = (12.5, 42.4, 55.5, 60.6)                                # km a cell; west, south, east, north
T_ = '''Riga 24.11 56.95|Mitau 23.72 56.65|Libau 21.01 56.51|Windau 21.57 57.39|Tuckum 23.16 56.97|Goldingen 21.97 56.97|Wenden 25.27 57.31|Wolmar 25.42 57.54|Walk 26.05 57.78|Dvinsk 26.53 55.88|Jakobstadt 25.86 56.5|Rezhitsa 27.33 56.51|Reval 24.75 59.44|Narva 28.19 59.38|Dorpat 26.72 58.38|Pernau 24.5 58.38|Rakvere 26.35 59.35|Tapa 25.96 59.26|Voru 27.0 57.83
Pskov 28.33 57.82|Ostrov 28.35 57.34|Gdov 27.83 58.74|Polotsk 28.78 55.49|Vitebsk 30.2 55.19|Lepel 28.69 54.88|Orsha 30.42 54.51|Mogilev 30.34 53.9|Rogachev 30.05 53.08|Bobruisk 29.22 53.14|Gomel 31.0 52.44|Rechitsa 30.39 52.36|Mozyr 29.25 52.05|Minsk 27.56 53.9|Borisov 28.5 54.23|Slutsk 27.55 53.03|Molodechno 26.85 54.31|Lida 25.3 53.89|Vilna 25.28 54.69|Kovno 23.9 54.9|Shavli 23.31 55.93|Ponevezh 24.36 55.73|Telshi 22.25 55.98|Vilkomir 24.75 55.25|Utena 25.6 55.5|Zarasai 26.25 55.73|Grodno 23.83 53.68|Baranovichi 26.02 53.13|Slonim 25.32 53.09|Volkovysk 24.45 53.16|Pinsk 26.1 52.12|Brest 23.7 52.1|Bialystok 23.15 53.13|Luninets 26.8 52.25
Warsaw 21.01 52.23|Lublin 22.57 51.25|Cracow 19.94 50.06|Lodz 19.46 51.76|Posen 16.92 52.41|Bromberg 18.0 53.12|Thorn 18.6 53.01|Lvov 24.03 49.84|Przemysl 22.77 49.78|Tarnopol 25.59 49.55|Stanislau 24.71 48.92|Stryj 23.85 49.26|Chortkov 25.8 49.02|Siedlce 22.29 52.17|Lomza 22.07 53.18|Mlawa 20.38 53.11|Suwalki 22.93 54.1|Kovel 24.71 51.22|Vladimir 24.32 50.85|Lutsk 25.33 50.75|Rovno 26.25 50.62|Dubno 25.75 50.42|Sarny 26.6 51.34|Zvyahel 27.62 50.59|Korosten 28.64 50.95|Ovruch 28.8 51.32
Kiev 30.52 50.45|Zhitomir 28.66 50.25|Berdichev 28.6 49.9|Fastov 29.92 50.08|BelayaTserkov 30.12 49.8|Vinnitsa 28.47 49.23|Zhmerinka 28.11 49.04|Proskurov 26.99 49.42|Kamenets 26.58 48.68|MogilevP 27.8 48.45|Uman 30.22 48.75|Odessa 30.73 46.48|Tiraspol 29.64 46.84|Nikolaev 31.99 46.97|Kherson 32.62 46.64|Elisavetgrad 32.27 48.51|Cherkassy 32.06 49.44|Kremenchug 33.42 49.07|Poltava 34.55 49.59|Chernigov 31.29 51.5|Nezhin 31.89 51.05|Konotop 33.2 51.24|NovgorodS 33.27 52.0|Sumy 34.8 50.91|Yekaterinoslav 35.05 48.46|Aleksandrovsk 35.14 47.84|Melitopol 35.37 46.85|Berdyansk 36.79 46.76|Mariupol 37.55 47.1|Perekop 33.69 46.16|Simferopol 34.1 44.95|Sevastopol 33.52 44.62|Feodosia 35.38 45.03|Kerch 36.47 45.36
Kharkov 36.23 49.99|Belgorod 36.59 50.6|Kupyansk 37.61 49.71|Slavyansk 37.61 48.85|Bakhmut 38.0 48.59|Lugansk 39.31 48.57|Starobelsk 38.92 49.28|Valuiki 38.1 50.21|Kursk 36.19 51.73|Sudzha 35.27 51.19|Oskol 37.84 51.3|Orel 36.07 52.97|Mtsensk 36.57 53.28|Livny 37.6 52.43|Voronezh 39.2 51.67|Liski 39.5 50.98|Pavlovsk 40.1 50.46|Boguchar 40.55 49.93|Dmitrovsk 35.15 52.5
Rostov 39.72 47.23|Bataisk 39.74 47.1|Taganrog 38.9 47.24|Novocherkassk 40.09 47.42|Shakhty 40.21 47.71|Kamensk 40.27 48.32|Millerovo 40.4 48.92|Konstantinovsk 41.1 47.58|Morozovsk 41.83 48.36|Veshenskaya 41.72 49.63|UstMedv 42.73 49.59|Uryupinsk 42.0 50.79|Novokhopersk 41.62 51.1|Mikhailovka 43.24 50.07|Kalach 43.53 48.69|Kotelnikovo 43.14 47.63|Velikoknyazh 41.73 46.7|Tsaritsyn 44.52 48.71|Kamyshin 45.4 50.08|Balashov 43.17 51.55
Yekaterinodar 38.98 45.04|Yeisk 38.27 46.71|Tikhoretsk 40.13 45.86|Torgovaya 41.38 46.47|Stavropol 41.97 45.05|Armavir 41.13 45.0|Novorossiysk 37.77 44.72|Maikop 40.1 44.61|Pyatigorsk 43.06 44.05|Vladikavkaz 44.68 43.02|Grozny 45.7 43.32|Kizlyar 46.72 43.85|Petrovsk 47.5 42.98|SvKrest 44.15 44.8|Elista 44.27 46.31
Samara 50.15 53.2|Syzran 48.45 53.16|Simbirsk 48.4 54.32|Kazan 49.12 55.79|Volsk 47.38 52.05|Khvalynsk 48.1 52.5|Uralsk 51.37 51.23|Buguruslan 52.44 53.65|Bugulma 52.8 54.54|Buzuluk 52.25 52.78|Ufa 55.96 54.73|Pugachev 48.8 52.0
Kishinev 28.86 47.01|Beltsy 27.92 47.76|Bendery 29.48 46.83|Akkerman 30.34 46.19|Izmail 28.84 45.35|Khotin 26.49 48.51|Soroki 28.29 48.15|Yedintsy 27.3 48.17|Radzymin 21.18 52.42|Moscow 37.62 55.75|Smolensk 32.05 54.78|Tula 37.62 54.2|Bryansk 34.36 53.25|Saratov 46.03 51.53|Petrograd 30.32 59.94|Astrakhan 48.03 46.35
Tver 35.92 56.86|Novgorod 31.27 58.52|Yaroslavl 39.87 57.63|Vologda 39.89 59.22|Nizhny 44.0 56.33|Ryazan 39.74 54.63|Kaluga 36.26 54.51|Tambov 41.45 52.72|Penza 45.0 53.2'''
TOWN = {q.split()[0]: tuple(map(float, q.split()[1:])) for l in T_.split('\n') for q in l.split('|')}
P = lambda s: [tuple(map(float, q.split(','))) for q in s.split()]
WEST = '12.6,60.5 12.6,48.6'                                             # (far past the border on the west: there the country's own real border is the edge)
# the German and Austrian line of the armistice of December 1917, north to south
LINE17 = P('24.3,57.35 24.95,57.1 25.25,56.8 25.9,56.55 26.3,56.0 26.38,55.6 26.85,55.1 26.75,54.8 26.4,54.45 26.25,53.7 26.3,53.1 26.25,52.6 26.4,52.1 25.9,51.7 25.2,51.35 25.0,50.9 24.98,50.5 25.3,50.1 25.65,49.8 26.1,49.45 26.2,48.95 26.4,48.55')
GMAX = P('22.0,60.4 28.0,60.0 28.35,59.35 28.1,58.9 27.9,58.4 28.4,58.0 28.8,57.85 28.65,57.2 28.2,56.6 28.3,56.1 29.05,55.6 29.9,54.95 30.52,54.55 30.5,53.9 30.6,53.3 31.1,52.75 31.5,52.3 32.3,52.15 33.4,52.2 34.0,51.75 34.7,51.5 35.4,51.25 36.0,50.95 36.8,50.78 37.6,50.45 38.3,50.35 39.1,50.0 39.9,49.6 40.65,49.15 40.6,48.4 40.1,47.85 39.95,47.45 39.95,47.0 39.2,46.75 38.4,46.55 37.2,46.0 36.75,45.6 36.9,44.7 34.0,43.8 31.0,44.6 29.6,44.9 28.0,45.3 27.0,47.0 20.0,47.6') + P('20.0,60.4')
AUST = P('23.9,50.75 25.8,50.45 27.7,49.98 29.3,49.05 30.8,48.65 31.8,49.0 33.3,48.95 34.8,49.02 36.5,48.92 38.35,48.95 38.65,48.3 38.3,47.4 38.1,46.6 36.9,46.4 35.9,47.1 34.6,47.35 33.6,46.95 32.9,46.3 31.0,45.4 28.0,45.2 26.4,47.6 23.9,48.4')
BESS = P('26.0,49.2 27.6,48.8 28.9,48.3 29.6,47.7 30.0,47.0 30.4,46.6 31.0,46.3 31.0,45.2 30.0,43.0 20.0,43.0 20.0,48.6 25.0,48.6')
DON = P('39.9,47.0 39.9,47.25 40.0,47.6 40.2,48.2 40.45,48.6 40.35,49.1 40.2,49.6 40.75,50.15 41.3,50.8 41.75,51.1 42.4,51.15 43.0,50.85 43.5,50.3 43.65,49.5 43.85,48.85 44.0,48.2 44.0,47.6 43.5,47.1 42.6,46.6 41.6,46.45 40.8,46.75')
DON17 = P('38.35,47.0 38.4,47.5 39.0,47.9 39.6,48.5 40.0,49.1 40.9,49.2 41.8,48.7 42.3,48.1 42.2,47.5 41.4,47.1 40.4,46.8 39.7,46.8'); DON17X = P('37.4,46.4 37.4,48.0 38.6,49.4 40.5,50.2 42.8,49.5 43.6,48.0 43.0,46.6 41.0,46.0 39.0,46.2')
KUBAN = P('38.0,46.95 39.1,47.02 39.9,47.12 41.0,47.0 42.0,46.75 43.2,46.8 44.6,46.6 45.6,45.9 46.7,45.2 47.6,44.6 48.3,43.2 48.3,42.2 43.0,42.2 39.0,43.0 36.4,44.6 36.4,45.4 37.4,46.2')
ROSTOV = P('38.15,46.8 38.2,47.7 38.75,48.55 39.3,49.35 39.9,49.65 41.2,49.4 41.2,47.3 40.1,46.8')
CRIMEA = P('32.0,46.05 33.3,46.25 34.2,46.35 35.1,46.2 35.9,45.7 37.2,45.8 37.2,44.6 34.0,43.7 31.8,44.8')
COAST = P('29.3,46.1 29.55,46.95 30.6,47.15 31.95,47.3 33.0,47.0 33.6,46.4 33.3,45.9 31.5,45.6 30.4,45.4')
UKR = P('24.6,51.95 26.2,51.9 27.5,51.8 29.2,52.35 30.2,51.9 31.4,52.2 32.3,52.15 33.4,52.2 34.0,51.75 34.7,51.5 35.4,51.25 36.0,50.95 36.8,50.78 37.6,50.45 38.3,50.35 39.1,50.0 39.4,49.5 38.8,48.6 38.25,47.7 38.2,46.6 37.4,46.1 36.0,45.7 35.2,46.0 34.2,45.95 33.4,46.1 32.8,46.7 31.95,47.2 30.6,47.05 29.3,46.7 28.4,47.4 27.4,48.0 26.4,48.0 25.0,47.6 23.0,48.5 22.75,49.2 22.95,49.75 23.3,50.15 23.9,50.5 24.2,51.0 24.1,51.6')
POL18 = P('12.6,55.0 12.6,48.6 21.9,48.8 22.6,49.2 22.95,49.75 23.4,50.2 23.8,50.7 23.65,51.3 23.55,51.9 23.0,52.3 22.5,52.65 22.6,53.1 22.3,53.4 21.0,53.7 18.5,53.0 17.6,51.9 17.4,50.8 17.0,55.0')
LVOV = P('22.3,49.2 23.2,49.45 24.0,49.62 24.35,49.85 24.1,50.12 23.4,50.4 22.6,50.6')
POSEN = P('12.6,54.0 16.5,53.05 17.4,53.05 18.3,52.95 19.0,52.7 19.0,51.2 17.6,51.0 12.6,50.8')
CORR = P('12.6,55.2 19.2,55.2 19.4,54.3 20.8,53.9 20.8,52.5 12.6,52.2')
REDW = P('25.55,60.4 25.6,59.3 25.75,58.85 25.95,58.5 25.4,58.2 24.7,58.05 24.0,57.95 23.0,57.9 21.2,57.8 21.75,57.0 21.95,56.55 21.9,56.2 22.1,55.85 23.0,55.7 23.9,55.5 24.5,55.25 24.55,54.85 24.3,54.5 24.35,54.1 24.55,53.7 24.75,53.2 24.8,52.7 25.1,52.25 25.4,51.8 27.0,51.5 30.0,51.4 34.0,52.0 34.0,60.4')
REDS = P('24.9,51.9 25.9,51.0 25.9,50.2 26.1,49.5 26.25,48.2 27.4,48.0 28.4,47.5 28.8,47.0 28.9,46.2 30.0,45.4 32.8,44.2 34.6,44.2 35.55,44.9 35.6,45.4 36.2,45.9 37.4,46.3 37.85,46.85 38.05,47.6 38.45,48.2 39.4,48.35 40.4,48.15 41.0,47.7 41.6,47.35 42.3,47.0 43.3,46.65 44.6,46.6 45.8,46.4 46.5,48.5 46.0,51.8 40.0,53.6 33.0,53.4 28.0,53.0')
WMAX = P('28.8,46.2 28.5,47.4 28.3,48.1 28.3,48.9 28.9,49.5 29.75,49.95 29.8,50.6 30.7,51.15 31.1,51.65 32.1,51.9 33.2,52.2 34.0,52.4 34.9,52.65 35.45,53.0 36.0,53.2 36.65,53.35 37.3,53.0 37.8,52.6 38.4,52.25 39.0,51.95 39.55,51.8 39.7,51.2 40.4,50.75 41.1,51.0 41.7,51.2 42.4,51.0 43.3,50.6 44.2,50.0 44.9,49.2 45.1,48.5 45.6,47.7 46.1,46.7 46.8,45.9 47.6,45.0 48.3,43.2 48.3,42.2 43.0,42.2 39.0,43.0 34.0,43.7 31.5,44.7 30.0,45.4')
REDC = P('28.6,45.3 31.6,45.7 32.6,46.08 33.7,46.16 34.7,46.12 35.3,46.35 36.8,46.5 38.2,46.9 39.2,47.08 39.85,47.14 40.5,47.2 41.1,47.05 42.0,46.7 43.2,46.35 44.5,46.0 46.0,45.4 47.6,45.0 49.0,46.5 47.0,52.0 40.0,54.0 34.0,54.0 28.0,53.0 25.9,51.0 26.1,48.4 27.4,48.0 28.4,47.4')
SOUTH = P('37.4,46.4 38.4,46.95 39.2,47.3 41.0,47.4 43.5,46.9 47.0,46.2 49.5,46.0 49.0,41.5 38.0,41.5 35.9,44.6 36.6,45.7')
POL19 = P('12.6,55.2 12.6,48.0 24.5,47.9 26.6,48.0 27.9,48.0 28.15,48.4 27.95,49.0 27.75,49.4 27.95,49.85 27.85,50.5 27.95,50.95 28.6,51.35 29.3,51.8 29.45,52.3 29.55,52.75 29.35,53.2 28.95,53.65 28.65,54.25 28.95,54.65 29.15,55.1 28.6,55.42 27.7,55.75 26.6,55.88 26.0,55.6 25.6,55.2 25.0,55.0 24.6,54.7 24.0,54.3 22.9,54.45 22.0,54.5')
EST = P('20.5,60.4 28.4,60.0 28.6,59.0 27.9,58.0 27.9,57.3 24.0,57.5 20.5,57.8')
LATW = P('20.0,58.0 21.4,57.7 21.8,57.0 22.0,56.55 21.95,56.0 20.0,55.8')
LAT = P('20.0,58.2 28.6,58.0 28.7,55.4 20.0,55.4')
LITW = P('20.5,56.6 22.2,56.4 22.2,55.85 23.0,55.65 23.9,55.45 24.55,55.2 24.6,54.85 24.35,54.5 24.4,53.7 20.5,53.8')
LIT = P('20.5,56.8 27.2,56.6 27.2,53.7 20.5,53.6')
KOMUCH = P('50.0,56.6 49.0,56.05 48.65,55.7 48.4,55.1 47.95,54.5 47.8,53.8 47.6,53.0 47.1,52.4 47.1,51.9 47.7,51.6 48.6,51.5 49.6,50.9 49.6,49.6 49.4,48.2 50.4,47.0 55.5,46.6 55.5,57.0')
KOLCHAK = P('50.6,56.8 50.4,55.4 50.9,54.6 51.4,53.8 52.0,53.0 53.0,52.2 55.5,51.8 55.5,57.0')
KIEV20 = P('12.6,55.2 12.6,48.0 24.5,47.9 27.8,48.2 28.9,48.2 29.4,48.7 29.7,49.2 30.3,49.55 30.8,49.95 30.95,50.4 30.8,50.8 30.6,51.4 30.2,52.0 29.7,52.6 29.35,53.2 28.95,53.65 28.65,54.25 28.95,54.65 29.15,55.1 28.6,55.42 27.7,55.75 26.6,55.88 25.0,55.0 24.0,54.3 22.0,54.5')
RED20 = P('22.4,54.7 22.3,53.75 21.0,53.65 19.95,53.35 19.5,52.95 19.75,52.55 20.6,52.5 20.98,52.36 21.4,52.08 21.9,51.95 22.5,51.65 23.2,51.2 23.75,50.75 24.05,50.35 24.3,50.0 24.25,49.6 24.3,49.25 25.0,48.95 25.5,48.6 26.4,48.2 28.0,47.9 32.0,48.5 32.0,56.0 26.0,56.4')
WRAN = P('32.0,46.3 32.65,46.6 33.35,46.73 33.62,46.97 33.9,47.33 34.4,47.54 34.9,47.52 35.15,47.85 35.7,48.15 36.5,47.95 37.1,47.6 37.6,47.2 37.5,46.6 36.0,46.0 37.2,45.8 37.2,44.6 34.0,43.7 31.8,44.8')
TAUR = P('31.5,46.6 33.5,48.4 36.0,48.8 38.4,48.0 38.4,46.4 37.6,45.4 37.4,44.4 34.0,43.5 31.4,44.6')
G1 = 'Dvinsk 02-18|Minsk 02-21|Polotsk 02-25|Walk 02-22|Dorpat 02-24|Pskov 02-24|Reval 02-25|Pernau 02-24|Narva 03-04|Borisov 02-25|Orsha 03-03|Mogilev 03-05|Rogachev 02-28|Rechitsa 02-28|Mozyr 02-24|Zvyahel 02-21|Korosten 02-22|Rezhitsa 02-21|Wolmar 02-22|Gomel 03-01|Lutsk 02-18|Rovno 02-20|Zhitomir 02-24|Berdichev 02-26|Kiev 03-01|Vinnitsa 03-01|Proskurov 02-25|Kamenets 02-27|Odessa 03-13|Nikolaev 03-17|Kherson 04-05|Chernigov 03-12|Konotop 03-16|Poltava 03-29|Kremenchug 03-26|Cherkassy 03-18|Elisavetgrad 03-22|Yekaterinoslav 04-05|Kharkov 04-08|Sumy 04-06|Belgorod 04-10|Aleksandrovsk 04-16|Melitopol 04-19|Perekop 04-19|Simferopol 04-22|Sevastopol 05-01|Feodosia 04-30|Kerch 05-02|Slavyansk 04-23|Bakhmut 04-24|Lugansk 04-28|Mariupol 04-29|Kupyansk 04-15|Valuiki 04-20|Taganrog 05-01|Millerovo 05-04|Rostov 05-08'
# (who takes it, the farthest it came, year of the dates, towns and days, more: from whom, or every place at once on a day)
HELD = ('Germany', 'Ukraine')                                              # (Germany: the two armies, Germany's and Austria's, as one land they held between them; the owner, notes 216, 217: few sides, for someone who knows nothing of it)
# (what was taken behind the lines is shown a few days off its true day, as the front comes up to it, so that no land pops up alone in the middle of the map: Petliura's rising at Belaya Tserkov, Poltava and Kharkov, November 1918, which goes here from the west to the east as one line and has Kiev on its own day, 14 December, and Budyonny's ride to Zhitomir, June 1920)
# (they came by land all along the Black Sea, Kosch's corps from Romania by Odessa, Nikolaev, Kherson and Aleshki to Perekop: the coast goes with the towns behind it, never before them; the owner, note 215)
SEA = [((30.6, 45.9), '1918-03-14'), ((31.5, 46.3), '1918-03-20'), ((32.0, 46.1), '1918-04-06'), ((32.9, 45.8), '1918-04-14'), ((33.6, 45.9), '1918-04-19'), ((35.0, 46.0), '1918-04-21'), ((36.6, 46.5), '1918-04-28'), ((37.6, 46.7), '1918-04-30'), ((38.6, 46.8), '1918-05-04'), ((32.3, 45.2), '1918-04-24'), ((33.4, 44.3), '1918-05-02'), ((35.5, 44.6), '1918-05-03')]
UKR17 = P('26.1,51.9 27.5,51.8 29.2,52.35 30.2,51.9 31.4,52.2 32.3,52.15 33.4,52.2 34.0,51.75 34.7,51.5 35.4,51.25 36.0,50.95 36.8,50.78 37.6,50.45 38.3,50.35 39.1,50.0 39.4,49.5 38.8,48.6 38.25,47.7 38.2,46.6 37.4,46.1 36.0,45.7 35.2,46.0 34.2,45.95 33.4,46.0 32.2,46.0 31.0,46.2 30.2,46.0 29.6,46.7 29.1,47.6 28.3,48.15 27.4,48.45 26.5,48.5 26.2,49.0 26.2,49.6 25.9,50.2 25.6,50.4 25.5,51.0 25.7,51.6')
REDU = P('34.4,52.6 31.0,52.4 29.6,51.6 29.0,50.6 28.8,49.4 28.4,48.4 28.6,47.4 29.6,46.0 32.0,45.6 36.0,45.4 38.8,46.4 40.4,48.6 39.8,50.6 36.8,51.4')
CAMP = [
 dict(who='Germany', area=P('23.0,57.6 24.3,57.35 24.95,57.1 25.25,56.8 25.9,56.55 26.0,56.2 25.0,56.0 23.0,56.4'), y=1917, at='Mitau 08-28|Riga 09-03|Jakobstadt 09-21|Wenden 09-12'),
 dict(who='Red', area=P('25.2,51.35 25.0,50.9 24.98,50.5 25.3,50.1 25.65,49.8 26.8,49.7 26.8,51.6 25.9,51.7'), on='1916-06-20'),
 dict(who='Ukraine', area=UKR17, y=1917, frm=(), at='Kiev 11-20|Zhitomir 11-22|Berdichev 11-22|Fastov 11-21|Chernigov 11-24|Nezhin 11-23|Vinnitsa 11-24|Poltava 11-26|Kremenchug 11-26|Cherkassy 11-23|Uman 11-24|Proskurov 11-26|Rovno 11-27|Kamenets 11-27|Sumy 11-28|Kharkov 11-29|Yekaterinoslav 11-29|Aleksandrovsk 11-30|Elisavetgrad 11-26|Odessa 11-29|Nikolaev 11-29|Kherson 11-30|Lugansk 12-03|Bakhmut 12-02|Mariupol 12-03|Melitopol 12-02'),
 dict(who='Red', area=REDU, y=1917, frm=('Ukraine',), at='Kharkov 12-23|Belgorod 12-19|Kupyansk 12-26|Lugansk +01-08|Slavyansk +01-03|Bakhmut +01-06|Mariupol +01-09|Yekaterinoslav +01-11|Aleksandrovsk +01-15|Sumy +01-10|Melitopol +01-20|Poltava +01-19|Kremenchug +01-25|Konotop +01-28|Nezhin +01-31|Chernigov +02-01|Elisavetgrad +01-30|Kherson +01-27|Nikolaev +01-29|Odessa +01-31|Cherkassy +02-04|Kiev +02-08|Uman +02-08|Fastov +02-12|BelayaTserkov +02-11|Tiraspol +02-06'),
 # (the first winter: the Don under Kaledin, and Rostov taken from the Reds on 15 December 1917 with the first of the Volunteer Army; the Reds take Taganrog on 10 February and Rostov on the 23rd (Wikipedia, Ice March, Kaledin): so both sides are on the map while the caption tells of them)
 dict(who='White', area=DON17, y=1917, frm=(), at='Novocherkassk 11-08|Shakhty 11-11|Konstantinovsk 11-12|Kamensk 11-18|Millerovo 11-26|Morozovsk 11-24|Rostov 12-15|Bataisk 12-15|Taganrog 12-20'),
 dict(who='Red', area=DON17X, y=1918, frm=('White',), at='Millerovo 01-24|Kamensk 01-30|Taganrog 02-10|Shakhty 02-16|Rostov 02-23|Bataisk 02-25|Novocherkassk 02-25|Morozovsk 02-24|Konstantinovsk 03-02'),
 dict(who='Germany', area=GMAX, y=1918, at=G1, line=(LINE17, '1918-02-17T12:00'), sea=SEA),
 dict(who='Germany', area=AUST, y=1918, at=G1, line=(LINE17, '1918-02-17T12:00'), sea=SEA),
 dict(who='Romania', area=BESS, y=1918, frm=(), line=(P('26.6,48.2 27.0,47.7 27.6,47.0 28.0,46.4 28.1,45.6 28.6,45.1 26.0,46.5 25.0,45.0 27.0,44.5 22.5,45.0 24.0,44.0 28.3,44.0 26.0,43.8 25.5,47.4'), '1918-01-06'), at='Izmail 01-20|Kishinev 01-26|Beltsy 02-05|Bendery 02-07|Soroki 02-10|Yedintsy 02-20|Akkerman 03-08|Khotin 11-10'),
 dict(who='White', area=DON, y=1918, at='Novocherkassk 05-06|Shakhty 05-09|Konstantinovsk 05-14|Kamensk 05-12|Morozovsk 05-28|Veshenskaya 05-25|Millerovo 05-10|Velikoknyazh 06-28|Kotelnikovo 07-05|UstMedv 07-05|Uryupinsk 07-10|Mikhailovka 07-20|Kalach 08-01', frm=()),
 dict(who='White', area=KUBAN, y=1918, at='Torgovaya 06-25|Velikoknyazh 06-28|Tikhoretsk 07-14|Stavropol 07-21|Yeisk 08-05|Yekaterinodar 08-16|Novorossiysk 08-26|Maikop 09-20|Armavir 09-19|Elista 12-20|SvKrest +01-05|Pyatigorsk +01-20|Grozny +02-05|Vladikavkaz +02-10|Kizlyar +02-06|Petrovsk +02-20'),
 dict(who='White', area=KOMUCH, y=1918, at='Samara 06-08|Syzran 06-14|Simbirsk 07-22|Kazan 08-07|Khvalynsk 07-08|Volsk 07-10|Uralsk 06-01|Buzuluk 06-10|Pugachev 07-20|Ufa 07-05|Bugulma 07-12|Buguruslan 06-26'),
 dict(who='Red', area=P('46.0,57.2 55.5,57.2 55.5,46.4 46.0,46.4'), y=1918, at='Kazan 09-10|Simbirsk 09-12|Volsk 09-12|Khvalynsk 09-17|Syzran 10-03|Samara 10-07|Bugulma 10-16|Buguruslan 10-23|Buzuluk 10-28|Pugachev 10-05|Ufa 12-31|Uralsk +01-24'),
 dict(who='Estonia', area=EST, y=1918, at='Reval 11-14|Pernau 11-18|Rakvere 11-17|Dorpat 11-21|Narva 11-20|Voru 11-24|Walk 11-24', frm=HELD), dict(who='Latvia', area=LATW, y=1918, at='Libau 11-18|Windau 11-24|Goldingen 11-24', frm=HELD), dict(who='Lithuania', area=LITW, y=1918, at='Kovno 11-16|Vilna 11-20|Shavli 11-24|Ponevezh 11-22|Telshi 11-28', frm=HELD),
 dict(who='Ukraine', area=UKR, y=1918, at='Lvov 11-07|Stanislau 11-09|Tarnopol 11-09|Stryj 11-08|Przemysl 11-08|BelayaTserkov 12-06|Kharkov 12-20|Poltava 12-17|Fastov 12-08|Berdichev 11-25|Vinnitsa 11-23|Kamenets 11-16|Zhitomir 11-28|Kiev 12-14|Chernigov 12-17|Rovno 11-23|Kovel 11-28|Cherkassy 12-12|Elisavetgrad 12-12|Yekaterinoslav 12-20|Kherson 12-16|Lugansk 12-24|Slavyansk 12-22|Mozyr 12-08|Mariupol 12-24'),
 dict(who='White', area=ROSTOV, y=1918, at='Rostov 11-28|Taganrog 11-30|Millerovo 11-26|Lugansk 12-08|Kamensk 11-22'),
 dict(who='White', area=CRIMEA, y=1918, at='Kerch 11-20|Simferopol 11-26|Sevastopol 11-30|Perekop 12-08'),
 dict(who='White', area=COAST, y=1918, at='Odessa 12-18|Tiraspol 12-26|Nikolaev 12-28|Kherson 12-31'),
 dict(who='Poland', area=POL18, y=1918, at='Warsaw 11-11|Lodz 11-11|Lublin 11-10|Cracow 11-09|Przemysl 11-12|Siedlce 11-15|Lomza 11-18|Mlawa 11-16'),
 dict(who='Poland', area=LVOV, y=1918, at='Przemysl 11-12|Lvov 11-22'),
 dict(who='Poland', area=POSEN, on='1919-01-05'),
 dict(who='Red', area=REDW, y=1918, at='Pskov 11-25|Narva 11-29|Polotsk 11-21|Orsha 11-20|Mogilev 11-21|Gomel +01-10|Rechitsa +01-08|Mozyr +01-12|Rogachev 11-22|Borisov 12-03|Minsk 12-10|Bobruisk 11-28|Slutsk 12-08|Dvinsk 12-09|Walk 12-18|Rakvere 12-16|Tapa 12-24|Dorpat 12-24|Molodechno 12-16|Rezhitsa 12-03|Jakobstadt 12-17|Wenden 12-23|Voru 12-08|Vilna +01-05|Riga +01-03|Mitau +01-09|Ponevezh +01-09|Shavli +01-15|Tuckum +01-12|Windau +01-30|Goldingen +01-25|Telshi +01-22|Lida +01-08|Baranovichi +01-06|Slonim +01-12|Pinsk +01-24|Utena +01-02|Vilkomir +01-08', frm=('Germany', 'Ukraine', 'Lithuania', 'Latvia', 'Estonia')),
 dict(who='Red', area=REDS, y=1919, at='Belgorod 01-01|Kharkov 01-03|Chernigov 01-12|Sumy 01-06|Poltava 01-19|Yekaterinoslav 01-27|Kupyansk 01-06|Lugansk 01-21|Slavyansk 01-14|Bakhmut 01-26|Konotop 01-18|Nezhin 01-24|Kiev 02-05|Kremenchug 02-01|Cherkassy 02-08|Aleksandrovsk 02-04|Zhitomir 03-02|Berdichev 03-08|Korosten 02-22|Vinnitsa 03-18|Elisavetgrad 02-20|Kherson 03-10|Nikolaev 03-13|Berdyansk 03-15|Melitopol 03-14|Mariupol 03-29|Zhmerinka 03-20|Odessa 04-06|Tiraspol 04-10|Perekop 04-04|Simferopol 04-10|Sevastopol 04-29|Kamenets 04-16|Proskurov 04-06|Sarny 04-06|Rovno 05-04|Uryupinsk 01-20|Novokhopersk 01-06|Veshenskaya 01-28|UstMedv 02-05|Mikhailovka 01-28|Boguchar 01-18|Millerovo 02-14|Kalach 02-12|Morozovsk 03-03|Kamensk 03-08|Kotelnikovo 03-01|Velikoknyazh 04-12', frm=('Germany', 'Ukraine', 'White')),
 dict(who='Estonia', area=EST, y=1919, at='Tapa 01-09|Rakvere 01-12|Dorpat 01-14|Narva 01-18|Walk 02-01|Voru 02-02', frm=HELD),
 dict(who='Lithuania', area=LIT, y=1919, at='Telshi 02-24|Shavli 03-08|Vilkomir 05-03|Ponevezh 05-30|Utena 06-01|Zarasai 08-25', frm=HELD),
 dict(who='Latvia', area=LAT, y=1919, at='Goldingen 02-14|Windau 02-24|Tuckum 03-15|Mitau 03-18|Riga 05-22|Wolmar 05-26|Wenden 05-31|Jakobstadt 06-06|Dvinsk +01-03|Rezhitsa +01-21', frm=HELD),
 dict(who='Poland', area=POL19, y=1919, at='Vladimir 01-24|Kovel 02-04|Brest 02-09|Bialystok 02-19|Volkovysk 02-20|Slonim 03-02|Pinsk 03-05|Grodno 04-28|Lida 04-17|Baranovichi 04-19|Vilna 04-19|Lutsk 05-16|Stryj 05-18|Stanislau 05-27|Tarnopol 06-24|Chortkov 07-12|Dubno 07-20|Rovno 08-10|Sarny 08-06|Molodechno 07-04|Minsk 08-08|Slutsk 08-12|Borisov 09-10|Bobruisk 08-28|Zvyahel 09-01|Lepel 09-20|Suwalki 08-25|Luninets 07-10|Kamenets 11-16|Proskurov 11-22|Ovruch +03-01|Mozyr +03-05|MogilevP +02-15', frm=HELD),
 dict(who='Poland', area=CORR, on='1920-01-25'),
 dict(who='White', area=KOLCHAK, y=1919, at='Ufa 03-14|Bugulma 04-10|Buguruslan 04-15'), dict(who='Red', area=P('46.0,57.2 55.5,57.2 55.5,46.4 46.0,46.4'), y=1919, at='Buguruslan 05-04|Bugulma 05-13|Ufa 06-09'),
 dict(who='White', area=WMAX, y=1919, at='Kerch 04-01|Rostov 04-20|Kamensk 05-26|Lugansk 05-27|Bakhmut 05-26|Mariupol 05-28|Morozovsk 05-24|Velikoknyazh 05-20|Kotelnikovo 06-02|Millerovo 06-02|Veshenskaya 06-07|Boguchar 06-16|Slavyansk 06-03|Kupyansk 06-15|Berdyansk 06-08|Melitopol 06-14|Feodosia 06-19|Perekop 06-26|Simferopol 06-24|Sevastopol 06-24|Kharkov 06-25|Belgorod 06-24|Valuiki 06-28|Yekaterinoslav 06-29|Aleksandrovsk 07-01|Tsaritsyn 06-30|Kalach 06-18|UstMedv 06-22|Uryupinsk 06-28|Mikhailovka 07-01|Novokhopersk 07-10|Pavlovsk 07-04|Poltava 07-30|Kremenchug 08-10|Elisavetgrad 08-11|Cherkassy 08-14|Kherson 08-16|Nikolaev 08-18|Odessa 08-23|BelayaTserkov 08-22|Kiev 08-31|Sumy 09-17|Konotop 09-08|Nezhin 09-10|Sudzha 09-17|Oskol 09-17|Kursk 09-20|Liski 09-24|Voronezh 09-30|Livny 10-03|Dmitrovsk 10-08|Orel 10-13|Mtsensk 10-15|Chernigov 10-12|NovgorodS 10-05|Uman 08-25|Tiraspol 09-05|Zhmerinka 10-20|Vinnitsa 10-14'),
 dict(who='Red', area=REDC, y=1919, at='Mtsensk 10-18|Orel 10-20|Voronezh 10-24|Livny 11-04|Dmitrovsk 11-04|Chernigov 11-07|Oskol 11-18|Kursk 11-18|Liski 11-16|Pavlovsk 11-26|Novokhopersk 11-06|Uryupinsk 11-18|NovgorodS 11-10|Sudzha 11-24|Sumy 11-29|Konotop 11-24|Nezhin 11-30|Belgorod 12-07|Valuiki 12-09|Boguchar 12-10|Kharkov 12-12|Poltava 12-11|Kupyansk 12-16|Kiev 12-16|BelayaTserkov 12-20|Starobelsk 12-20|Millerovo 12-22|Veshenskaya 12-14|UstMedv 12-14|Mikhailovka 11-30|Kremenchug 12-22|Slavyansk 12-26|Bakhmut 12-28|Lugansk 12-25|Yekaterinoslav 12-30|Kamensk 12-29|Kalach 12-27|Tsaritsyn +01-03|Cherkassy +01-01|Mariupol +01-04|Taganrog +01-06|Novocherkassk +01-07|Rostov +01-09|Konstantinovsk +01-07|Kotelnikovo +01-10|Melitopol +01-10|Berdyansk +01-07|Aleksandrovsk +01-05|Vinnitsa +01-08|Uman +01-14|Elisavetgrad +01-24|Nikolaev +01-31|Kherson +02-02|Odessa +02-07|Tiraspol +02-12|Zhmerinka +01-10|Velikoknyazh +02-12|Elista +02-15', frm=('White', 'Ukraine')),
 dict(who='Red', area=SOUTH, y=1920, at='Bataisk 03-01|Torgovaya 02-20|Stavropol 02-29|Tikhoretsk 03-09|Yeisk 03-10|Yekaterinodar 03-17|Armavir 03-14|Maikop 03-22|SvKrest 03-10|Pyatigorsk 03-16|Vladikavkaz 03-24|Grozny 03-18|Novorossiysk 03-27|Kizlyar 03-20|Petrovsk 03-30|Elista 02-15|Velikoknyazh 02-12'),
 dict(who='Poland', area=KIEV20, y=1920, at='Zvyahel 04-24|Zhitomir 04-26|Korosten 04-26|Berdichev 04-27|Vinnitsa 04-28|Zhmerinka 04-28|Fastov 05-01|BelayaTserkov 05-04|Kiev 05-07|Ovruch 04-25|MogilevP 04-24|Minsk 04-20|Mozyr 04-20'),
 dict(who='Red', area=RED20, y=1920, frm=('Poland',), at='Cherkassy 06-02|BelayaTserkov 06-06|Fastov 06-08|Berdichev 06-09|Zhitomir 06-10|Kiev 06-12|Korosten 06-15|Vinnitsa 06-17|Zhmerinka 06-20|Zvyahel 06-27|Ovruch 06-20|Mozyr 06-29|Rovno 07-04|Proskurov 07-09|Borisov 07-08|Bobruisk 07-10|Minsk 07-11|Lepel 07-05|Molodechno 07-12|Slutsk 07-13|Kamenets 07-12|Vilna 07-14|Lida 07-17|Baranovichi 07-18|Grodno 07-20|Slonim 07-21|Pinsk 07-24|Volkovysk 07-24|Sarny 07-12|Dubno 07-18|Lutsk 07-24|Tarnopol 07-26|Bialystok 07-28|Lomza 08-02|Brest 08-01|Kovel 08-04|Chortkov 07-30|Vladimir 08-08|Siedlce 08-10|Mlawa 08-10|Radzymin 08-14|Suwalki 07-30|Luninets 07-22'),
 dict(who='Poland', area='POL21', y=1920, at='Radzymin 08-15|Siedlce 08-17|Mlawa 08-19|Brest 08-20|Lomza 08-22|Bialystok 08-23|Suwalki 09-02|Vladimir 09-06|Kovel 09-12|Chortkov 09-17|Tarnopol 09-18|Lutsk 09-16|Dubno 09-18|Rovno 09-18|Volkovysk 09-24|Grodno 09-26|Pinsk 09-26|Lida 09-29|Slonim 09-27|Baranovichi 09-30|Sarny 09-26|Luninets 09-30|Vilna 10-09|Molodechno 10-13'),
 # (autumn 1920: Lithuania and Latvia stand on their own borders as the Poles come up to them, so that there is one line between them, not two)
 dict(who='Lithuania', area=P('20.5,56.7 27.2,56.7 27.2,53.6 20.5,53.6'), y=1920, at='Shavli 09-01|Ponevezh 09-05|Zarasai 09-14|Utena 09-12|Vilkomir 09-14|Kovno 09-14|Suwalki 09-24|Grodno 10-01|Lida 10-05|Vilna 10-06', frm=('Germany',)),
 dict(who='Latvia', area=P('20.5,58.3 28.9,58.3 28.9,55.4 20.5,55.4'), y=1920, at='Riga 08-20|Jakobstadt 08-28|Rezhitsa 09-01|Dvinsk 09-12|Polotsk 10-08|Molodechno 10-20', frm=('Germany',)),
 dict(who='White', area=WRAN, y=1920, at='Perekop 06-07|Melitopol 06-12|Berdyansk 07-02|Aleksandrovsk 09-19|Mariupol 09-28|Simferopol 05-01|Kerch 05-01', frm=()),
 dict(who='Red', area=TAUR, y=1920, at='Mariupol 10-08|Aleksandrovsk 10-24|Berdyansk 10-20|Melitopol 10-30|Perekop 11-09|Simferopol 11-13|Feodosia 11-14|Sevastopol 11-15|Kerch 11-16'),
]
# The day the Reds had each place of Russia's, November 1917 to March 1918 (the owner, note 214: the red spreads from Petrograd and Moscow, town by town): Petrograd 7 November, Moscow 15 November, Mogilev (the army's headquarters) 3 December, Kharkov, Yekaterinoslav, Poltava, Odessa, Kiev as the
# Ukraine lost them; Sevastopol 29 December, Simferopol 26 January, Astrakhan 7 February, Yekaterinodar 14 March (ru.wikipedia, "Установление советской власти в России"). Places far off that went over in the first days by themselves (Kazan, Samara, Saratov, Minsk) go as the red comes to them, some days late: else it
# came up in ten spots at once. Before that the land is Russia's, in its old colour.
OLD = dict(who='Old', y=1917, at='Petrograd 11-07|Novgorod 11-10|Pskov 11-13|Narva 11-10|Reval 11-13|Dorpat 11-14|Pernau 11-16|Tver 11-13|Moscow 11-13|Yaroslavl 11-16|Vologda 11-18|Nizhny 11-18|Ryazan 11-17|Kaluga 11-17|Smolensk 11-18|Tula 11-18|Vitebsk 11-18|Polotsk 11-19|Dvinsk 11-20|Walk 11-18|Minsk 11-24|Mogilev 11-24|Orel 11-24|Bryansk 11-22|Gomel 11-27|Bobruisk 11-26|Tambov 11-26|Penza 11-28|Kazan 11-27|Simbirsk 11-30|Samara 12-03|Saratov 12-03|Voronezh 11-28|Kursk 11-28|Belgorod 12-06|Sumy 12-08|Kharkov 12-12|Konotop 12-10|Chernigov 12-10|Tsaritsyn 12-08|Uralsk 12-30|Ufa 12-10|Kiev 12-20|Zhitomir 12-24|Poltava 12-20|Yekaterinoslav 12-24|Lugansk 12-16|Millerovo 12-14|Novocherkassk 12-20|Rostov 12-24|Odessa 12-28|Kishinev +03-20|Beltsy +03-20|Izmail +03-20|Khotin +03-20|Kamenets +01-30|Rovno +01-20|Sevastopol 12-29|Simferopol +01-26|Kerch +01-20|Perekop +01-14|Novorossiysk 12-20|Astrakhan +02-07|Stavropol +01-14|Velikoknyazh +01-06|Kotelnikovo 12-24|Yekaterinodar +03-14|Tikhoretsk +02-20|Maikop +02-10|Armavir +01-24|Pyatigorsk +03-04|Vladikavkaz +03-08|Grozny +03-08|Kizlyar +03-06|Petrovsk +03-14')
# Posen and the strip to the sea were Germany's until long after 11 November 1918: Posen rose on 27 December 1918, and the line of Trier (16 February 1919) left the Poles what they held, but not Bromberg, Lissa or Rawitsch; those and the strip to the sea went over with the treaty, 10 January 1920.
TRIER = P('18.75,52.70 18.55,52.83 18.30,52.93 18.12,53.00 17.95,53.02 17.74,53.05 17.49,53.03 17.09,53.01 16.92,52.95 16.56,52.94 16.20,52.88 15.60,52.75 15.40,52.30 15.60,52.10 16.15,51.98 16.57,51.90 16.86,51.66 17.15,51.60 17.44,51.62 17.62,51.52 17.86,51.38 18.10,51.25 18.70,51.20 19.2,52.0')
WEST = [('1918-12-29', '1919-01-14'), ('1919-12-04', '1920-01-07')]      # Posen; the rest (the treaty's day is 10 January 1920, when the map's own Germany lets go of it: these days are the second of film in which it does, so no land is left without a colour)
WHO = ['Germany', 'Ukraine', 'Romania', 'White', 'Poland', 'Lithuania', 'Latvia', 'Estonia']                  # drawn in this order; who takes land is above who loses it
TINT = {'Germany': co.OCCUPIED, 'Old': co.COL['Russian Empire'], 'Ukraine': '#f3cf58', 'Romania': co.COL['Romania'], 'White': '#fbfaf5', 'Poland': co.COL['Poland'], 'Lithuania': co.COL['Lithuania'], 'Latvia': co.COL['Latvia'], 'Estonia': co.COL['Estonia']}
STATE = ('Romania', 'Poland', 'Lithuania', 'Latvia', 'Estonia')         # a country: with its own colour, its real border as its edge, and the old borders inside it gone
A0, Z0 = day('1916-07-20T00:00'), day('1921-03-18T00:00'); V = 14.       # km a day: how a front slows as it nears the farthest it came
class Grid:
    def __init__(s):
        a = np.linspace; w, so, e, n = BOX; X, Y = pc.ll2(np.r_[a(w, e, 60), a(w, e, 60), np.full(60, w), np.full(60, e)], np.r_[np.full(60, so), np.full(60, n), a(so, n, 60), a(so, n, 60)], 'east'); s.x0, s.y0 = X.min(), Y.min(); s.W, s.H = int((X.max() - X.min()) / ST) + 1, int((Y.max() - Y.min()) / ST) + 1; s.area = 'east'
        s.xx, s.yy = np.meshgrid(np.arange(s.W) * ST + s.x0, np.arange(s.H) * ST + s.y0)
    def km(s, Q): Q = np.asarray(Q, float); return np.stack(pc.ll2(Q[:, 0], Q[:, 1], 'east'), 1)
    def px(s, Q): return (s.km(Q) - (s.x0, s.y0)) / ST
    def fill(s, Q): m = np.zeros((s.H, s.W), np.uint8); cv2.fillPoly(m, [np.round(s.px(Q) * 16).astype(np.int32)], 1, cv2.LINE_8, 4); return m > 0
def polys(name, d):
    D = f'{at.D}/east/states/'; n = next(k for a, b, k in json.load(open(D + 'states.json')) if a <= d < b); return [g for k, g in pickle.load(open(D + n + '.pkl', 'rb'))['fills'][2.6] if co.GROUP.get(k, k) == name]
def mask(G, name, d):
    m = np.zeros((G.H, G.W), np.uint8)
    for g in polys(name, d):
        for p in g: cv2.fillPoly(m, [np.round((np.asarray(r, float) - (G.x0, G.y0)) / ST * 16).astype(np.int32) for r in p], 1, cv2.LINE_8, 4)
    return m > 0
def inside(m, r=9.): return gf((edt(m) - edt(~m)) * ST, r / ST)
def pts(c): return [(TOWN[n], day(f"{c['y'] + (d[0] == '+')}-{d.lstrip('+')}")) for n, d in (q.split() for q in c['at'].split('|'))]   # (+: the year after)
def field(G, c):
    """the day each spot is taken: a smooth sheet through the towns' days"""
    if c.get('on'): return np.full((G.H, G.W), day(c['on']))
    from scipy.interpolate import RBFInterpolator as R
    Q = pts(c); 
    if c.get('line'): L, d = c['line']; Q = Q + [(p, day(d)) for p in L]
    Q = Q + [(p, day(d)) for p, d in c.get('sea', ())]
    X = G.km([p for p, _ in Q]) / 100; t = np.array([d for _, d in Q]); k = 3; xs = np.arange(0, G.W + k, k); ys = np.arange(0, G.H + k, k); gx, gy = np.meshgrid(xs * ST + G.x0, ys * ST + G.y0); at_ = np.stack([gx.ravel(), gy.ravel()], 1) / 100
    q = G.px([p for p, _ in Q]).T[::-1]; from scipy.ndimage import map_coordinates as mc; F = 0; e = t
    for i in range(3):                                                  # (evened out, then brought back onto the towns' days)
        f = R(X, e, kernel='linear' if len(Q) < 6 or i else 'thin_plate_spline', smoothing=.004, degree=0 if len(Q) < 6 or i else 1)(at_).reshape(gx.shape); f = cv2.resize(f.astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); f = cv2.warpAffine(f, np.float32([[1, 0, -(k - 1) / 2], [0, 1, -(k - 1) / 2]]), (G.W, G.H), borderMode=cv2.BORDER_REPLICATE).astype(float)
        if not i: f = np.clip(f, t.min() - 2, t.max() + 3)
        F = F + gf(f, (9 if not i else 5) / ST); e = t - mc(F, q, order=1, mode='nearest')
    return F
def make():
    G = Grid(); z = np.load(f'{at.D}/fronts/1915.npz'); Z = {k: z[k].astype(float) for k in z.files if k not in ('grid', 'area')}; import fronts as fr; x0, y0, st = z['grid']; H = fr.held1915(Z, day('1915-10-20')); o = {}
    for n, i in (('Germany', 0),): q = H[i][0]; mx, my = ((G.xx - x0) / st).astype(np.float32), ((G.yy - y0) / st).astype(np.float32); o['s_' + n] = cv2.remap(q.astype(np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    pol = mask(G, 'Poland', '1921-04-10'); pol = pol | (edt(~pol) * ST < 16) & ~mask(G, 'Soviet', '1921-04-10') | G.fill(P('12.6,55.2 12.6,48.0 22.0,48.0 22.0,49.6 20.0,53.6')) ; far = edt(~pol) * ST
    B = {n: edt(~mask(G, n, '1921-04-10')) for n in ('Estonia', 'Latvia', 'Lithuania')}; near = lambda n: B[n] <= np.minimum.reduce([v for k, v in B.items() if k != n]) + 10 / ST   # (each of the three within its own border, and a little over: the border itself cuts it)
    for i, c in enumerate(CAMP): a = pol if c['area'] == 'POL21' else G.fill(c['area']); a = a & near(c['who']) if c['who'] in B else a; o[f'i{i}'] = inside(a, 9. if c['area'] != 'POL21' else 3.); o[f't{i}'] = field(G, c)
    o['old'] = field(G, OLD)
    np.savez_compressed(f'{at.D}/fronts/civil_.npz', grid=np.array([G.x0, G.y0, ST]), **{k: np.float32(v) for k, v in o.items()}); os.replace(f'{at.D}/fronts/civil_.npz', f'{at.D}/fronts/civil.npz'); return G
class War:
    """who holds what: War().held(day) -> {who: field, above 0 where they hold}"""
    def __init__(s): z = np.load(f'{at.D}/fronts/civil.npz'); s.x0, s.y0, _ = z['grid']; s.start = {n: np.clip(z['s_' + n], -8, 8).astype(np.float32) for n in ('Germany',)}; s.old = z['old']; s.F = [(c['who'], z[f't{i}'], z[f'i{i}'] / V, c.get('frm')) for i, c in enumerate(CAMP)]; s.R = [(float(t[k > -1].min()) - 9, float(t[k > -1].max()) + 9) for _, t, k, _ in s.F]; s.mem = {}
    def held(s, t):
        n = 0
        while n < len(s.F) and s.R[n][1] < t: n += 1                     # (the campaigns all over by then, kept once worked out)
        k0 = max((k for k in s.mem if k <= n), default=None); h = {w: s.start.get(w, np.full_like(s.start['Germany'], -8.)).copy() for w in WHO} if k0 is None else {w: v.copy() for w, v in s.mem[k0].items()}
        for j in range(k0 or 0, len(s.F)):
            if j == n and n not in s.mem and n > (k0 or 0): s.mem = {k: v for k, v in s.mem.items() if k > n - 3}; s.mem[n] = {w: v.copy() for w, v in h.items()}
            who, T, I, frm = s.F[j]
            if t < s.R[j][0]: continue
            a = np.clip(smin(np.clip(t - T, -8, 8), np.clip(I, -8, 8), .4), -8, 8).astype(np.float32)
            for w in WHO:
                if w == who: h[w] = np.maximum(h[w], a) if j < 2 else smax(h[w], a, .15).astype(np.float32)
                elif (frm is None or w in frm) and w != 'Romania': h[w] = smin(h[w], -a + (.6 if who != 'Red' and WHO.index(w) < WHO.index(who) else 0), .15).astype(np.float32)
        return h
    def rings(s, phi):
        from skimage.measure import find_contours
        return [np.stack([(c[:, 1] - 1) * ST + s.x0, (c[:, 0] - 1) * ST + s.y0], 1) for c in find_contours(np.pad(gf(phi, 1.6), 1, constant_values=-9.), 0.0) if len(c) > 8 and abs(np.dot(c[:-1, 0], c[1:, 1]) - np.dot(c[:-1, 1], c[1:, 0])) / 2 * ST * ST > 1500]
class Front:
    """the same as fronts.Front for the film: at(frame) -> [(colour, path, whose land, strength, how much, country or not), ...]"""
    on = '1917-12-06'
    def __init__(s, dates, clip=None, seen=None): s.t = dates / 86400000.; s.seen = s.t if seen is None else seen / 86400000.; s.clip = clip; s.W = ((s.t >= A0) & (s.t < Z0)).any() or None; s.R = None; s.w_ = {}
    def land(s, who):
        """the land a colour may cover, with its true borders"""
        if who == 'Galicia': return s.galicia()
        if who == 'Strip':                                             # (all that was Austria's in 1915: the strip goes down to Romania)
            if who not in s.w_: s.w_[who] = at.path([[np.asarray(r, float) for r in p] for q in polys('Austria', '1915-10-20') for p in q])
            return s.w_[who]
        key = who
        if key not in s.w_:                                             # (Austria held the Khotin district, the north end of Bessarabia, to November 1918)
            import shapely; who = who.split()[0]; g = lambda n, d: shapely.unary_union([shapely.make_valid(shapely.Polygon(p[0], p[1:])) for q in polys(n, d) for p in q]); A = [('Soviet', s.on)] if who in ('Germany', 'Austria', 'White', 'Old') else [('Soviet', s.on), ('Poland', '1921-04-10')] if who in ('Poland', 'Ukraine') else [(who, '1921-04-10')] if who not in ('Red', 'Bessarabia') else [('Poland', '1921-04-10')]
            B = g('Romania', '1918-11-12') if who not in ('Lithuania', 'Latvia', 'Estonia', 'Old') else None      # (Bessarabia: Romania's from 1918)
            if key in ('Poland 0', 'Poland 1'):                            # (Poland before Posen, and before the strip to the sea)
                w = g('Germany', '1918-11-20'); T = np.stack(pc.ll2(*np.array(TRIER).T, 'east'), 1)
                for _ in range(4): T = np.stack([T * .75 + np.roll(T, -1, 0) * .25, T * .25 + np.roll(T, -1, 0) * .75], 1).reshape(-1, 2)
                w = w if key[-1] == '0' else w.difference(shapely.Polygon(T)); u = shapely.unary_union([g('Soviet', s.on), g('Poland', '1921-04-10')]); u = u.difference(B).buffer(.6).buffer(-.6).difference(w); u = u.buffer(-1.5).buffer(1.5); s.w_[key] = at.path([[np.asarray(r.coords) for r in (p.exterior, *p.interiors)] for p in getattr(u, 'geoms', [u]) if p.geom_type == 'Polygon' and p.area > 60]); return s.w_[key]
            u = B.intersection(g('Soviet', s.on)) if who == 'Bessarabia' else shapely.unary_union([g(*a) for a in A]) if who != 'Romania' else shapely.unary_union([g(who, s.on), B.intersection(g('Soviet', s.on))]); u = u.buffer(.6).buffer(-.6) if len(A) > 1 or who == 'Romania' else u; u = u.difference(B.difference(shapely.Polygon(np.stack(pc.ll2(np.array([25.5, 28.2, 28.2, 25.5]), np.array([49., 49., 47.9, 47.9]), 'east'), 1))) if key == 'Austria' else B) if B is not None and who not in ('Romania', 'Bessarabia') else u; s.w_[key] = at.path([[np.asarray(r.coords) for r in (p.exterior, *p.interiors)] for p in getattr(u, 'geoms', [u]) if p.geom_type == 'Polygon'])
        return s.w_[key]
    def galicia(s):
        if 'G' not in s.w_:
            import shapely; g = lambda n, d: shapely.unary_union([shapely.make_valid(shapely.Polygon(p[0], p[1:])) for q in polys(n, d) for p in q]); u = g('Austria', '1918-10-29').intersection(g('Poland', '1921-04-10'))
            s.w_['G'] = at.path([[np.asarray(r.coords) for r in (p.exterior, *p.interiors)] for p in getattr(u, 'geoms', [u]) if p.geom_type == 'Polygon'])
        return s.w_['G']
    def year16(s, f):
        """from the summer of 1916 to that of 1917: the front of October 1915 (fronts.py) goes over into the one the Civil War begins with, as the Russians came back to Lutsk (June to September 1916, Brusilov): the one took the other's place in one frame.
        And the strip of Galicia by Tarnopol that the Russians still had, until the Germans broke through on 19 July 1917 (it goes over June and July, a second of film: in its own nine days it was gone in ten frames); where the strip lies the front is its western edge, not the old border as well"""
        import fronts as fr, shapely, skia, pickle, warflow as flow
        if s.R is None: q = pickle.load(open(f'{at.D}/fronts/flow_{s.clip}.pkl', 'rb')); assert q['key'] == flow.key(s.t), f'python3 warflow.py {s.clip} first: the dates or the war have changed'; s.R = q['rings']
        poly, outlines = s.poly, s.outlines
        if not hasattr(s, '_e'):
            z = np.load(f'{at.D}/fronts/1915.npz'); Z = {k: z[k].astype(np.float64) for k in z.files if k not in ('grid', 'area')}; x0, y0, st = z['grid']; g = type('g', (), dict(x0=x0, y0=y0, W=Z['Tin'].shape[1], H=Z['Tin'].shape[0])); (xa, xb), _ = pc.ll2(np.array([25.1, 26.3]), np.array([49.4, 49.4]), 'east')
            first = fr.rings(fr.held1915(Z, day('1915-10-20'))[0][0], g)
            u = np.clip((np.arange(g.W) * st + x0 - xa) / (xb - xa), -.5, 1.5)[None]; Z['Rout'] = np.where(Z['Rout'] > day('1916-01-01'), day('1917-06-04') + 54 * u, Z['Rout']); s._e = Z, g
            x, y = pc.ll2(np.array([16.5, 30, 30, 16.5]), np.array([58.6, 58.6, 46.5, 46.5]), 'east'); G = type('g', (), dict(x0=x.min(), y0=y.min(), W=int(np.ptp(x) / 4) + 1, H=int(np.ptp(y) / 4) + 1)); s._xy = np.meshgrid(np.arange(G.W) * 4. + G.x0, np.arange(G.H) * 4. + G.y0); s._first = s.far(poly(first)); s._0 = int(np.nonzero(s.t >= A0)[0][0]); s._m = {}
            s._au = shapely.unary_union([shapely.make_valid(shapely.Polygon(p[0], p[1:])) for q in polys('Austria', '1915-10-20') for p in q])
        k = max(f, s._0); R = [np.asarray(r, float) for r in dict(s.R[k]).get('Germany', [])]; u = float(np.clip((s.seen[f] - day('1916-06-04')) / (day('1916-10-10') - day('1916-06-04')), 0, 1)); u = u * u * (3 - 2 * u); Z, g = s._e; E = fr.rings(fr.held1915(Z, s.t[k])[1][0], g)
        def path(Q): p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd); [p.addPoly([skia.Point(float(x), float(y)) for x, y in r], True) for r in Q]; return p
        if u < 1:                                                      # (between the two: how far each spot lies inside the one and the other, taken together)
            from skimage.measure import find_contours
            if k not in s._m: s._m = {k: s.far(poly(R))}
            X, Y = s._xy; R = [np.stack([X[0, 0] + (c[:, 1] - 1) * 4, Y[0, 0] + (c[:, 0] - 1) * 4], 1) for c in find_contours(np.pad(s._first * (1 - u) + s._m[k] * u, 1, constant_values=-9.), 0.) if len(c) > 12]
        P = s.corner(poly(s.snap(R, s.t[k], float(np.clip((u - .5) / .5, 0, 1)))), s.t[k]); o = []
        if E: P = P.difference(poly(E).intersection(s._au).buffer(2)).buffer(-5).buffer(5); P = shapely.MultiPolygon([q for q in getattr(P, 'geoms', [P]) if q.area > 2e4]); o.append((co.COL['Russian Empire'], path(E), 'Strip', .62, 1, False))
        return [(TINT['Germany'], path(outlines(P)), 'Austria', .62, 1, False)] + o
    @staticmethod
    def poly(R):
        import shapely; return shapely.unary_union([shapely.make_valid(shapely.Polygon(r)) for r in R if len(r) > 3]) if len(R) else shapely.Polygon()
    @staticmethod
    def outlines(P): return [np.asarray(l.coords) for q in getattr(P, 'geoms', [P]) if q.geom_type == 'Polygon' for l in (q.exterior, *q.interiors)]
    def corner(s, P, t):
        """where the Zbruch runs into the Dniester the front turns with the border: it cut across the corner there and came back, a little empty triangle (until the Germans go on, in February 1918)"""
        import shapely
        r = 70 * float(np.clip((day('1918-02-20') - t) / 10, 0, 1))
        if r <= 0: return P
        if not hasattr(s, '_kh'): s._kh = shapely.unary_union([shapely.make_valid(shapely.Polygon(p[0], p[1:])) for q in polys('Soviet', '1917-12-06') for p in q]).intersection(shapely.Point(*[float(v[0]) for v in pc.ll2(np.array([26.4]), np.array([48.55]), 'east')]).buffer(90)); s._zm = shapely.Point(*[float(v[0]) for v in pc.ll2(np.array([26.4]), np.array([48.55]), 'east')])
        return P.difference(s._kh.intersection(s._zm.buffer(r)))
    def far(s, P):
        """how far (km) each spot of the field lies inside (above 0) or outside a shape"""
        import shapely; x, y = (v.ravel() for v in s._xy); shapely.prepare(P); T = shapely.STRtree([shapely.LineString(l.coords[j:j + 2]) for l in getattr(P.boundary, 'geoms', [P.boundary]) for j in range(len(l.coords) - 1)])
        d = T.query_nearest(shapely.points(x, y), return_distance=True, all_matches=False)[1]; return (d * np.where(shapely.contains_xy(P, x, y), 1, -1)).reshape(s._xy[0].shape)
    def snap(s, R, t, much=1.):
        """until the Germans went on in February 1918 the front by Galicia was the border river itself (the Zbruch), and until then the Dniester was the edge of whatever went on in the Ukraine: every outline within 20 km of those lies on them,
        and comes away softly; it ran a little beside them, two lines side by side with a strip between"""
        ks = [float(np.clip((day(b) - t) / (day(b) - day(a)), 0, 1)) for a, b in (('1918-02-18', '1918-03-12'), ('1918-02-20', '1918-03-05'))]; ks = [k * k * (3 - 2 * k) * much for k in ks]
        if max(ks) <= 0: return R
        import shapely
        if not hasattr(s, '_zb'):
            g = lambda n, d: shapely.unary_union([shapely.make_valid(shapely.Polygon(p[0], p[1:])) for q in polys(n, d) for p in q]); ru = g('Soviet', '1917-12-06')
            L = [g('Austria', '1918-03-10').boundary.intersection(ru.buffer(4)), g('Romania', '1918-11-12').intersection(ru).boundary.intersection(ru.buffer(-6))]; s._zb = []
            for l in L: l = shapely.segmentize(l, .7); c = shapely.get_coordinates(l); s._zb.append((shapely.STRtree(shapely.points(c)), c, l.bounds))
        o = []
        for r in R:
            for (T, Q, (x0, y0, x1, y1)), k in zip(s._zb, ks):
                m = (r[:, 0] > x0 - 40) & (r[:, 0] < x1 + 40) & (r[:, 1] > y0 - 40) & (r[:, 1] < y1 + 40)
                if k <= 0 or not m.any(): continue
                r = shapely.get_coordinates(shapely.segmentize(shapely.LineString(r), 1.)); i, d = T.query_nearest(shapely.points(r), return_distance=True, all_matches=False); w = np.zeros(len(r)); n = np.zeros(len(r), int); w[i[0]] = np.clip((34 - d) / 14, 0, 1); n[i[0]] = i[1]; w = w * w * (3 - 2 * w) * k
                r = r + (Q[n] - r) * w[:, None]
            o.append(np.float32(r))
        return o
    def at(s, f):
        # (after its last day the drawing of the war stays until the borders of the map have changed under it, and only then goes: it went at once, and for a moment there was no Poland; the owner, note 218)
        if s.W is None: return []
        if not hasattr(s, 'end'): i = np.nonzero(s.t >= Z0)[0]; s.end = int(i[0]) if len(i) and i[0] else 10 ** 9
        if s.end <= f < s.end + 100: u = np.clip((f - s.end - 60) / 40, 0, 1); u = 1 - u * u * (3 - 2 * u); return [(*q[:4], q[4] * float(u), q[5] if u > .5 else None) for q in s.at(s.end - 1)]
        t = s.t[f]
        if s.clip == 'rashab' and (s.seen[f] >= day('1916-05-20') or t >= A0) and t < day('1917-08-12'): return s.year16(f)
        if not A0 <= t < Z0: return []
        import skia; o = []
        if s.R is None:                                                # (warflow.py: the same war evened out over film time; made again whenever the clip's dates or the war change)
            import warflow as flow, pickle; q = pickle.load(open(f'{at.D}/fronts/flow_{s.clip}.pkl', 'rb')); assert q['key'] == flow.key(s.t), f'python3 warflow.py {s.clip} first: the dates or the war have changed'; s.R = q['rings']
        H = {w: s.snap(R, t) for w, R in s.R[int(f)]}
        if t < day('1918-02-20') and 'Germany' in H:                    # (the corner at the mouth of the Zbruch: whoever stands beside it has it)
            P = s.poly(H['Germany']); Q = s.corner(P, t); C = P.difference(Q)
            if C.area > 0: H['Germany'] = s.outlines(Q); H = {w: s.outlines(p.union(C.buffer(.05))) if w != 'Germany' and (p := s.poly(R)).distance(C) < 1 else R for w, R in H.items()}
        if day('1918-11-20') <= t < day('1920-10-20'): p = skia.Path(); x, y = pc.ll2(np.array([22., 27, 27, 22]), np.array([50.8, 50.8, 48, 48]), 'east'); p.addPoly([skia.Point(float(a), float(b)) for a, b in zip(x, y)], True); o.append((co.COL['Soviet'], p, 'Red', .45, 1, None))    # (under the others: the Red Army in eastern Galicia in the summer of 1920, which was never Russia's; without it a strip past a front lies there without a colour)
        if day('1918-10-27') <= t < day('1918-11-20'): o.append((co.colour('Austria', '1918-10-29'), s.galicia(), 'Red', .45, 1, None))      # (under the others too: Galicia keeps Austria's colour until Poland and the Ukraine have walked over it; the map's own states have nobody there from 11 November, which showed as a pale land with a red rim)
        if t < day('1918-03-26'): o.insert(0, (TINT['Old'], s.land('Bessarabia'), 'Old', .45, float(np.clip((day('1918-03-26') - t) / 16, 0, 1)), None))    # (Bessarabia is the old Russia's until the Romanians are in it: without this a red thread ran along the Dniester)
        for w in ['Old'] + WHO:
            if w not in H or w == 'Romania' and t >= day('1918-12-15'): continue    # (by then the map's own borders have Bessarabia: they come in on 12 November, under this, so nothing flickers)
            p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd); R = H[w]
            for r in R: p.addPoly([skia.Point(float(x), float(y)) for x, y in r], True)
            if R and w == 'Poland' and t < day(WEST[1][1]):             # (the land taken from Germany comes in over the old border, which goes as it does; its front is drawn once)
                k = [float(np.clip((t - day(x)) / (day(y) - day(x)), 0, 1)) for x, y in WEST]; k = [v * v * (3 - 2 * v) for v in k]; n = 1 if k[0] == 1 else 0; o.append((TINT[w], p, f'Poland {n}', .45, 1, True))
                if k[n]: o.append((TINT[w], p, 'Poland 1' if n == 0 else 'Poland', .45, k[n], 'land'))
                continue
            if R: o.append((TINT[w], p, 'Austria' if w == 'Germany' and t < day('1918-11-20') else w, .62 if w not in STATE + ('Old',) else .45, float(np.clip((day('1918-12-14') - t) / 22, 0, 1)) if w == 'Romania' and t < day('1919-01-01') else 1, (s.land('Bessarabia'),) if w == 'Romania' else False if w == 'Old' else w in STATE or w == 'Ukraine'))
        return o
class Towns(War):
    """the same war at the towns alone, to check every date"""
    def __init__(s, W, G): q = G.px(list(TOWN.values())).astype(int); f = lambda a: a[q[:, 1], q[:, 0]][None]; s.start = {k: f(v) for k, v in W.start.items()}; s.F = [(a, f(T), f(I), b) for a, T, I, b in W.F]; s.R = W.R; s.mem = {}; s.i = {n: k for k, n in enumerate(TOWN)}
    def who(s, n, t): h = s.held(t); b = [w for w in WHO[::-1] if h[w][0, s.i[n]] > 0]; return b[0] if b else 'Red'
if __name__ == '__main__':
    G = make() if 'keep' not in sys.argv else Grid(); W = War(); K = Towns(W, G); bad = 0; rows = sorted({(d, n.split()[0], c['who']) for c in CAMP if c.get('at') and not c.get('on') for n, (_, d) in zip(c['at'].split('|'), pts(c))})
    for d, n, w in rows:                                                # every town the day after it fell, and the day before
        a, b, z = K.who(n, d - 3), K.who(n, d + 3), K.who(n, d - 25)
        if (b != w and True) or (a == w and z != w): bad += 1; print(str(np.datetime64(int(d * 864e5), 'ms'))[:10], n, 'should go to', w, '| 3 days before:', a, '| 3 days after:', b)
    print(len(rows), 'dates,', bad, 'off'); I = []; base = mask(G, 'Soviet', '1917-12-06') | mask(G, 'Poland', '1921-04-10')
    for d in [q for q in sys.argv[1:] if q[0] == '1'] or ['1917-12-01', '1918-02-22', '1918-03-05', '1918-04-01', '1918-05-01', '1918-06-15', '1918-08-10', '1918-09-20', '1918-11-10', '1918-12-01', '1918-12-20', '1919-01-10', '1919-02-10', '1919-03-20', '1919-04-20', '1919-06-01', '1919-07-01', '1919-08-15', '1919-09-20', '1919-10-14', '1919-11-10', '1919-12-12', '1920-01-08', '1920-02-15', '1920-03-20', '1920-05-10', '1920-06-20', '1920-07-20', '1920-08-14', '1920-09-20', '1920-10-15', '1920-11-12', '1921-01-10']:
        h = W.held(day(d)); m = np.full((G.H, G.W, 3), 235, np.uint8); m[base] = (172, 210, 185)
        for w in WHO: c = TINT[w]; m[(h[w] > 0) & (base | (w == 'Romania'))] = [int(c[i:i + 2], 16) for i in (5, 3, 1)]
        for w in WHO:
            for r in W.rings(h[w]): cv2.polylines(m, [np.round((r - (G.x0, G.y0)) / ST * 16).astype(np.int32)], True, (70, 60, 60), 1, cv2.LINE_AA, 4)
        for n in ('Rostov', 'Kiev', 'Moscow', 'Warsaw', 'Riga', 'Minsk', 'Kharkov', 'Odessa', 'Tsaritsyn', 'Orel', 'Vilna', 'Samara', 'Petrograd'): x, y = G.px([TOWN[n]])[0]; cv2.circle(m, (int(x), int(y)), 3, (0, 0, 0), -1); cv2.putText(m, n, (int(x) + 5, int(y) + 4), 0, .4, (0, 0, 0), 1, cv2.LINE_AA)
        cv2.putText(m, d, (8, 24), 0, .8, (0, 0, 160), 2, cv2.LINE_AA); I.append(m)
    k = 3
    for j in range(0, len(I), 9): J = I[j:j + 9]; J += [np.full_like(J[0], 255)] * (-len(J) % k); cv2.imwrite(at.D + f'/../names/civil_{j // 9}.jpg', np.vstack([np.hstack(J[i:i + k]) for i in range(0, len(J), k)]))
    print('DONE', G.W, G.H)
