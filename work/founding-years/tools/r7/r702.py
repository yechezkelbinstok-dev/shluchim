# Round 7, batch 2 (Dec 10): Napoli, the Chisinau airport house, Cascais, and The Rebbe's Impact years matched by hand
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
def put(i, year, how, confidence, src, note, heb=None):
    base = fy[i]
    e = copy.deepcopy(base)
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    before = ("Before: no year (" + (base.get('confidence') or 'no entry') + "). " + (base.get('note') or '')).strip()
    e['note'] = note + " " + before
    if heb: e['hebrewYear'] = heb
    out[i] = e

put('7106206', 2016, 'news', 'medium', 'https://collive.com/jewish-center-of-amalfi-coast-needs-a-home/',
    "COLlive, 9 Oct 2020 (read Dec 10 through Firecrawl, the quote checked on the page): 'Rabbi Yisroel and Chana Piha "
    "have been running JCAC – The Jewish Center of Amalfi coast for the past 4 years', so from about 2016. The same couple "
    "runs Chabad of Napoli & South Italy (Naples, Capri, Sorrento, the Amalfi coast). Medium: counted back, and under the "
    "older name. The Rebbe's Impact has the Pihas' couple record as 2025 (the year of the chabad.org listing).")
put('extra-moldova-airport', 2022, 'news', 'high',
    'https://chabadinfo.com/news/europe/chabad-of-moldova-establishes-a-permanent-chabad-presence-at-chisinau-international-airport/',
    "ChabadInfo, 12 Sep 2022 (read Dec 10 through Firecrawl, the quote checked on the page): 'Chabad of Moldova "
    "established a Permanent Chabad Presence at Chișinău International Airport ... After months of discussions, the "
    "government approved the Jewish community in the country to establish the Chabad house at the international airport "
    "... The stand will be operated by Rabbi Shmuel Zalmanov'. A report of the time.")
put('2324367', 2013, 'stated', 'medium', 'https://portuguesejewishnews.com/chabad-portugal/',
    "The Portuguese Jewish News, 4 Feb 2022 (read Dec 10 through Firecrawl, the quote checked on the page), on Chabad "
    "Portugal (the Rosenfelds, from 2010, first in a rented apartment, with classes in Lisbon, Porto, Cascais and "
    "elsewhere): 'Starting in 2013, Chabad's activities gained more permanence, with activities now based in a beautiful "
    "Villa in Cascais'; the Avner Cohen Casa Chabad was built there in 2019-20. So the Cascais house from 2013; its "
    "chabad.org listing went up Oct 9 2013. Medium: the article is about Chabad Portugal as a whole. The Rebbe's Impact "
    "has the Zayantzes, its present couple, from 2025.")

put('extra-fr-aix', 1986, 'stated', 'high', 'https://www.loubavitch-aix.fr/a-propos/',
    "Its own site, loubavitch-aix.fr, 'À propos' (read Dec 10 through Firecrawl, the quote checked on the page): 'Rav "
    "Asher devient délégué du Rabbi de Loubavitch pour la ville d'Aix-en-Provence. Depuis 1986, il est au service de la "
    "Communauté du Pays d'Aix' (Rabbi Asher Geribi became the Rebbe's emissary for Aix; since 1986 he has served the "
    "community of the Pays d'Aix). Found by a Firecrawl research agent (Dec 10).")
put('extra-fr-neuilly-plaisance', 2019, 'news', 'high',
    'https://www.lubavitch.com/photo_gallery/new-center-neuilly-plaisance-france-shalom-dovber-and-rachel-journo/',
    "Lubavitch.com, 14 Apr 2019 (read Dec 10 through Firecrawl, the quote checked on the page): 'New Center: "
    "Neuilly-Plaisance, France, Shalom Dovber and Rachel Journo ... New Chabad center opens in Neuilly-Plaisance, France! "
    "Welcome, Rabbi Shalom Dovber and Rachel Journo!' A report of the time. (The Rebbe's Impact has the Journos' couple "
    "record as 2017.) Found by a Firecrawl research agent (Dec 10).")

TRI = ("The Rebbe's Impact (therebbesimpact.com; its Chabad Center and Shliach records come from Merkos's lists; owner, "
       "Dec 7: 'use that when there isn't currently a better source'), matched by hand Dec 10: ")
