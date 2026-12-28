# When each town of Parts 1 and 2 is on the map. The owner, Dec 24 2026 (note 144): "accurately do for each appearing while they mattered so for example if zero lubavitchers or chassidim or it
# wasn't an important Jewish town or whatever in 1820 but it was in 1830 then in 1820 it shouldn't show. And also same about its importance ending."
# town: (from, to[, from, to], why and where it says so). CP = Chabadpedia (the copy in the chabadpedia repo, Dec 24 2026: the town's page, or the page named), V = Vedaata's dated events, W = Wikipedia.
# Where a source says only "in the days of the Alter Rebbe", 1783 is used (he is back in Liozna and the chassidim come to him); "in the days of the Tzemach Tzedek", 1828; "in the days of the Baal
# Shem Tov", 1750. names.py never lets a name pop at these dates: it comes or goes at the next zoom, off the picture, or at a join. A town that is not here is on its map throughout, or in OUT.
AR, TT, BST, END = '1783', '1828', '1750', '9'
ROAD = ('1812-05-01', '1813-01-20')                                    # his road of 1812, and Napoleon's: in Russia proper, where Jews could not live
YEARS = {
    # ---- the Rebbeim's own towns
    'Liadi': ('1800-11-01', END, 'he settles there 14 Menachem Av 5561; CP names no chassidim there before'),
    'Horodok': ('1773', END, 'Reb Mendel Horodoker leads from there after the Maggid, the Alter Rebbe lives there 5541-43; Chabad mashpiim and rabbonim after (CP)'),
    'Haditch': ('1812-12-20', END, 'the Alter Rebbe\'s ohel, Teves 5573'),
    'Piena': ('1812-11-05', '1813-03-01', 'he was nistalek there; nothing after'),
    'Niezhin': ('1827-08-01', END, 'the Mitteler Rebbe\'s ohel, Kislev 5588; Reb Yisroel Noach there after (CP)'),
    'Rostov': ('1888', END, 'Reb Moshe Avigdor Chaikin its rav 5648 (CP); the Rebbe Rashab from 1915'),
    'Leningrad': ('1924-01-26', END, 'the name from 26 January 1924'),
    'Peterburg': ('1790', '1924-01-26', 'the Alter Rebbe\'s arrests 1798, 1800; the merchants from Shklov before (CP)'),
    # ---- towns of Chabad chassidim
    'Homel': (BST, END, 'talmidim of the Baal Shem Tov settle there (the Frierdiker Rebbe, in CP Bobruisk); Reb Aizik its rav from 5565'),
    'Bobruisk': (BST, END, 'the same; Reb Boruch Mordechai Ettinger its rav from 5562 (CP)'),
    'Dubrovna': (BST, END, 'the same; the Tzemach Tzedek\'s yeshiva 5604, the Rebbe Rashab\'s factory 5662 (CP)'),
    'Polotzk': ('1760', END, 'Reb Yisroel of Polotzk, talmid of the Maggid; Chabad rabbonim after (CP)'),
    'Amtchislav': ('0', END, 'Jews there from 1590, 552 on the poll tax of 1765 (Encyclopaedia Judaica); the Purim of Amtchislav, 5604 (CP)'),
    'Smorgon': ('0', END, 'a kehilla from the 17th century, 649 on the poll tax of 1765 (Encyclopaedia Judaica)'),
    'Novardok': ('0', END, '893 on the poll tax of 1765, town and villages (Encyclopaedia Judaica)'),
    'Vilkomir': ('0', END, 'Jews from 1685, 716 in the count of 1766 (Encyclopaedia Judaica)'),
    'Satanov': ('0', END, 'the leading kehilla of Podolye, 1,369 on the poll tax of 1765 (Encyclopaedia Judaica); Reb Yisroel Charif, talmid of the Baal Shem Tov (CP)'),
    'Sharigrad': ('0', END, 'the biggest kehilla of Podolye, 2,210 in 1765; the Toldos its rav to 1748 (Encyclopaedia Judaica)'),
    'Nemirov': ('0', END, '602 on the poll tax of 1765 (Encyclopaedia Judaica); the Toldos its rav 5512 to 5530 (CP)'),
    'Tchernobyl': ('0', END, '695 on the poll tax of 1765; Reb Nochum, the Meor Einayim, there later (Encyclopaedia Judaica)'),
    'Belaya Tzerkov': ('0', END, '1,876 on the poll tax of 1765 with the places around (Encyclopaedia Judaica)'),
    'Shklov': ('1760', END, 'its lomdim, then misnagdim and chassidim both; the Alter Rebbe there 5531 (CP)'),
    'Velizh': (AR, END, 'most of its Jews Chabad; its head knew the Alter Rebbe (CP, and CP on the blood libel)'),
    'Dokshitz': (AR, END, 'chassidim of the Alter Rebbe, until the war (CP)'),
    'Yanovitch': (AR, END, 'the Maharil its rav to 5586; the Tzemach Tzedek\'s yeshiva 5604 (CP)'),
    'Disna': ('1790', END, 'chassidim of the Alter Rebbe; two signed the Takanos of 5550 (CP)'),
    'Dvinsk': (BST, END, 'chassidim there from the Baal Shem Tov\'s time; its first rav Reb Zalman Zezmer, chassid of the Alter Rebbe (CP)'),
    'Nevel': (AR, END, 'made by the Alter Rebbe (CP)'),
    'Bychov': (AR, END, 'chassidim from the beginning of Chabad; his messenger there 5552 (CP)'),
    'Orsha': (AR, END, 'the Alter Rebbe\'s brother Reb Mordechai Posner its rav (CP)'),
    'Rudnia': (AR, END, 'the Alter Rebbe\'s brother Reb Moshe its rav; the train to Lubavitch from the Maharash\'s days (CP)'),
    'Klimovitch': (AR, END, 'three chassidim in the Alter Rebbe\'s days, many in the Maharash\'s (CP)'),
    'Zhlobin': (AR, END, 'Reb Elozor Chaim, of the Alter Rebbe\'s first chassidim; the great wedding 5567; Tomchei Tmimim 5681 (CP)'),
    'Kopust': ('1794', '1866', 'Tzavaas Harivash printed there 1794, the Shulchan Aruch and the Siddur 5574-76 (V, CP); the court of 1866 on is not Lubavitch'),
    'Mohilev': ('1770', END, 'a large community; Chabad asks to build a shul 5582 (CP); the one on the Dniester: the road of 5537'),
    'Kremenchug': ('1812-08-01', END, 'the Mitteler Rebbe there in 5573 (CP); Chabad rabbonim after'),
    'Tchernigov': ('1815', END, 'the whole province becomes Chabad in 5575 (CP, the Mitteler Rebbe); the Chen family its rabbonim 5591-5685'),
    'Surazh': ('1824', END, 'Jews first settle there about then; the Mitteler Rebbe there Sivan 5584 (CP)'),
    'Starodub': (TT, END, 'hundreds of families of the Tzemach Tzedek\'s and the Maharash\'s chassidim (CP)'),
    'Borisov': (TT, END, 'the Tzemach Tzedek\'s kollel (CP)'),
    'Rakshik': (TT, END, 'chassidim of the Tzemach Tzedek (CP)'),
    'Shchedrin': ('1842', END, 'the land bought 5599, the families come 5602 (CP)'),
    'Kharkov': ('1871', END, 'outside the T\'chum; Reb Avrohom Yechezkel Arlozorov its rav from 5631; thousands from 5675 (CP)'),
    'Riga': ('1878', END, 'Reb Yeshaya Berlin settles there about 5638 (CP)'),
    'Yekaterinoslav': ('1880', END, 'Chabad families from about then (CP, people born there); Reb Levik its rav from 5669'),
    'Nikolaev': ('1811', '1834', '1860', END, 'Reb Efraim Zalman Razumna its rav from 5571; the Jews sent out 5594; back by 5622 (CP)'),
    'Poltava': ('1884', END, 'Reb Yaakov Mordechai Bezpalov its rav over thirty years to 5676 (CP)'),
    'Horodishtch': ('1901', '1920', 'a branch of Tomchei Tmimim from 5661 (CP)'),
    'Moscow': (*ROAD, '1865', END, 'Napoleon, 1812; Jews could not live there until the 1860s; Reb Chaim Yaakov Widerwitz rav of the chassidim (CP)'),
    'Kostroma': ('1927-06-12', '1927-08-01', 'the Frierdiker Rebbe sent there, 3 to 13 Tammuz 5687'),
    'Orel': (*ROAD, '1915-05-01', '1918', 'his road of 1812; the Rebbe Rashab\'s first stop in 1915 (V)'),
    # ---- the great chassidim
    'Mezhibuzh': ('0', '1826', 'the Baal Shem Tov, his grandson Reb Boruch, the Apter Rov to 5585 (CP)'),
    'Mezritch': ('1760', '1773', 'the Maggid (CP)'),
    'Rovno': ('1770', '1773', 'the Maggid; the Alter Rebbe writes from there 1770-72 (V)'),
    'Anipoli': ('1770', '1801', 'the Maggid\'s last months and ohel, Reb Zushe to 5560 (CP)'),
    'Polonne': ('0', '1784', 'the Mochiach, then the Toldos from 5530 (CP)'),
    'Koretz': ('1760', '1810', 'Reb Pinchos; where the Toldos and the Maggid were first printed, 5540-41 (CP)'),
    'Slavita': ('1791', '1837', 'the press of the Tanya (CP)'),
    'Zhitomir': ('1770', END, 'Reb Zev Wolf, talmid of the Maggid; the Mitteler Rebbe\'s mechutan 5568; the press from 5607 (CP)'),
    'Berditchev': ('0', END, '1,220 Jews in 1765 (EJ); Reb Levi Yitzchok from 5545 (CP); then one of the biggest Jewish towns of Russia (W)'),
    'Breslov': ('1802', '1845', 'Reb Nachman, then Reb Nosson'),
    'Uman': ('0', END, 'a Jewish town, struck in 1749 and 1768, fairs from 1761 (Encyclopaedia Judaica); Reb Nachman is buried there (W)'),
    'Slonim': ('1857', END, 'the Slonimer Rebbe; over 10,000 Jews by the end of the century (W)'),
    # ---- other great Jewish towns
    'Lemberg': ('0', END, '6,142 Jews in 1765 (EJ)'),
    'Lissa': ('0', '1840', 'the biggest community of Great Poland: 4,989 Jews in 1765; it goes down after 1793 (EJ)'),
    'Pinchov': ('0', '1870', '2,862 Jews with its district in 1765 (EJ)'),
    'Tiktin': ('0', '1850', '2,694 Jews with its villages in 1765 (EJ)'),
    'Dubno': ('0', END, '1,923 Jews in 1765 (EJ)'),
    'Zamoshtch': ('0', END, '1,905 Jews with its district in 1765 (EJ)'),
    'Ostroh': ('0', END, '1,777 Jews in 1765 (JE) (EJ)'),
    'Lutzk': ('0', END, '1,083 Jews in 1765 (EJ)'),
    'Kalish': ('0', END, '809 Jews in 1765, one of the oldest communities of Poland (EJ)'),
    'Birzh': ('0', END, '1,040 Jews in 1760 (EJ)'),
    'Keidan': ('0', END, 'a head community of the Council of Lithuania, 501 taxpayers in 1766 (EJ)'),
    'Mitau': ('1780', END, '642 Jewish men in 1797, the chief community of Courland (EJ)'),
    'Cleveland': ('1900', END, '90,000 to 100,000 Jews when the immigration ended (EJ)'),
    'Pittsburgh': ('1905', END, '60,000 Jews in 1925 (EJ)'),
    'Detroit': ('1915', END, '35,000 Jews in 1920; the Frierdiker Rebbe there in 1930 (CP) (EJ)'),
    'Kiev': ('1794', '1830', '1861', END, 'Jews forbidden before 1794 and from 1827 to 5621 (CP, W)'),
    'Warsaw': ('1795', END, 'few Jews allowed there before the partitions; then the biggest community of all'),
    'Bialystok': ('1800', END, 'more than half Jewish from the start of the 19th century (W)'),
    'Kovno': ('1864', END, 'Jews kept to Slobodka across the river before; Reb Yitzchok Elchonon, then the yeshivos'),
    'Posen': ('0', '1838', 'Reb Akiva Eiger to 5597'),
    'Brody': ('0', '1880', 'the Kloiz, the cherem of 1772; it goes down when its free trade ends, 1880'),
    'Prague': ('0', '1840', '1930', END, 'the Noda B\'Yehuda; the Frierdiker Rebbe there in the 1930s (V)'),
    'Königsberg': ('1825', '1826', '1857', END, 'the Mitteler Rebbe there 1825 (V); Reb Yisroel Salanter, and on the Rebbeim\'s way abroad (V)'),
    'Berlin': ('1885', END, 'the Rebbe Rashab there from 1885 (V)'),
    'Ponevezh': ('1905', END, 'the yeshiva (W)'),
    'Kaminetz': ('1756', '1760', 'the Frankists\' disputation, 1757 (W)'),
    'Nizhny Novgorod': ('1930', END, 'chassidim sent into exile there (V)'),
    'Pskov': ('1843-01-01', '1844', 'on the Tzemach Tzedek\'s road to Peterburg'),
    # ---- the road of 1812
    **{n: (*ROAD, 'the road of 1812') for n in 'Krasne Smolensk Dorogobuzh Vyazma Mozhaisk Vladimir Riazan Sapozhok Tambov Yeletz Livni Kursk'.split()},
}
NONE = {'Babinovitch', 'Danzig', 'Shavel', 'Helsingfors'}                # on the old map, with nothing in Chabadpedia or Vedaata and never one of the great communities: off the film
# how big its name is, from when: the small size of any town, or that of a Chabad town
WEIGHT = {'Kremenchug': '1812-08-01', 'Shklov': '1772', 'Poltava': '1884', 'Homel': '1805', 'Niezhin': '1827-08-01', 'Bobruisk': '1802', 'Dvinsk': AR, 'Velizh': AR, 'Borisov': TT, 'Mohilev': '1813', 'Tchernigov': '1815',
    'Starodub': TT, 'Kharkov': '1915', 'Kopust': '1814', 'Mezhibuzh': '0', 'Rovno': '1770', 'Yekaterinoslav': '1909', 'Nikolaev': '1890'}   # (Reb Levik; Reb Meir Shlomo Yanovsky)
