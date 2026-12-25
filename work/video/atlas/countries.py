# Every country of the film: its colour, and its name's one place by period, chosen by eye. A name never moves; it shows when its place is well in the picture.
# (OpenHistoricalMap's name, from, to) -> what the map calls it. The Habsburg crown lands are one country on the map, as are Poland and Lithuania.
HABS = ['Kingdom of Hungary', 'Croatia', 'Kingdom of Slavonia', 'Kingdom of Croatia', 'Transylvania', 'Banat of Temeswar', 'Military Frontier', 'Galicia and Lodomeria', 'West Galicia', 'Bukovina', 'Austrian Empire', 'Austria-Hungary', 'Austrian Netherlands', 'Lands of the Bohemian Crown', 'Archduchy of Austria']
GROUP = {**{n: 'Austria' for n in HABS}, 'Poland-Lithuania': 'Poland', 'Sweden–Norway': 'Sweden', 'Denmark–Norway': 'Denmark', 'Kingdom of Prussia': 'Prussia', 'North German Confederation': 'Prussia', 'German Reich': 'Germany',
         'Russian Republic': 'Russian Empire', 'Russian Soviet Federative Socialist Republic': 'Soviet', 'Ukrainian SSR': 'Soviet', 'Soviet Union': 'Soviet', 'Kingdom of Romania': 'Romania', 'United Romanian Principalities': 'Romania'}
GROUP.update({n: 'United Kingdom' for n in ('Guernsey', 'Jersey', 'Isle of Man')}); GROUP.update({n: 'Syria' for n in ('State of Syria', 'Syrian Republic', 'Alawite State', 'Jabal al-Druze', 'Hatay State')}); GROUP.update({n: 'France' for n in ('French Republic', 'French State')})
GROUP.update({'Dominion of Canada': 'Canada', 'Dominion of Newfoundland': 'Newfoundland', 'Commission Government of Newfoundland': 'Newfoundland', 'Lebanese Republic': 'Lebanon', 'Palestine Mandate': 'Palestine', 'Emirate of Transjordan': 'Transjordan', 'Mandatory Iraq': 'Iraq', 'Hashemite Kingdom of Iraq': 'Iraq', 'Persia': 'Iran',
    'Kingdom of Nejd and Hejaz': 'Saudi Arabia', 'Kingdom of Serbs, Croats and Slovenes': 'Yugoslavia', 'Kingdom of Yugoslavia': 'Yugoslavia', 'Kingdom of the Netherlands': 'Netherlands', 'Tsardom of Bulgaria': 'Bulgaria', 'Principality of Bulgaria': 'Bulgaria', 'Albanian Kingdom': 'Albania', 'Italian protectorate of Albania': 'Albania', 'Irish Free State': 'Ireland',
    'Kingdom of Egypt': 'Egypt', 'Revolutionary Catalonia': 'Spain', 'Slovak Republic': 'Slovakia', 'Slovak State': 'Slovakia', 'Italian Tripolitania': 'Libya', 'Italian Cyrenaica': 'Libya', 'Italian Libya': 'Libya', 'Estonia SSR': 'Soviet', 'Latvian Soviet Socialist Republic': 'Soviet', 'Lithuanian SSR': 'Soviet', 'Czechoslovak Republic': 'Czechoslovakia',
    'Kingdom of Serbia': 'Serbia', 'French Empire': 'France', 'Kingdom of France': 'France', 'Swiss Confederacy': 'Switzerland', 'Klaipėda Region': 'Klaipėda', 'Hungarian Republic': 'Kingdom of Hungary'})