END = " Low (owner, Dec 10: 'I think it should probably be low if it's from that website'; it was medium) until a source from the time turns up."
def tri(i, year, rec, why):
    put(i, year, 'list', 'low', 'https://therebbesimpact.com/', TRI + rec + " gives " + str(year) + ". " + why + END)
C = lambda t: "its 'Chabad Center' record '" + t + "'"
S = lambda t: "the couple record '" + t + "'"
# France, Russia, North America
tri('118968', 2001, C("Beth 'Habad"), "At the listing's own place (0.1 km); the couple record of Rabbi Levy Yitzchok and Nehama Gurewitz gives 2001 too.")
tri('118463', 1982, S('Yossef & Sonya Abrahami'), "The director's own couple record, placed at Épinay; his only other listing is a boys' school.")
tri('118970', 1981, S('Moshe & Malka Sarfati'), "The director's own couple record, at Les Lilas (0.3 km); his only listing.")
tri('117840', 1980, S('Peretz & Azizah Partouche'), "The director's own couple record, at Montpellier; his only listing. Inside what was known (by 1996). His son's couple record is 2024.")
tri('117837', 1986, S('Eliahou & Adina Dahan'), "The director's own couple record, at Lille. Inside what was known (Rabbi Dahan the emissary in Lille by about Chanukah 1988). His other Lille listings are a day camp and the synagogue listed in 2012, which stay without a year.")
tri('117791', 1980, C('Chabad Lubavitch Hamilton'), "The house's own name. Inside what was known (by 1984). The present couple, the Rosenfelds, came in 2007.")
tri('118409', 1992, C('Congregation Lubavitch'), "The house's own name, in Ottawa; the couple record of Rabbi Yehoshua and Rivka Cyril Botnick gives 1991.")
tri('155891', 2003, S('Yitzchok & Pessy Gurevitz'), "The director's own couple record; his only listing. Its 'Chabad Center' record 'Lubavitch of Northwest Philadelphia' gives 2004, the year its chabad.org listing went up; the couple's year is used (owner: a place's year is its first Chabad rabbi's).")
tri('7056188', 2022, S('Reuven & Naomi Sverdlov'), "The director's own couple record, at the listing's place; his only listing.")
tri('119567', 1996, S('Yeshaya & Sara Shafit'), "The director's own couple record; his only listing (7kanal: he has lived in Russia since 1996).")
tri('2638778', 2014, S('Aizik & Blumi Rosenfeld'), "The director's own couple record, in Moscow; his only listing.")
tri('1221153', 2010, C('Beth Loubavitch de Cergy Pontoise'), "The house's own name.")
tri('extra-fr-nanterre', 2011, S('David & Chaya Moussia Berouria Naccache'), "The delegate's own couple record, at Nanterre.")
tri('extra-fr-fresnes', 2010, S('Yonathan & Haya Bokobza'), "The delegate's own couple record, by Fresnes.")
tri('extra-fr-ermont', 2010, S('Chalom & Haya Bensoussan'), "The delegate's own couple record, at Ermont.")
tri('extra-fr-aubagne', 2010, S('Moshe Maimon & Liora Rahel Farouz'), "The director's own couple record, at Aubagne (0.2 km).")
tri('extra-fr-annemasse', 2015, S('David Ylan & Rachel M. Mushkah Szmul'), "The rabbi's own couple record, at Annemasse. Le Messager (2021): at its head since 2016.")
tri('7025746', 2025, S('Menahem Mendel & Shlomit Atlan'), "The director's own couple record, in Rennes; his only listing.")
# Rest of the world
tri('6257747', 2023, S('Moishe & Michal Brand'), "The director's own couple record, at Pilar; his only listing. Inside what was known (by 2024).")
tri('1197391', 2009, C('Chabad of Cheltenham'), "The house's own name.")
tri('4457348', 2019, S('Nochum & Shterny Bernstein'), "The director's own couple record; his only listing.")
tri('5802562', 2022, C('Chabad of Nonthaburi - Nichada Thani'), "The house's own name.")
# Israel
I = [
 ('6597592', 2022, 'Moishy & Miri Yeruslavski'), ('6601971', 2023, 'Yosef Yitzchak & Shaina Lipsh'),
 ('6435123', 2023, 'Avraham & Hana Vilhelm'), ('7029719', 2025, 'Yosef & Riki Farkash'),
 ('6740894', 2025, 'Arel Yehuda & Chana Rochel Vardi'), ('extra-il-netanya-ramat-chen', 2009, 'Shalom & Ruth Attal'),
 ('4619113', 2020, 'Chaim & Ofra Tverya'), ('5702056', 2017, 'Levi Yitzchok & Yochi Kantor'),
 ('6430819', 2024, 'Chanan & Lea Belinov'), ('6530832', 2023, 'Naor & Eti Matar'), ('6590988', 2024, 'Yoel & Tzivya Beer'),
 ('6653333', 2024, 'Binyamin & Bracha Cohen'), ('6660617', 2024, 'Menachem Mendel & Malky Bloch'),
 ('6668437', 2024, 'Menachem Mendel & Chana Lea Dekel'), ('6669430', 2024, 'Mordechai & Aliza Gabay'),
 ('6675499', 2021, 'Shlomo & Chaya Mushka Shoshan'), ('6681948', 2023, 'Levi Yitzchak & Tamar Tamam'),
 ('6693094', 2024, 'Moshe & Mushka Karasik'), ('6706826', 2024, 'Mendy & Rivka Laufer'), ('6773776', 2024, 'Shay & Ester Gudi'),
 ('6782332', 2025, 'Shmuel & Dalya Sidicaro'), ('6872266', 2025, 'Shmuel & Zahavy Kubytchek'), ('6984932', 2025, 'Israel & Chana Blau'),
 ('7041482', 2022, 'Natan & Feiga Cohen'), ('7056161', 2025, 'Binyamin & Miriam Cohen Suchayek'),
 ('7083450', 2023, 'Rafael Hay & Ester Yehudit Cohen'), ('7117453', 2023, 'Amir & Chana Rahaman Pur'),
 ('extra-il-aminadav', 2012, 'Menachem & Chaya Mushka Weber'), ('6151096', 2020, 'Mordechai & Sara Presman'),
 ('6206902', 2023, 'Baruch & Dvora Lea Blau'), ('590142', 2004, 'Binyamin Meir & Chana Kali'),
 ('118100', 1989, 'Shabtai & Esther Michaeli'), ('119180', 1987, 'Boruch Boaz & Raizy Jurkowicz'),
 ('118448', 1979, 'Shimon & Frada Bekerman'),
]
for i, y, t in I:
    tri(i, y, S(t), "The director's own couple record, at the listing's place; his only listing.")
