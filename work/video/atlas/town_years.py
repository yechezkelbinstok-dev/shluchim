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
    'Peterburg': ('1790', END, 'the Alter Rebbe\'s arrests 1798, 1800; the merchants from Shklov before (CP)'),
    # ---- towns of Chabad chassidim
    'Homel': (BST, END, 'talmidim of the Baal Shem Tov settle there (the Frierdiker Rebbe, in CP Bobruisk); Reb Aizik its rav from 5565'),
    'Bobruisk': (BST, END, 'the same; Reb Boruch Mordechai Ettinger its rav from 5562 (CP)'),
    'Dubrovna': (BST, END, 'the same; the Tzemach Tzedek\'s yeshiva 5604, the Rebbe Rashab\'s factory 5662 (CP)'),
    'Polotzk': ('1760', END, 'Reb Yisroel of Polotzk, talmid of the Maggid; Chabad rabbonim after (CP)'),
    'Shklov': ('1760', END, 'its lomdim, then misnagdim and chassidim both; the Alter Rebbe there 5531 (CP)'),
    'Velizh': (AR, END, 'most of its Jews Chabad; its head knew the Alter Rebbe (CP, and CP on the blood libel)'),
    'Dokshitz': (AR, END, 'chassidim of the Alter Rebbe, until the war (CP)'),
    'Yanovitch': (AR, END, 'the Maharil its rav to 5586; the Tzemach Tzedek\'s yeshiva 5604 (CP)'),
    'Disna': (AR, END, 'chassidim of the Alter Rebbe; two signed the Takanos of 5550 (CP)'),
    'Dvinsk': (AR, END, 'its first rav Reb Zalman Zezmer, chassid of the Alter Rebbe (CP)'),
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
    'Polonne': (BST, '1784', 'the Mochiach, then the Toldos (CP)'),
    'Koretz': ('1760', '1810', 'Reb Pinchos; where the Toldos and the Maggid were first printed, 5540-41 (CP)'),
    'Slavita': ('1791', '1837', 'the press of the Tanya (CP)'),
    'Zhitomir': ('1770', END, 'Reb Zev Wolf, talmid of the Maggid; the Mitteler Rebbe\'s mechutan 5568; the press from 5607 (CP)'),
    'Berditchev': ('1785', END, 'Reb Levi Yitzchok from 5545 (CP); then one of the biggest Jewish towns of Russia (W)'),
    'Breslov': ('1802', '1845', 'Reb Nachman, then Reb Nosson'),
    'Uman': ('1810', END, 'Reb Nachman is buried there (W)'),
    'Slonim': ('1857', END, 'the Slonimer Rebbe; over 10,000 Jews by the end of the century (W)'),
    # ---- other great Jewish towns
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
        **dict.fromkeys('Shklov|Mohilev|Liadi|Polotzk|Slutzk|Pinsk|Grodno|Zhitomir|Berditchev|Tchernigov|Kovno|Bialystok|Orel|Horodok'.split('|'), 1.15)}
ONLY = {k: v[:-1] for k, v in YEARS.items()}
if __name__ == '__main__':
    for k, v in ONLY.items(): assert len(v) % 2 == 0 and all(a < b for a, b in zip(v, v[1:])), k
    print(len(YEARS), 'towns with their years,', len(NONE), 'off')