# ten quiet colours, dealt by eye so that no two neighbours share one at any time
C_ = {'g': '#b9d2ac', 'p': '#f1d0c2', 'b': '#c9d7ec', 'y': '#efe0b4', 'l': '#dcb0ee', 's': '#e4e4d2', 'm': '#d0e2d8', 'r': '#ecd0d0', 'o': '#f0dcb8', 'v': '#dccbe8', 'red': '#ee8a8c'}      # (red: the Soviet Union, from November 1917; the owner, note 154; duller than his line)
COL = {n: C_[k] for k, v in {'red': 'Soviet', 'g': 'Russian Empire', 'p': 'Poland|Duchy of Warsaw', 'b': 'Prussia|Germany', 'y': 'Austria|Estonia|Czechoslovakia|Yugoslavia|Belgium|Finland|Palestine|Iraq|Slovakia', 'l': 'Sweden|Moldavia|Romania|Latvia|France|Canada|Iran|French West Africa',
    's': 'Courland|Electorate of Saxony|Kingdom of Saxony|Free City of Danzig|Austria 1920|Netherlands|Albania|United States|Egypt|Saudi Arabia|Serbia|Wallachia', 'm': 'Holy Roman Empire|Lithuania|Italy|Kingdom of Italy|Bulgaria|Norway|Luxembourg|Portugal|Ireland|Syria|Libya|Kingdom of Bavaria',
    'r': 'Denmark|Transjordan|Kingdom of Hungary|Turkey|United Kingdom|Newfoundland|Lebanon|British Cyprus|French protectorate of Tunisia|Kingdom of Westphalia|Klaipėda|Hanover', 'o': 'Crimean Khanate|Switzerland|Greece|Spain|Mexico|French protectorate in Morocco', 'v': 'Ottoman Empire'}.items() for n in v.split('|')}