# How near the map has to be (pixels to a kilometer) for a town to have its name: in the wide views only the main towns, the smaller ones close up (the owner, notes 142, 144, 157). His own stops always have theirs.
NEAR = {**dict.fromkeys('Rudnia|Yanovitch|Velizh|Dokshitz|Disna|Bychov|Zhlobin|Klimovitch|Horodishtch|Shchedrin|Borisov|Dubrovna|Orsha|Kopust|Koretz|Slavita|Anipoli|Slonim|Ponevezh|Rakshik|Starodub|Surazh|Uman|Posen|Breslov|Brody|Kaminetz|Tulchin|Pskov'.split('|'), 1.7),
        **dict.fromkeys('Shklov|Mohilev|Liadi|Polotzk|Slutzk|Pinsk|Grodno|Zhitomir|Berditchev|Tchernigov|Kovno|Bialystok|Orel|Horodok'.split('|'), 1.15),
        **dict.fromkeys('Migdal Eder|Kever Rochel|Mikveh Yisroel|Motza|Bnei Brak|Lod|Rechovos|Petach Tikva|Yaffo|Yericho|Beis She’an|Shechem|Akko|Meron|Rishon LeTzion|Beis Lechem|Aza'.split('|'), 4.5), **dict.fromkeys('Chevron|Tzfas|Teveria|Chaifa|Tel Aviv|Be’er Sheva'.split('|'), 1.9)}
