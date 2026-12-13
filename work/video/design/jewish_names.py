# Town names on the history maps as Yidden called them (the Yiddish / chassidic spelling of the seforim and letters), not the
# Russian or Polish state names. Only for Eastern Europe (so Petersburg, Virginia stays as it is). Where the Jewish name is the
# same word, the spelling follows the Hebrew sources (e.g. the 1812 route's קראסנע, יעליץ, פייענא).
JEWISH = {
    'Petersburg': 'Peterburg', 'St Petersburg': 'Peterburg', 'Saint Petersburg': 'Peterburg',
    'Warsaw': 'Varsha', 'Moscow': 'Moskva', 'Kopys': 'Kopust', 'Mstislavl': 'Amtchislav',
    'Polotsk': 'Polotzk', 'Slutsk': 'Slutzk', 'Lutsk': 'Lutzk', 'Korets': 'Koretz', 'Kremenets': 'Kremenitz',
    'Kamenets': 'Kaminetz', 'Rechitsa': 'Rechitza', 'Yanovichi': 'Yanovitch', 'Babinovichi': 'Babinovitch',
    'Chernigov': 'Tchernigov', 'Otwock': 'Otvotsk', 'Nezhin': 'Niezhin', 'Ekaterinoslav': 'Yekaterinoslav',
    # the 1812 route (Hebrew spellings of the route record)
    'Krasny': 'Krasne', 'Mozhaysk': 'Mozhaisk', 'Ryazan': 'Riazan', 'Yelets': 'Yeletz', 'Livny': 'Livni', 'Pena': 'Piena',
}
def jewish(name, lon=None, lat=None):
    if lon is not None and not (14 < lon < 60 and 40 < lat < 70): return name
    return JEWISH.get(name, name)