COL['Kingdom of Poland'] = '#cfe0c2'
OTHER = [C_[k] for k in 'smor']
OCCUPIED = '#cbd8f0'                                                    # what the German and Austrian armies held of Russia, 1915 to 1918: lighter than the German Empire itself (the owner, note 211)
def colour(k, day): return COL['Austria 1920'] if k == 'Austria' and day > '1918-10-30' else '#94afe0' if k == 'Germany' and day < '1918-11-11' else COL.get(k) or OTHER[sum(map(ord, k)) % len(OTHER)]
# from, to, text, lon, lat, size, spacing. The country's real middle, by eye, on that time's borders; a place changes only when the borders do. The two maps share them.
_E = '1947-06-16'; NAMES = [
 ('1745-01-01', '1795-10-24', 'POLAND–LITHUANIA', 24.0, 52.75, 28, 8), ('1807-07-09', '1815-06-09', 'DUCHY OF\nWARSAW', 20.4, 52.1, 24, 6), ('1815-06-09', '1914-07-28', 'KINGDOM OF\nPOLAND', 20.7, 51.85, 21, 4), ('1918-11-11', '1939-10-07', 'POLAND', 21.5, 51.65, 28, 13), ('1939-10-07', '1944-07-22', 'NAZI-OCCUPIED\nPOLAND', 21.0, 51.1, 19, 2),
 ('1745-01-01', '1917-11-07', 'RUSSIAN EMPIRE', 32.9, 55.95, 32, 14, 'l'), ('1791-12-23', '1797-11-01', 'T’CHUM\nHAMOSHAV', 31.2, 53.82, 20, 3), ('1797-11-01', '1915-08-19', 'T’CHUM HAMOSHAV', 28.95, 54.7, 24, 5), ('1917-11-16', '1922-12-30', 'RED ARMY', 32.9, 55.95, 32, 14, 'l'), ('1922-12-30', '1929-08-15', 'SOVIET UNION', 32.9, 55.95, 32, 14, 'l'), ('1929-08-15', _E, 'SOVIET UNION', 30.3, 52.4, 26, 9),
 ('1745-01-01', '1804-08-11', 'AUSTRIA', 18.6, 47.9, 28, 12), ('1804-08-11', '1867-05-29', 'AUSTRIAN EMPIRE', 18.6, 47.9, 28, 12), ('1867-05-29', '1918-10-31', 'AUSTRIA–HUNGARY', 18.4, 48.05, 28, 10), ('1918-11-12', '1938-03-13', 'AUSTRIA', 13.8, 47.45, 21, 5), ('1918-11-16', _E, 'HUNGARY', 19.15, 47.0, 22, 6),
 ('1745-01-01', '1807-07-09', 'PRUSSIA', 21.72, 54.3, 19, 3), ('1807-07-09', '1815-06-09', 'PRUSSIA', 21.0, 54.05, 20, 5), ('1815-06-09', '1871-01-18', 'PRUSSIA', 15.8, 52.6, 26, 9), ('1871-01-18', '1918-11-09', 'GERMAN EMPIRE', 13.2, 52.0, 28, 10), ('1918-11-09', '1930-09-12', 'GERMANY', 11.3, 51.75, 28, 9), ('1930-09-12', '1933-01-30', 'GERMANY', 12.3, 51.7, 28, 9), ('1933-01-30', '1945-05-08', 'NAZI GERMANY', 12.3, 51.7, 28, 9, 'GERMANY'), ('1945-05-08', _E, 'GERMANY', 10.2, 51.2, 26, 9),
 ('1745-01-01', '1939-01-01', 'SWEDEN', 15.75, 60.2, 26, 9), ('1939-01-01', _E, 'SWEDEN', 14.5, 60.75, 26, 9), ('1745-01-01', _E, 'DENMARK', 9.35, 55.95, 19, 2), ('1905-06-07', _E, 'NORWAY', 9.5, 59.4, 24, 7), ('1917-12-06', '1929-01-01', 'FINLAND', 29.0, 60.95, 24, 7), ('1929-01-01', _E, 'FINLAND', 25.3, 61.3, 26, 9),
 ('1745-01-01', '1791-12-26', 'OTTOMAN\nEMPIRE', 27.3, 47.93, 20, 4), ('1745-01-01', '1783-04-19', 'CRIMEAN KHANATE', 35.0, 46.6, 20, 3), ('1791-12-26', '1812-05-28', 'MOLDAVIA', 27.4, 47.2, 20, 4), ('1812-05-28', '1859-01-24', 'MOLDAVIA', 26.95, 46.75, 19, 3), ('1862-02-05', '1918-11-16', 'ROMANIA', 26.6, 45.6, 22, 5), ('1918-11-16', _E, 'ROMANIA', 24.9, 46.25, 26, 9),
 ('1917-11-15', '1918-02-26', 'WHITE\nARMY', 41.2, 48.0, 20, 3), ('1915-08-20', '1918-11-10', 'GERMAN AND\nAUSTRIAN ARMIES', 23.6, 52.8, 21, 4), ('1917-11-22', '1918-03-01', 'UKRAINIAN\nNATIONALISTS', 28.5, 49.2, 22, 3), ('1918-05-10', '1920-03-05', 'WHITE\nARMY', 41.5, 48.5, 22, 4), ('1920-06-10', '1920-11-12', 'WHITE ARMY', 35.2, 46.78, 19, 3), ('1918-11-10', '1919-06-20', 'UKRAINIAN\nNATIONALISTS', 26.0, 49.4, 22, 3), ('1919-01-14', '1940-07-21', 'ESTONIA', 26.2, 58.9, 22, 5), ('1919-06-01', '1940-07-21', 'LATVIA', 26.6, 56.8, 22, 6), ('1919-06-01', '1940-07-21', 'LITHUANIA', 23.7, 55.6, 21, 4),
 ('1918-10-28', '1939-03-15', 'CZECHOSLOVAKIA', 17.45, 49.05, 20, 4), ('1918-12-01', '1941-04-18', 'YUGOSLAVIA', 18.7, 44.05, 24, 7), ('1918-11-11', _E, 'BULGARIA', 25.2, 42.65, 22, 6), ('1918-11-11', _E, 'GREECE', 21.75, 39.5, 20, 4), ('1920-01-01', _E, 'ALBANIA', 20.05, 41.05, 17, 1), ('1923-10-29', _E, 'TURKEY', 33.4, 39.0, 28, 12),
 ('1861-03-17', _E, 'ITALY', 12.35, 42.95, 24, 7), ('1815-06-09', _E, 'SWITZERLAND', 8.0, 46.85, 18, 2), ('1815-06-09', '1940-06-25', 'FRANCE', 2.9, 46.95, 30, 14), ('1940-06-25', '1944-08-25', 'NAZI-OCCUPIED\nFRANCE', 2.35, 47.75, 21, 3), ('1940-06-25', '1944-08-25', 'VICHY FRANCE', 2.35, 44.75, 21, 4), ('1944-08-25', _E, 'FRANCE', 2.9, 46.95, 30, 14), ('1745-01-01', '1941-01-01', 'SPAIN', -3.6, 40.1, 30, 14), ('1941-01-01', _E, 'SPAIN', -3.4, 39.45, 30, 14), ('1745-01-01', _E, 'PORTUGAL', -8.12, 39.75, 17, 1), ('1831-07-21', _E, 'BELGIUM', 4.5, 50.75, 19, 3), ('1815-06-09', _E, 'NETHERLANDS', 5.4, 52.25, 18, 1),
 ('1801-01-01', _E, 'UNITED\nKINGDOM', -1.55, 53.0, 22, 4), ('1922-12-06', _E, 'IRELAND', -7.9, 53.15, 20, 4), ('1776-07-04', _E, 'UNITED STATES', -86.2, 39.0, 32, 14), 
 ('1922-02-28', _E, 'EGYPT', 29.5, 30.2, 24, 7), ('1923-05-25', _E, 'TRANSJORDAN', 36.45, 31.35, 20, 4), ('1923-09-29', _E, 'SYRIA', 38.2, 35.0, 24, 8), ('1923-09-29', _E, 'LEBANON', 35.85, 33.95, 17, 1)]
