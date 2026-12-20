# Town names on the history maps as Yidden called them (the Yiddish / chassidic spelling of the seforim and letters), not the
# Russian or Polish state names. Only for Eastern Europe (so Petersburg, Virginia stays as it is). Where the Jewish name is the
# same word, the spelling follows the Hebrew sources (e.g. the 1812 route's קראסנע, יעליץ, פייענא).
# The owner's test (Dec 13): the name chassidim use today when they speak of it in English. They say Warsaw, so Warsaw
# stays Warsaw (not Varsha); they say Otvotsk.
JEWISH = {
    'Petersburg': 'Peterburg', 'St Petersburg': 'Peterburg', 'Saint Petersburg': 'Peterburg',
    # (Moscow, as chassidim say it in English: the owner, Dec 20, "Moscow"; maps built with Moskva get it back by name)
    'Moskva': 'Moscow', 'Kopys': 'Kopust', 'Mstislavl': 'Amtchislav',
    # (the owner, Dec 20: Breslov, not Bratslav)
    'Bratslav': 'Breslov', 'Bracław': 'Breslov',
    # (the owner, Dec 20: Posen in every piece, the Alter Rebbe's too)
    'Poznan': 'Posen', 'Poznań': 'Posen',
    'Polotsk': 'Polotzk', 'Slutsk': 'Slutzk', 'Lutsk': 'Lutzk', 'Korets': 'Koretz', 'Kremenets': 'Kremenitz',
    'Kamenets': 'Kaminetz', 'Rechitsa': 'Rechitza', 'Yanovichi': 'Yanovitch', 'Babinovichi': 'Babinovitch',
    'Chernigov': 'Tchernigov', 'Otwock': 'Otvotsk', 'Nezhin': 'Niezhin', 'Ekaterinoslav': 'Yekaterinoslav',
    # the 1812 route (Hebrew spellings of the route record)
    'Krasny': 'Krasne', 'Mozhaysk': 'Mozhaisk', 'Ryazan': 'Riazan', 'Yelets': 'Yeletz', 'Livny': 'Livni', 'Pena': 'Piena',
}
def jewish(name, lon=None, lat=None):
    if lon is not None and not (14 < lon < 60 and 40 < lat < 70): return name
    return JEWISH.get(name, name)
