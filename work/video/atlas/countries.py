# Every country of the film: its colour, and its name's one place by period, chosen by eye. A name never moves; it shows when its place is well in the picture.
# (OpenHistoricalMap's name, from, to) -> what the map calls it. The Habsburg crown lands are one country on the map, as are Poland and Lithuania.
HABS = ['Kingdom of Hungary', 'Croatia', 'Kingdom of Slavonia', 'Kingdom of Croatia', 'Transylvania', 'Banat of Temeswar', 'Military Frontier', 'Galicia and Lodomeria', 'West Galicia', 'Bukovina', 'Austrian Empire', 'Austria-Hungary', 'Austrian Netherlands', 'Lands of the Bohemian Crown', 'Archduchy of Austria']
GROUP = {**{n: 'Austria' for n in HABS}, 'Poland-Lithuania': 'Poland', 'Sweden–Norway': 'Sweden', 'Denmark–Norway': 'Denmark', 'Kingdom of Prussia': 'Prussia', 'North German Confederation': 'Prussia', 'German Reich': 'Germany',
         'Kingdom of Poland': 'Russian Empire', 'Russian Republic': 'Russian Empire', 'Russian Soviet Federative Socialist Republic': 'Soviet', 'Ukrainian SSR': 'Soviet', 'Soviet Union': 'Soviet', 'Kingdom of Romania': 'Romania', 'United Romanian Principalities': 'Romania'}
COL = {'Russian Empire': '#b9d2ac', 'Poland': '#f1d0c2', 'Duchy of Warsaw': '#f1d0c2', 'Austria': '#efe0b4', 'Prussia': '#c9d7ec', 'Germany': '#c9d7ec', 'Sweden': '#e6dcef', 'Denmark': '#d3e0ef', 'Ottoman Empire': '#dccbe8', 'Crimean Khanate': '#e6d8c4',
       'Moldavia': '#e2d4ea', 'Wallachia': '#e4e4d2', 'Holy Roman Empire': '#d6e4dc', 'Electorate of Saxony': '#e4e4d2', 'Kingdom of Saxony': '#e4e4d2', 'Soviet': '#b9d2ac', 'Romania': '#e2d4ea', 'Courland': '#e4e4d2'}
OTHER = ['#e4e4d2', '#e2d4ea', '#d6e4dc', '#f0e2c4', '#ecd6d6']
# from, to, text, lon, lat, size, spacing
NAMES = [
 ('1745-01-01', '1795-10-24', 'POLAND–LITHUANIA', 24.6, 52.75, 30, 12), ('1745-01-01', '1793-01-23', 'RUSSIAN EMPIRE', 37.6, 54.4, 32, 14), ('1793-01-23', '1917-09-14', 'RUSSIAN EMPIRE', 34.6, 54.0, 32, 14),
 ('1745-01-01', '1804-08-11', 'AUSTRIA', 18.6, 47.9, 28, 12), ('1804-08-11', '1867-05-29', 'AUSTRIAN EMPIRE', 18.6, 47.9, 28, 12), ('1867-05-29', '1918-10-31', 'AUSTRIA–HUNGARY', 18.4, 47.7, 28, 10),
 ('1745-01-01', '1772-08-05', 'PRUSSIA', 21.2, 54.15, 22, 6), ('1772-08-05', '1871-01-18', 'PRUSSIA', 18.6, 53.4, 26, 9), ('1871-01-18', '1918-11-11', 'GERMANY', 13.2, 52.0, 28, 12),
 ('1745-01-01', '1795-03-28', 'COURLAND', 22.6, 56.75, 19, 4), ('1745-01-01', '1918-01-01', 'SWEDEN', 15.4, 59.7, 26, 9), ('1807-07-09', '1815-06-09', 'DUCHY OF\nWARSAW', 20.4, 52.1, 24, 6), ('1745-01-01', '1859-01-24', 'MOLDAVIA', 27.2, 47.1, 19, 4)]
AUSTRIA_1816 = '2692025'
SKIP = {'Circassia', 'Kazakh Khanate', 'Gibraltar', 'Pyrmont', 'Boundary  Finland-USSR 1917-1940, 1944', 'Граница СССР-Финляндия', 'German Occupation', 'Regency Kingdom of Poland', 'German occupation of Italy', 'Couto Misto'}
# land OpenHistoricalMap leaves wrong, given to a country by hand: (country, from, to, why, [(lon, lat), ...])
PATCH = []