# a big country's name once more, close by, for a view that its own place is outside of (Peterburg, the south, the Ottoman border): it comes when the other has left the picture, and the other comes back only when this one has; never two at once (names_plan.py)
AGAIN = [('1790-01-01', '1860-01-01', 'RUSSIAN EMPIRE', 33.7, 59.4, 28, 11), ('1812-10-15', '1813-02-01', 'RUSSIAN EMPIRE', 38.6, 50.2, 28, 11), ('1827-06-01', '1828-06-01', 'RUSSIAN EMPIRE', 36.2, 52.0, 28, 11), ('1898-11-01', '1913-06-01', 'RUSSIAN EMPIRE', 36.95, 47.75, 28, 11),
    ('1776-12-01', '1777-10-01', 'POLAND–LITHUANIA', 29.85, 49.33, 26, 7), ('1777-01-01', '1777-10-01', 'AUSTRIA', 24.8, 49.35, 24, 8), ('1924-05-01', '1927-07-13', 'SOVIET UNION', 33.7, 59.4, 28, 11)]
FIRST_AGAIN = len(NAMES); NAMES += AGAIN
AUSTRIA_1816 = '2692025'
SKIP = {'Circassia', 'Kazakh Khanate', 'Gibraltar', 'Pyrmont', 'Boundary  Finland-USSR 1917-1940, 1944', 'Граница СССР-Финляндия', 'German Occupation', 'Regency Kingdom of Poland', 'German occupation of Italy', 'Couto Misto'}
# land OpenHistoricalMap leaves wrong, given to a country by hand: (country, from, to, why, [(lon, lat), ...])
import json as _j, os as _o
_P = lambda f, k='polygons': _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), f)))[k]
PATCH = [('Poland', '1500', '1772-09-21', 'the old border east of Lubavitch and Velizh', p) for p in _P('poland1772.json')] + [('Russian Empire', '1500', '1772-09-21', 'the same', p) for p in _P('poland1772.json', 'russia')] + [(n, '1921-03-18', '1939-10-06', 'the border of the Treaty of Riga', p) for n, k in (('Poland', 'polygons'), ('Soviet', 'soviet')) for p in _P('riga1921.json', k)] + [('Latvia', '1921-03-18', '1939-10-06', 'the corner south of Dvinsk', p) for p in _P('latvia1920.json')]
# an outline left open in the data -> the same country's next whole one (what was disputed is its own country over it: Central Lithuania)
INSTEAD = {'2855671': '2855672'}
# dates put right: Hungary's shape of July 1921 is the one it had from the Treaty of Trianon
CIVIL = ('1917-11-07', '1921-03-18')                                        # the Civil War: Russia's land whole underneath, who holds what drawn over it day by day (civil.py), then the borders of the Treaty of Riga
OFF = {'2869933', '2852344', '2854274', '2850854', '2694815', '2957449', '2957452', '2891769', '2959041', '2959042', '2957450', '2851272', '2957566', '2854270', '2958036', '2957458', '2855675', '2855669', '2855670', '2748553', '2748552'}   # (the data's Soviet, Ukrainian, White and Polish states of those years: a few rough shapes, not the war)
DATES = {'2959040': (CIVIL[1], '1921-08-14'), '2848214': (CIVIL[1], '1922-12-30'), '2801387': (CIVIL[1], '1940-07-21'), '2693086': (CIVIL[1], '1923-01-23'), '2692361': ('1908-10-06', '1918-11-11'), '2693464': ('1918-11-11', '1921-01-01'), '2747877': ('1918-11-11', '1920-02-04'), '2747828': ('1918-11-11', '1922-10-01'), '2692711': ('1918-11-11', '1921-11-10'), '2747879': ('1918-10-29', '1918-10-30'), '2747878': ('1918-11-24', '1918-11-25'),
         '2851158': ('1916-09-20', CIVIL[0]), '2691478': ('1920-12-24', '1939-10-06'), '2693462': ('1918-11-11', '1921-11-10'), '2704702': (CIVIL[1], '1940-07-21'), '2704716': ('1939-10-06', '1940-05-18'), '2704709': ('1939-03-22', '1939-10-06'), '2800293': ('1920-01-10', '1944-09-03'), '2748545': ('1840-09-12', '1942-08-30')}   # and those whose next state starts days or weeks later: held until it does
