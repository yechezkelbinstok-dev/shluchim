# Batch w-01 (Dec 9): the world outside the US, Canada and Israel, after the owner's "WHY IS YOUR PROGRESS SO SHIT ...
# FIND ANYTHING". Firecrawl research agents over each country's untouched listings, every quote they returned read
# again on its page before use; plus what was found by hand.
#   python3 -I work/founding-years/world/w01.py  -> work/founding-years/batches/w-01.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, rng, keep, who, listed, dump, F

DER = 'https://derher.org/wp-content/uploads/61-Tishrei-5778-05.pdf'
DER_N = (f"A Chassidisher Derher, Tishrei 5778, 'The Building of an Empire – Chabad's Revolution in Morocco' ({DER}, "
         "based on Toldos Chabad B'Morocco) " + F + ": 'Within a few months, by the beginning of Sivan 5710, Reb Michoel "
         "was in Meknes, Morocco' (Sivan 5710 is May-June 1950); 'As soon as he arrived, he went about establishing a "
         "yeshiva, with the help of Harav Baruch Toledano'; 'the central yeshivos and schools in the big cities, like "
         "Casablanca and Meknes'.")

B = dict([
    e('119549', 1950, 'stated', DER, 'low',
      DER_N + " Taken to be where this Talmud Torah began: Lubavitch's schools in Meknes, the first in Morocco, date "
      "from Rabbi Michoel Lipsker's arrival. " + listed('119549') + " LOW (the article does not name this Talmud Torah; "
      "continuity to the 2004 listing is assumed).", [who('Rabbi Michoel Lipsker', 'founder', 1950)], hebrewYear=5710),
    e('119546', 1950, 'stated', DER, 'low',
      DER_N + " Lubavitch in Meknes begins with Rabbi Michoel Lipsker's arrival. " + listed('119546') +
      " LOW (the article does not name a Beth Habad; continuity to the 2004 listing is assumed).",
      [who('Rabbi Michoel Lipsker', 'founder', 1950)], hebrewYear=5710),
    # ---- South Africa (agent run, Dec 9; every quote re-read on its page or found verbatim by a search)
    e('117955', 1979, 'stated', 'https://torahacademy.co.za/our-leadership/', 'high',
      "The Torah Academy's own site, 'Our Leadership' (https://torahacademy.co.za/our-leadership/) " + F + ": 'Rabbi "
      "Mendel Lipskar, Chairman of Lubavitch Foundation of Southern Africa, established Torah Academy in 1979.' " +
      listed('117955') + " HIGH (its own site).", [who('Rabbi Mendel Lipskar', 'founder', 1979)]),
    e('117869', 1976, 'stated', 'https://www.chabad.org/news/article_cdo/aid/3934557', 'medium',
      "Chabad.org News, 12 Feb 2018, 'With Cape Town Facing Drought, a Time for Conservation and Prayer' "
      "(https://www.chabad.org/news/article_cdo/aid/3934557) " + F + ": 'says Rabbi Mendel Popack, who founded Chabad "
      "Centre of Cape Town in 1976.' " + listed('117869') + " MEDIUM (one later source).",
      [who('Rabbi Mendel Popack', 'founder', 1976)]),
    e('117870', 1984, 'stated', 'https://crownheights.info/chabad-news/726405/', 'high',
      "CrownHeights.info, 'My Encounter With the Late King Goodwill Zwelithini' (https://crownheights.info/chabad-news/"
      "726405/), Rabbi Alex Carlebach's own account " + F + ": 'Chabad of Lyndhurst was established Pesach 1984.' " +
      listed('117870') + " HIGH (the founder's own words).", [who('Rabbi Alex Carlebach', 'founder', 1984)],
      date='1984-04'),
    e('117871', 1983, 'stated', 'https://en.wikipedia.org/wiki/Lubavitch_Yeshiva_Gedolah_of_Johannesburg', 'medium',
      "Wikipedia, 'Lubavitch Yeshiva Gedolah of Johannesburg' " + F + ": 'It was established by the Lubavitcher Rebbe "
      "in 1983'. The yeshiva's own site says only 'over forty years ago'. " + listed('117871') + " MEDIUM (one "
      "secondary source, agreeing with its own 'over forty years')."),
    e('117873', 1982, 'stated', 'https://www.chabadofsandton.co.za/our-story', 'high',
      "Chabad of Sandton's own site, 'Our Story' (https://www.chabadofsandton.co.za/our-story) " + F + ": 'It was 1982 "
      "when Rabbi Yossie & Raisy Hecht began shul services in the garage in their home in Gallo Manor.' " +
      listed('117873') + " HIGH (its own site).",
      [who('Rabbi Yossie Hecht', 'founder', 1982), who('Raisy Hecht', 'founder', 1982)]),
    e('2021915', 2007, 'stated', 'https://www.hamaor.co.za/', 'high',
      "The Hama'or Centre's own site (https://www.hamaor.co.za/) " + F + ": 'Hama'or Centre was established in 2007 "
      "in the main centre of the observant Jewish community in Johannesburg'. " + listed('2021915') +
      " HIGH (its own site)."),
    e('6827426', 2024, 'stated', 'https://www.sajr.co.za/stellenbosch-campus-rabbi-caters-for-growing-jewish-presence/',
      'high', "SA Jewish Report, 8 Aug 2024, 'Stellenbosch campus rabbi caters for growing Jewish presence' "
      "(https://www.sajr.co.za/stellenbosch-campus-rabbi-caters-for-growing-jewish-presence/) " + F + ": Rabbi "
      "Chananyah and Eliana Duthie, 'having arrived in Cape Town three months ago, they will only be made official on "
      "campus in the new year'; before them the Goldmans of Chabad on Campus Cape Town 'have been going to Stellenbosch "
      "once a week since 2017'. So the resident couple began about May 2024. " + listed('6827426') +
      " HIGH (a report of the time).",
      [who('Rabbi Chananyah Duthie', 'founder', 2024), who('Eliana Duthie', 'founder', 2024)], date='2024-05'),
    e('6751894', 2024, 'stated', 'https://www.sajr.co.za/stellenbosch-campus-rabbi-caters-for-growing-jewish-presence/',
      'medium', "SA Jewish Report, 8 Aug 2024 " + F + ": the Duthies arrived about May 2024 as Stellenbosch's campus "
      "couple; the Goldmans had come from Cape Town 'once a week since 2017'. Taken to be the same Chabad on Campus "
      "Stellenbosch as 6827426 (two listings). " + listed('6751894') + " MEDIUM (which listing is whose is inferred)."),
    e('1933916', None, 'listing', 'https://www.chabad.org/jewish-centers/1933916', 'fallback',
      "No start year found. SA Jewish Report, 27 Nov 2025 (https://www.sajr.co.za/new-chassidim-shul-true-to-decades-old-"
      "foundations/) " + F + ": the original Chassidim shul (Yeoville, 1930s; Harrow Road from 1963) closed decades "
      "ago, and a new one opened at the HOD Centre, Orchards, on 23 Nov 2025. This listing went up Aug 16 2012, so it "
      "is neither. " + listed('1933916') + " Fallback (no year; the listing date kept).", listed='2012-08-16'),
    # ---- Australia
    e('119912', 1979, 'stated', 'https://kollelmenachem.com.au/about-us1.html', 'high',
      "Kollel Menachem's own site, 'About Us' (https://kollelmenachem.com.au/about-us1.html) " + F + ": 'The Kollel "
      "was established under the auspices of the Lubavitcher Rebbe in 1979'. " + listed('119912') +
      " HIGH (its own site)."),
    e('118847', 1956, 'stated', 'https://www.chinuchoffice.org/media/pdf/997/vFfh9976117.pdf', 'medium',
      "Merkos L'Inyonei Chinuch's directory of Chabad schools, 2017-18 (https://www.chinuchoffice.org/media/pdf/997/"
      "vFfh9976117.pdf) " + F + ": 'Beth Rivkah Primary School ... 14-20 Balaclava Road E. St. Kilda ... Founded 1956'. "
      + listed('118847') + " MEDIUM (Merkos's record)."),
    e('119121', 1994, 'stated', 'https://www.chinuchoffice.org/media/pdf/1114/WRqC11144199.pdf', 'medium',
      "Merkos L'Inyonei Chinuch's directory, 2019-20 (https://www.chinuchoffice.org/media/pdf/1114/WRqC11144199.pdf) " +
      F + ": 'Chabad Creche Malvern, 353 Glenferrie Rd ... Founded: 1994'. " + listed('119121') +
      " MEDIUM (Merkos's record)."),
    e('615248', 2008, 'stated', 'https://ganeinu.com.au/latest-news/', 'low',
      "Ganeinu's own site (https://ganeinu.com.au/latest-news/) " + F + ": 'an early learning centre based in St Ives ... "
      "established in the community since 2008, initially in Killeaton Street and now in our new location in College "
      "Crescent'. But Merkos's directories (2019-20 and 2023-24, https://www.chinuchoffice.org/media/pdf/1267/"
      "szkh12671837.pdf) give 'Founded: 1996'. " + listed('615248') + " LOW (its own 2008 kept; the records disagree)."),
    e('6519359', 2024, 'news', 'https://collive.com/first-tanya-printed-in-double-bay-australia/', 'high',
      "COLlive, 23 Dec 2024 (https://collive.com/first-tanya-printed-in-double-bay-australia/) " + F + ": 'This "
      "milestone also marked the opening of Nitzutz, a new moisod ... under the visionary leadership of Rabbi Mendy "
      "Berger.' Its own site (https://www.nitzutz.org/): 'a Sydney charity founded in 2024'. " + listed('6519359') +
      " HIGH (a report of the time and its own site).", [who('Rabbi Mendy Berger', 'founder', 2024)], date='2024-12'),
    e('117754', 1987, 'stated', 'https://www.chabad.org/news/article_cdo/aid/7662757', 'medium',
      "Chabad.org News (https://www.chabad.org/news/article_cdo/aid/7662757) " + F + ": 'Rabbi Yehoram Ulman, director "
      "of Chabad of Bondi ... founded the center with his wife, Shternie, in 1987.' This listing (FREE of Bondi Beach) "
      "lists the Ulmans, so it is their center. (F.R.E.E. itself, the parent body, was founded in 1969 in New York.) " +
      listed('117754') + " MEDIUM (one later source).",
      [who('Rabbi Yehoram Ulman', 'founder', 1987), who('Shternie Ulman', 'founder', 1987)]),
    e('117776', 1980, 'stated', 'https://crownheights.info/shlichus/389736/new-jewish-community-center-dedicated-in-melbourne/',
      'high', "CrownHeights.info, 'New Jewish Community Center Dedicated in Melbourne' (https://crownheights.info/"
      "shlichus/389736/) " + F + ": 'The synagogue had its origins in a tiny room of the Yeshivah Centre in 1980, "
      "catering to the religious needs of their newly arrived fellow Soviet Jews'. The Australian Kaddish Service "
      "(http://www.kaddish.com.au/about): 'Founded in 1980, the Centre was created to provide much needed assistance to "
      "the new immigrants arriving then in waves from the Soviet Union.' " + listed('117776') +
      " HIGH (two sources agreeing)."),
    e('119913', 1998, 'stated', 'https://www.chabad.org/news/article_cdo/aid/2087118', 'medium',
      "Chabad.org News, 'New Synagogue Dedicated in Melbourne' (https://www.chabad.org/news/article_cdo/aid/2087118) " +
      F + ": 'The congregation was co-founded in 1998, utilising rented halls, by Rabbi Riesenberg and its president, Ian "
      "Harris'. Its building opened 16 Dec 2012 (its own history page, not used). " + listed('119913') +
      " MEDIUM (one later source).", [who('Rabbi Yitzhok Riesenberg', 'founder', 1998)]),
    e('7197837', 2003, 'stated', 'https://www.charidy.com/fc20', 'high',
      "Its own Charidy campaign, 'Celebrating 20 Years of Friendship' (https://www.charidy.com/fc20) " + F + ": 'The "
      "Australian Friendship Circle Inc is a Melbourne based non-profit organisation established in 2003'. " +
      listed('7197837') + " HIGH (its own page)."),
    e('7205300', 2017, 'stated', 'https://mifgashcentre.org.au/en/about-us/', 'high',
      "The Mifgash Centre's own site (https://mifgashcentre.org.au/en/about-us/) " + F + ": 'The centre was founded in "
      "2017'. " + listed('7205300') + " HIGH (its own site)."),
    e('5482391', None, 'range', 'https://www.melbournesynagogue.org.au/about-us', 'open',
      "No Chabad year found. The Melbourne Hebrew Congregation (Toorak Shule) was 'Formed in 1841' (its own site, "
      "https://www.melbournesynagogue.org.au/about-us); that is the congregation's age, not when it became Chabad's (its "
      "Chabad rabbi's start is the year wanted). " + listed('5482391')),
    # ---- Germany and the Netherlands
    e('118212', 1996, 'stated', 'https://chabadberlin.de/en/about/', 'high',
      "Chabad Berlin's own site (https://chabadberlin.de/en/about/) " + F + ": 'Founded by Rabbi Yehuda Teichtal and "
      "Mrs. Leah Teichtal In the year 1996.' " + listed('118212') + " HIGH (its own site).",
      [who('Rabbi Yehuda Teichtal', 'founder', 1996), who('Leah Teichtal', 'founder', 1996)]),
    e('2015268', 2012, 'news', 'https://www.chabad.org/news/article_cdo/aid/2376665', 'high',
      "Chabad.org News, 29 Oct 2013, 'Berlin Heralds a New Home for Jewish Student Activities' (https://www.chabad.org/"
      "news/article_cdo/aid/2376665) " + F + ": 'In the year since Rabbi Tzvi and Chaya Greenberg arrived in Berlin, "
      "they have moved three times'. So autumn 2012, as its listing (Oct 23 2012). HIGH (a report of the time).",
      [who('Rabbi Tzvi Greenberg', 'founder', 2012), who('Chaya Greenberg', 'founder', 2012)]),
    e('323399', 2005, 'stated', 'https://chabadhannover.de/', 'high',
      "Chabad Hannover's own site (https://chabadhannover.de/) " + F + ": 'Rabbiner Benjamin Wolff kam mit seiner Frau, "
      "Shterna Sara Wolff, im Jahre 2005 nach Hannover, wo er das Chabad-Zentrum gründete.' (Rabbi Benjamin Wolff came "
      "to Hannover with his wife in 2005, where he founded the Chabad center.) " + listed('323399') +
      " HIGH (its own site).", [who('Rabbi Benjamin Wolff', 'founder', 2005), who('Shterna Sara Wolff', 'founder', 2005)]),
    e('2777489', 1997, 'stated', 'https://tzemach.nl/', 'high',
      "Tzemach Hasadeh's own site (https://tzemach.nl/) " + F + ": 'Bij de oprichting van onze stichting in 1997 hebben "
      "wij hun nagedachtenis willen eren.' (at the founding of our foundation in 1997 we wished to honour their "
      "memory). " + listed('2777489') + " HIGH (its own site)."),
    e('5141526', 2021, 'listing', 'https://www.chabadlelystad.nl/templates/articlecco_cdo/aid/6172416', 'low',
      "Its own site (https://www.chabadlelystad.nl/templates/articlecco_cdo/aid/6172416) " + F + ": 'Established in "
      "2022 by Rabbi Shneur Shusterman and his wife Mussi'. But its chabad.org listing went up Jul 21 2021, so it was "
      "there by then; 2022 is likely its formal start. LOW (2021, the listing year, against its own 2022).",
      [who('Rabbi Shneur Shusterman', 'founder', 2021), who('Mussi Shusterman', 'founder', 2021)]),
    e('117855', 1964, 'stated', 'https://www.chabad.org/news/article_cdo/aid/6262962', 'medium',
      "Chabad.org News, 28 Dec 2023, 'Rabbi Yitzchak Vorst, 85, Founding Chabad Rabbi in the Netherlands' "
      "(https://www.chabad.org/news/article_cdo/aid/6262962) " + F + ": '\"One day in 1964, a new, young rabbi came to "
      "live in Amstelveen with his family: Rabbi Vorst,\" recalled Van Ments.' This listing names Rabbi Yitzchak and "
      "Doba Reiza Vorst. " + listed('117855') + " MEDIUM (one later source).",
      [who('Rabbi Yitzchak Vorst', 'founder', 1964), who('Doba Reiza Vorst', 'founder', 1964)]),
    # ---- Russia
    e('118753', 2003, 'stated', 'https://chabadpedia.com/Cheder_Menachem_Moscow', 'medium',
      "Chabadpedia (English), 'Cheder Menachem Moscow' (https://chabadpedia.com/Cheder_Menachem_Moscow) " + F + ": "
      "'Founded | 5764 (2003–04)', a Talmud Torah of the Moscow community under Rabbi Berel Lazar. Its listing is in "
      "the first online directory (July 2004), so autumn 2003 to mid-2004. MEDIUM (one secondary source).",
      hebrewYear=5764),
    e('1319416', 2002, 'stated', 'https://chabadpedia.com/Chabad_House_Mytishchi', 'medium',
      "Chabadpedia (English), 'Chabad House Mytishchi' (https://chabadpedia.com/Chabad_House_Mytishchi) " + F + ": "
      "opened in 5763 (2002–03) by Rabbi Aharon Gurevitch, first in an apartment; its building was dedicated 11 Nissan "
      "5784 (2024). " + listed('1319416') + " MEDIUM (one secondary source).",
      [who('Rabbi Aharon Gurevitch', 'founder', 2002)], hebrewYear=5763),
    e('6671666', 2011, 'news', 'https://sinagoga.jeps.ru/novosti/sinagoga-spb-czentr-na-vasilevskom-5-letnij-yubilej.html',
      'medium', "The St. Petersburg Jewish community's news, 3 Jun 2016 (https://sinagoga.jeps.ru/novosti/sinagoga-spb-"
      "czentr-na-vasilevskom-5-letnij-yubilej.html) " + F + ": 'Еврейский центр на Васильевском острове отметил пятую "
      "годовщину со дня открытия' (the Jewish center on Vasilyevsky Island marked the fifth anniversary of its "
      "opening), so 2011, within the range already found (2010-11). A synagogue directory says 2012 and a profile of "
      "Rabbi Tolochinsky 2001. MEDIUM.", [who('Rabbi Chaim Tolochinsky', 'founder', 2011)]),
    e('249344', 2001, 'stated', 'https://www.israelbookshop.com/products/walks-in-the-garden-essays-on-judaism-by-boruch-gorin-russian-edition-1',
      'low', "A bookseller's author note on Boruch Gorin (https://www.israelbookshop.com/products/walks-in-the-garden-"
      "essays-on-judaism-by-boruch-gorin-russian-edition-1) " + F + ": 'In 1991, he founded the monthly literary and "
      "journalistic magazine \"Lechaim\". Ten years later, he opened a publishing house of the same name.' So about "
      "2001, inside the range already found (after 1994, by 2007). " + listed('249344') + " LOW ('ten years later' "
      "is rough).", [who('Rabbi Boruch Gorin', 'founder', 2001)]),
    # ---- Hungary, Morocco, Kyrgyzstan, India
    e('119008', 1989, 'stated', 'https://www.chabad.org/news/article_cdo/aid/2460497', 'medium',
      "Chabad.org News, 22 Jan 2014, 'A Task for the Ages: Bringing Jewish Life Back to Budapest' (https://www.chabad."
      "org/news/article_cdo/aid/2460497) " + F + ": 'In August of 1989 ... young Rabbi Baruch Oberlander and Batsheva, "
      "his wife of five months, moved to Budapest, Hungary, to serve as Chabad-Lubavitch emissaries there.' " +
      listed('119008') + " MEDIUM (one later source).",
      [who('Rabbi Baruch Oberlander', 'founder', 1989), who('Batsheva Oberlander', 'founder', 1989)], date='1989-08'),
    rng('119533', 'https://www.chabad.org/news/article_cdo/aid/5958472',
        "Chabad.org News, 17 May 2023 (https://www.chabad.org/news/article_cdo/aid/5958472) " + F + ": 'In 1959, Rabbi "
        "Sholom and Gittel Eidelman arrived in Morocco ... assisting the Moroccan chief rabbinate by forming Beth Midrach "
        "LaRabanim VelaShochatin VelaSofrim'; when he formed it is not said. " + listed('119533'), after=1959, by=2004),
    e('249283', 1993, 'stated', 'https://prospectus.ort.org/europe-and-fsu/pri-etz-chaim-hebrew-school-bishkek-kyrgyzstan/',
      'medium', "World ORT's school prospectus (https://prospectus.ort.org/europe-and-fsu/pri-etz-chaim-hebrew-school-"
      "bishkek-kyrgyzstan/) " + F + ": 'Founded in 1993, Pri Etz Chaim Hebrew School in Bishkek is a private "
      "institution'. Taken to be this listing, Bishkek's Jewish elementary school. " + listed('249283') +
      " MEDIUM (identity inferred)."),
    e('7011809', 2000, 'stated', 'https://unity.co.il/en', 'high',
      "Its own site (https://unity.co.il/en) " + F + ": 'Chabad House Dharamsala was founded in 2000 at the initiative "
      "of the Lubavitcher Rebbe, by emissaries Rabbi Dror and his wife Michal Shaul.' " + listed('7011809') +
      " HIGH (its own site).", [who('Rabbi Dror Moshe Shaul', 'founder', 2000), who('Michal Shaul', 'founder', 2000)]),
    # ---- Brazil
    e('117773', 1990, 'stated', 'https://www.chabadmorumbi.org.br/templates/articlecco_cdo/aid/1202356', 'high',
      "Beit Chabad Morumbi's own site, 'Sobre Nós' (https://www.chabadmorumbi.org.br/templates/articlecco_cdo/aid/"
      "1202356) " + F + ": 'Fundado no dia 22 de Shevat de 5750, 17 de fevereiro de 1990'. " + listed('117773') +
      " HIGH (its own site, to the day).", date='1990-02-17', hebrewYear=5750),
    e('117762', 1986, 'stated', 'https://www.chabadbhz.com.br/templates/articlecco_cdo/aid/4784665', 'high',
      "Its own site, 'Sobre nós' (https://www.chabadbhz.com.br/templates/articlecco_cdo/aid/4784665) " + F + ": 'A "
      "partir de 1986, é emissário do Rebe de Lubavitch e diretor do Beit Chabad de Belo Horizonte' (Rabbi Nissim "
      "Katri). Chabad.org News, 28 Jan 2019 (https://www.chabad.org/news/article_cdo/aid/4275373): 'Rabbi Nissim and "
      "Rivkah Katri, who have directed Chabad of Belo Horizonte ... since 1986'. " + listed('117762') +
      " HIGH (its own site, agreeing).", [who('Rabbi Nissim Katri', 'founder', 1986), who('Rivkah Katri', 'founder', 1986)]),
    e('117763', 1984, 'stated', 'https://www.chabad.org/news/article_cdo/aid/6389959', 'high',
      "Chabad.org News, 9 Apr 2024, '40 Years of Jewish Growth in Belém' (https://www.chabad.org/news/article_cdo/aid/"
      "6389959) " + F + ": Sara Zagury: '\"When my husband was offered to go back to Belém in 1984, the odds were stacked "
      "against us\"'; twenty days after arriving they founded a school. " + listed('117763') +
      " HIGH (the founder's own words).",
      [who('Rabbi Disraeli Zagury', 'founder', 1984), who('Sara Zagury', 'founder', 1984)]),
    e('117765', 1982, 'stated', 'https://chabadcuritiba.com/', 'medium',
      "Beit Chabad do Paraná's own site (https://chabadcuritiba.com/) " + F + ": '45 Anos no Paraná • 1982 - 2026'. "
      + listed('117765') + " MEDIUM (a banner; '45 years' in 2026 would be 1981-82)."),
    e('117766', 1966, 'stated', 'https://www.chabad.org/news/article_cdo/aid/5303286', 'medium',
      "Chabad.org News, 9 Nov 2021, 'Rabbi Chaim Binjamini, 98, Pioneered Yeshivah Education in Brazil' "
      "(https://www.chabad.org/news/article_cdo/aid/5303286) " + F + ": 'In 1966, he established Yeshiva Colegial "
      "Machane Israel in Petropolis, just outside Rio de Janeiro.' " + listed('117766') + " MEDIUM (one later source).",
      [who('Rabbi Chaim Binjamini', 'founder', 1966)]),
    e('120175', 1992, 'stated', 'https://www.chabad.org/news/article_cdo/aid/2423810', 'medium',
      "Chabad.org News, 11 Dec 2013, 'Brazilian Hunger-Relief Organization Inaugurates Center' (https://www.chabad.org/"
      "news/article_cdo/aid/2423810) " + F + ": 'From its beginnings in 1992, \"Ten Yad\" has developed close "
      "relationships'. " + listed('120175') + " MEDIUM (one later source)."),
    e('1488179', 2006, 'stated', 'https://www.beitlubavitchrio.org/templates/articlecco_cdo/aid/1227031', 'high',
      "Beit Lubavitch Rio's own site, 'Sede Barra' (https://www.beitlubavitchrio.org/templates/articlecco_cdo/aid/"
      "1227031) " + F + ": 'O Beit Lubavitch da Barra da Tijuca começou suas atividades sob os cuidados do casal Yossef "
      "e Rachel Simonowits em 2006' (official inauguration 10 Dec 2006). " + listed('1488179') + " HIGH (its own site).",
      [who('Rabbi Yossef Simonowits', 'founder', 2006), who('Rachel Simonowits', 'founder', 2006)]),
    e('5688526', 2004, 'news', 'https://www.morasha.com.br/brasil/beit-hassofer.html', 'medium',
      "Revista Morashá, July 2004 (https://www.morasha.com.br/brasil/beit-hassofer.html) " + F + ": São Paulo 'não podia "
      "prescindir de um Beit Hassofer, que agora ... abre suas portas, sob a cuidadosa direção do Rabino Victor Cohen' "
      "(now opens its doors, under Rabbi Victor Cohen). " + listed('5688526') + " MEDIUM (a report of the time; that "
      "it is this listing is inferred from the name and city).", [who('Rabbi Victor Cohen', 'founder', 2004)]),
    e('6698089', 2017, 'stated', 'https://chabadmorro.com/', 'high',
      "Its own site (https://chabadmorro.com/) " + F + ": 'בית חב״ד מורו נפתח בשנת 2017' (Chabad House Morro opened in "
      "2017), Rabbi Mendy and Rebbetzin Adva. " + listed('6698089') + " HIGH (its own site)."),
    # ---- France (chabad.org listings)
    e('7086672', 2012, 'stated', 'https://www.allodons.fr/etudiants/', 'high',
      "Its own fundraiser (https://www.allodons.fr/etudiants/) " + F + ": 'Depuis 2012, le Beth Loubavitch étudiant est "
      "au service de tous les étudiants.' " + listed('7086672') + " HIGH (its own page)."),
    e('117835', 1982, 'stated', 'https://hassidout.org/9-et-10-janvier-2022-campagne-allodons-des-40-ans-des-institutions-habad-de-fontenay-sous-bois/',
      'medium', "hassidout.org, Jan 2022, 'Campagne Allodons des 40 ans des Institutions Habad de Fontenay-sous-Bois' "
      + F + ": 'Il y a 40 ans, arrivée à Fontenay-Sous-Bois de Mr et Mme DANAN sous l'impulsion du Rav Chmouel Azimov "
      "pour développer le judaïsme de la ville' (40 years ago the Danans came to Fontenay). So about 1982, agreeing "
      "with its own 'fondée il y a plus de 40 ans'. " + listed('117835') + " MEDIUM ('40 years' is round).",
      [who('Rabbi Daniel Danan', 'founder', 1982)]),
    e('118221', 1994, 'stated', 'http://ezratmenahem.org', 'high',
      "Ezrat Menahem's own site (http://ezratmenahem.org) " + F + ": 'Fondée en 1994'. " + listed('118221') +
      " HIGH (its own site)."),
    e('118966', 1989, 'stated', 'https://www.ejcannes.com/templates/articlecco_cdo/aid/1769211', 'high',
      "The school's own site, 'Historique' (https://www.ejcannes.com/templates/articlecco_cdo/aid/1769211) " + F + ": "
      "'L'histoire de l'Ecole Juive de Cannes commence en 1989. Le Rabbin Matusof et son épouse décident de créer cette "
      "Ecole Maternelle'. " + listed('118966') + " HIGH (its own site).",
      [who('Rabbi Yehuda Leib Matusof', 'founder', 1989)]),
    e('118976', 1979, 'stated', 'https://hassidout.org/habad-loubavitch-nice-cote-dazur-celebre-les-40-ans-du-complexe-scolaire-kerem-menahem-a-nice/',
      'medium', "hassidout.org, 22 Nov 2018, 'Habad-Loubavitch Nice Côte d'Azur célèbre les 40 ans du Complexe Scolaire "
      "Kerem Menahem' " + F + ": the Pinsons came to Nice in 1976; 'En 1979, l'élément indispensable de leur mission vit "
      "le jour ... la nouvelle école fut fondée avec 5 enfants'. " + listed('118976') + " MEDIUM (one later source).",
      [who('Rabbi Yossef Yitschok Pinson', 'founder', 1979), who('Sara Pinson', 'founder', 1979)]),
    e('119000', 1978, 'stated', 'https://www.ganrachi.fr/notre-ecole/qui-sommes-nous/', 'high',
      "Gan Rachi's own site, 'Qui sommes-nous' (https://www.ganrachi.fr/notre-ecole/qui-sommes-nous/) " + F + ": "
      "'Fondées en 1978 par Esther et Yossef Matusof ainsi que Monsieur Grynfogel et Monsieur Michel-Élie Bensemhoun' "
      "(also hassidout.org, Mar 2019). " + listed('119000') + " HIGH (its own site).",
      [who('Rabbi Yossef Matusof', 'founder', 1978), who('Esther Matusof', 'founder', 1978)]),
    # ---- France (the network's own dots)
    e('extra-fr-ris-orangis', 2016, 'stated', 'https://www.habad91sud.fr/Apropos.php', 'high',
      "Habad Loubavitch 91 Sud's own site (https://www.habad91sud.fr/Apropos.php) " + F + ": 'Habad Loubavitch 91 Sud a "
      "été fondé par le Rav Nissim Sebag et son épouse Haya en janvier 2016. Ils se sont installés à Ris Orangis'. "
      "HIGH (its own site, to the month).",
      [who('Rabbi Nissim Sebag', 'founder', 2016), who('Haya Sebag', 'founder', 2016)], date='2016-01'),
    e('extra-fr-palaiseau', 2017, 'news', 'https://www.tribunejuive.info/2017/11/15/palaiseau-une-nouvelle-synagogue-tres-attendue-des-loubavitch/',
      'high', "Le Parisien, 13 Nov 2017, reprinted by Tribune Juive (https://www.tribunejuive.info/2017/11/15/palaiseau-"
      "une-nouvelle-synagogue-tres-attendue-des-loubavitch/) " + F + ": 'Le centre Beth Loubavitch de Palaiseau, "
      "inauguré ce dimanche ... Le rabbin Yaakov Zerbib officie à la tête de ce centre'. HIGH (a report of the time).",
      [who('Rabbi Yaakov Zerbib', 'founder', 2017)], date='2017-11'),
    e('extra-fr-neuilly-chatrousse', 1995, 'stated', 'https://hassidout.org/il-y-a-21-ans-le-rav-sitruk-et-le-beth-habad-de-neuilly/',
      'medium', "hassidout.org, 2016, 'Il y a 21 ans, Le Rav Sitruk et le Beth Habad de Neuilly' " + F + ": 'En 1995, "
      "Rav Yossef Sitruk, alors Grand Rabbin de France, inaugure l'ouverture du nouveau Beth Habad Loubavitch de Neuilly "
      "en y apposant les Mezouzoth, en présence du Rav David ZAOUI, Chaliah du RABBI à Neuilly'. MEDIUM ('nouveau' may "
      "be new premises).", [who('Rabbi David Zaoui', 'founder', 1995)]),
    rng('extra-fr-annemasse', 'https://www.lemessager.fr/20170/article/2021-01-19/deux-synagogues-et-deux-rabbins-pour-reunir-la-communaute-juive-d-annemasse',
        "Le Messager, 19 Jan 2021 " + F + ": 'À la tête de la synagogue Beth Habad depuis 2016, le rabbin Loubavitch, "
        "David Szmul'; whether he founded it is not said.", by=2016),
    e('extra-fr-lyon-charpennes', 2021, 'news', 'https://hassidout.org/lyon-le-rav-chmouel-gurewitz-pose-la-mezouza-au-local-du-nouveau-beth-habad-charpennes-villeurbanne/',
      'high', "hassidout.org, 4 Jan 2021 (20 Tevet 5781), 'Le Rav Chmouel Gurewitz pose la Mezouza au local du nouveau "
      "Beth-Habad Charpennes-Villeurbanne' " + F + ". HIGH (a report of the time).", date='2021-01'),
])
# The listings the agents searched and found nothing for: no year, in the category their listing date allows
# (first directory: by2004; a batch upload: batch; a later listing: fallback; no listing: open).
import re
from common import FY, LD, BAD, INFO
NOTE = ("No start year found: searched Dec 9 by a Firecrawl research agent over the web (its own site, chabad.org, "
        "COLlive, CrownHeights.info, Chabadpedia, the local Jewish press), nothing stated a year.")