# The sizes, by the year (the owner, notes 166, 170, 183, 203; the list as sent to them is in FILM_CORRECTIONS.md): BIG only the town the Rebbe of the time led from; MID the great communities, and where he lived; the towns of
# Chabad chassidim ('chabad', WEIGHT above) under those, by how much they were to Chabad and not by how big (note 204; pages of Chabadpedia that link to each: Vitebsk 208, Vilna 181, Kremenchug 174, Nevel 158, Nikolaev 129, Kharkov 126, Minsk 103, Shklov 90, Homel 88, Bobruisk 46, Dokshitz 45, Poltava 45), a little bolder than any other town. town: [(from, look)], in order.
B, M, S_ = 'hq', 'mid', 'chabad'
SIZE = {'Mezhibuzh': [('0', B), ('1760-05-21', S_)], 'Mezritch': [('0', 'town'), ('1760-05-21', B), ('1772-12-15', S_)], 'Horodok': [('0', 'town'), ('1772-12-15', B), ('1777-03-01', S_)],
        'Liozna': [('0', M), ('1778-06-01', B), ('1801-07-24', S_)], 'Liadi': [('0', S_), ('1801-07-24', B), ('1812-12-27', S_)], 'Lubavitch': [('0', S_), ('1813-09-13', B), ('1915-10-24', M)],
        'Rostov': [('0', S_), ('1915-11-03', B), ('1924-06-05', M)], 'Peterburg': [('0', M)], 'Leningrad': [('0', M), ('1924-06-05', B), ('1927-10-21', M)], 'Riga': [('0', S_), ('1920', M), ('1927-10-21', B), ('1933-08-22', M), ('1939-12-16', B), ('1940-03-06', M)],
        'Warsaw': [('0', M), ('1933-08-22', B), ('1935-07-02', M), ('1939-09-05', B), ('1939-12-16', M)], 'Otvotsk': [('0', 'town'), ('1935-07-02', B), ('1939-09-05', S_)], 'New York': [('0', M), ('1940-03-19', B)],
        'Vitebsk': [('0', M)], 'Vilna': [('0', M)], 'Minsk': [('0', S_)], 'Shklov': [('0', S_)], 'Nevel': [('0', S_), ('1790', M)], 'Moscow': [('0', M)], 'Haditch': [('0', 'town'), ('1812-12-27', M)], 'Niezhin': [('0', 'town'), ('1827-11-28', M)],
        'Kremenchug': [('0', 'town'), ('1812-08-01', M)], 'Nikolaev': [('0', 'town'), ('1890', S_), ('1902-04-18', M)], 'Yekaterinoslav': [('0', 'town'), ('1909', M)], 'Kostroma': [('0', M)], 'Yerushalayim': [('0', M)], 'Chicago': [('0', M)], 'Paris': [('0', M)],
        'Polotzk': [('0', S_)], 'Dokshitz': [('0', S_)], 'Yanovitch': [('0', S_)], 'Disna': [('0', S_)], 'Dubrovna': [('0', S_)], 'Shchedrin': [('0', S_)], 'Rakshik': [('0', S_)], 'Rudnia': [('0', S_)], 'Zhlobin': [('0', S_)], 'Bychov': [('0', S_)], 'Klimovitch': [('0', S_)],
        'Chevron': [('0', S_)], 'Tzfas': [('0', S_)], 'Teveria': [('0', S_)]}
SIZE |= {k: [('0', 'town'), (v, S_)] for k, v in WEIGHT.items() if k not in SIZE}
def look(n, day):
    """how big a town's name is on a day"""
    return [v for d, v in SIZE.get(n, [('0', 'town')]) if d <= day][-1]
ONLY = {k: v[:-1] for k, v in YEARS.items()}
if __name__ == '__main__':
    for k, v in ONLY.items(): assert len(v) % 2 == 0 and all(a < b for a, b in zip(v, v[1:])), k
    print(len(YEARS), 'towns with their years,', len(NONE), 'off')