tri('6094347', 2023, S('Menahem Mendel & Chaya Mushka Slonim'), "The director's own couple record (his wife's name too); a namesake couple is 2024.")
tri('5269007', 2021, S('Menachem Mendel & Rivka Mishulovin'), "The director's own couple record (his wife's name too), at Migdal HaEmek; a namesake couple (Mushka) is Moshav Ganot's.")
tri('6496734', 2024, S('Menachem Mendel & Mushka Mishulovin'), "The director's own couple record (his wife's name too), at Moshav Ganot (0.1 km).")
tri('617194', 2007, S('Shneur Zalman & Chana Lieberman'), "The director's own couple record, at Ashkelon; his other listing is Chabad of Ashkelon, his father's house.")
tri('118172', 1980, S('Amram & Tzionah Shatel'), "The first director's couple record; his son Menachem Mendel's is 2021 (owner: a place's year is its first Chabad rabbi's).")
tri('118111', 1982, S('David & Devorah Vaknin'), "The first director's couple record; the other couples listed there are 2000, 2011, 2014 and 2015.")
tri('1957990', 2012, S('Chmouel & Yardena Bokobza'), "The first director's couple record; the second couple, the Saadouns, 2018.")
tri('118130', 1977, C('Chabad of Safsufa'), "The house's own name, at the listing's place (0.3 km).")
tri('2452524', 2019, C('Chavatzelet Kaplan Chabad House'), "The house's own name. The Mechanics' couple record is 2013.")
tri('5834409', 2010, C('Bet Chabad Smadar'), "The house's own name. The present couple, the Vaknins, 2022.")
tri('3100761', 2015, C('Chabad of Nitsa'), "The house's own name; the first director's couple record (Meir Shlomo & Menucha Glitsenstein) gives 2015 too.")
tri('7415354', 2015, C('Chabad of Hadera for the French Community'), "The house (its French-speaking house in Hadera); the director's couple record (Meir & Dvora Haiun) gives 2015 too.")
print(json.dumps(out, ensure_ascii=False, indent=1))