S = '/tmp/claude-0/s/938014850218/scratchpad/'
for lst in ('list-aus.txt', 'list-zaf.txt', 'list-eur.txt', 'list-bra.txt', 'list-fra.txt', 'list-rest2.txt'):
    try:
        ids = [l.split(' | ')[0].strip() for l in open(S + lst) if l.strip()]
    except FileNotFoundError:
        continue
    for i in ids:
        if i in B or FY.get(i) or i not in INFO:
            continue
        d = LD['dates'].get(i)
        if d == '2004-07-22':
            B.update([e(i, None, 'range', f'https://www.chabad.org/jewish-centers/{i}', 'by2004', NOTE + ' ' + listed(i),
                        by=2004)])
        elif i in BAD:
            B.update([e(i, None, 'listing', f'https://www.chabad.org/jewish-centers/{i}', 'batch',
                        NOTE + f" Its chabad.org listing date ({d}) is an upload date, not an opening: {BAD[i]['why']}.",
                        listed=d)])
        elif d:
            B.update([e(i, None, 'listing', f'https://www.chabad.org/jewish-centers/{i}', 'fallback',
                        NOTE + ' ' + listed(i) + " Fallback (no year; the listing date kept).", listed=d)])
        else:
            B.update([e(i, None, 'range', '', 'open', NOTE + " Not on chabad.org, so no listing date either.")])
dump(B, 'work/founding-years/batches/w-01.json')