# whose land it was in fact: the borders of a later day hold from an earlier one (the partitions: when the land was taken, not when Poland signed): (area, from, until, as on)
WHEN = [('east', '1772-08-05', '1773-09-18', '1773-09-18'), ('east', '1793-01-23', '1793-09-23', '1793-09-23')]
# the partitions, land taken in one sweep (push.py): from the day on, or ending on it
PUSH = [('1772-08-05', 'after'), ('1793-01-23', 'after'), ('1795-10-24', 'before')]
# land with no state of its own in the data for a while: (relation, name, whose, from, to)
ALSO = [('2851294', 'Soviet', *CIVIL), ('2849498', 'Russian Empire', '1783-04-08', '1792-01-08'), ('2692576', 'Kingdom of Poland', '1867', '1915-08-05'),
        ('2693083', 'Occupied Poland', '1939-10-26', '1941-08-01'), ('2693084', 'Occupied Poland', '1941-08-01', '1945-01-19')]   # (the Kingdom of Poland, Russia's from 1815: its own shade and its border, the owner, Dec 16; its line stood on after 1867)
# Germany from Hitler on, slowly darker (the owner, note 61), and the lands it took whole: (from, until)
NAZI = '#5c505a'; HELD_NAZI = '#8b7d86'; VICHY = '#b0a6ae'      # (one dark family, charcoal: Germany itself; the lands it holds, a step lighter; its puppets, Vichy France and Slovakia, a step more; never a blue like a land at peace: the owner, notes 211, 247, 256, 258, 266)
DARK = {'Germany': ('1933-01-30', '1945-05-08', NAZI), 'Free City of Danzig': ('1939-09-01', '1945-05-08', NAZI), 'Denmark': ('1940-04-09', '1945-05-05', HELD_NAZI), 'Norway': ('1940-04-12', '1945-05-08', HELD_NAZI),
        'Netherlands': ('1940-05-15', '1945-05-05', HELD_NAZI), 'Belgium': ('1940-05-28', '1944-09-03', HELD_NAZI), 'Luxembourg': ('1940-05-11', '1944-09-10', HELD_NAZI)}
COL.update({'Occupied Poland': HELD_NAZI, 'Occupied France': HELD_NAZI, 'Vichy France': VICHY, 'Slovakia': VICHY})
def taken(G, day, shape_of, cut):
    """the lands Germany took, each with its whole border (the data has them inside Germany, or France in one): Poland's part, until the west of it was annexed on 26 October 1939 (from then the General Government, ALSO), and France in two from 25 June 1940, by the line of the armistice"""
    if '1939-10-06' <= day < '1939-10-26' and 'Germany' in G: P = shape_of('2741574'); G['Occupied Poland'] = G['Germany'].intersection(P); G['Germany'] = G['Germany'].difference(P)
    if '1940-06-25' <= day < '1942-11-11' and 'France' in G:
        F = shape_of('2696299'); free = cut(F); G['France'] = G['France'].difference(F); G['Vichy France'] = free; r = F.difference(free); G['Occupied France'] = r.difference(G['Germany']) if day >= '1940-08-02' else r
        if G['France'].area < 3000: del G['France']
    return G
GROUP.update({n + ' occupation zone in Germany': 'Germany' for n in ('American', 'British', 'French', 'Soviet')})
def when(J, area):
    """the list of states [from, to, which] with WHEN applied"""
    for ar, a, b, k in WHEN:
        if ar != area: continue
        J = [q for x, y, n in J for q in ([x, min(y, a), n], [max(x, b), y, n]) if q[0] < q[1]] + [[a, b, k]]; J.sort()
        o = []
        for q in J:
            if o and o[-1][2] == q[2] and o[-1][1] == q[0]: o[-1][1] = q[1]
            else: o.append(q)
        J = o
    return J

PART1 = {'LATVIA': (25.85, 57.1)}                                   # another place in Part 1: he comes to Riga from the east there, past Dvinsk, and in Part 2 he leaves it that way with the town's name on the other side
