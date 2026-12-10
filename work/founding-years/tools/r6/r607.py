# Batch r6-07 (Dec 10): the undated houses outside Israel, the US/Canada, France and Russia, country by country
# (owner, Dec 10: "Go through the 84 ones in the rest of the ... world by country"). Start years only: the center's own
# "founded"/"since", a report of the opening or arrival, or a counted-back anniversary. No directory lines, archived
# "there by" copies, registrations or listing dates. Every page read through Firecrawl unless the note says otherwise.
# python3 -I work/founding-years/tools/r6/r607.py > work/founding-years/batches/r6-07.json
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
NEW = {'120143': {'name': 'Hobart Chabad Jewish Centre and Mikveh', 'city': 'Hobart', 'shetach': 'tasmania', 'people': []}}
def put(i, year, how, confidence, src, note, heb=None):
    base = fy.get(i) or NEW[i]
    e = copy.deepcopy(base)
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    before = ("Before: no year (" + (base.get('confidence') or 'no entry') + "). " + (base.get('note') or '')).strip()
    e['note'] = note + " " + before
    if heb: e['hebrewYear'] = heb
    out[i] = e

# Brazil
put('1472811', 2006, 'stated', 'medium', 'https://br.linkedin.com/in/nachman-stulman-485aa033',
    "Rabbi Nachman Stulman's own LinkedIn profile (read Dec 10): 'Beit Chabad Campinas fev. de 2006 - o momento' (Feb "
    "2006 to now). Medium: his own profile, not the center's site. Its CNPJ (12.521.058/0001-60) was opened 15 June 2010, "
    "which only shows it existed by then. Its chabad.org listing went up Mar 22 2011.")

# Ukraine
put('249682', 2004, 'news', 'high',
    'https://www.chabad.org/news/article_cdo/aid/5021676/jewish/The-Great-Maggids-Storied-Synagogue-Is-Rediscovered-in-Ukraine.htm',
    "Chabad.org News, 28 Jan 2021, 'The Great Maggid's Storied Synagogue Is Rediscovered in Ukraine' (read Dec 10): the rabbi 'first arrived as the Chabad-Lubavitch emissary in the small town of Rovno ... "
    "in 2004'.")
put('375584', 1997, 'stated', 'high',
    'https://www.chabadshtetls.org/templates/articlecco_cdo/aid/6619865/jewish/About-Us.htm',
    "Its own site, About Us (read Dec 10): in 1997 the shliach 'relocated from Safed ... to "
    "Zhytomyr' to serve the region's small communities. The same year on his LinkedIn (Aug 1997) and in Chabadpedia "
    "(5758). Its chabad.org listing went up Apr 4 2006.")
put('5263761', 2020, 'news', 'medium', 'https://collive.com/new-shul-in-dnipro-named-after-its-fearless-chief-rabbi/',
    "COLlive, Jan 2022, 'New Shul in Dnipro Named After Its Fearless Chief Rabbi' (read Dec 10)"
    ": 'Approximately two years ago' Rabbi Gurevitch began the minyan on Gagarina, so about 2020. Medium: counted "
    "back. Its chabad.org listing went up Oct 10 2021.")
put('249594', 1989, 'stated', 'medium',
    'https://www.frh-europe.org/ivano-frankivsk-tempel-synagogue-30-years-after-its-return-to-the-jewish-community-a-critical-need-to-restore-and-enhance/',
    "Foundation for Jewish Heritage in Europe (read Dec 10): 'Rabbi Kolesnik has serving the "
    "Ivano-Frankivsk Oblast since 1989'. The community was registered on 19 Aug 1991. Medium: one secondary source, and "
    "Rabbi Kolesnik is a local rabbi, not a shliach sent from outside.")

# Netherlands
put('118317', 1986, 'stated', 'medium',
    'https://www.chabadthehague.com/templates/articlecco_cdo/aid/6453605/jewish/About-Us.htm',
    "Its own site, About Us (read Dec 10): Rabbi Meijers was appointed in 1986, 'subsequently "
    "establishing a permanent Chabad presence'; Rabbi Katzman joined in 1994. Medium: 'subsequently' leaves the year of "
    "the permanent house open between 1986 and 1994.")
put('118241', 1996, 'news', 'medium',
    'https://www.digibron.nl/viewer/collectie/Digibron/id/tag:RD.nl,19981107:newsml_9d7b2382e17c07a81fac5d8f2a31e977',
    "Reformatorisch Dagblad, 7 Nov 1998 (Digibron's copy, read Dec 10 from the search excerpt; the page itself answered "
    "403, so the quote is not checked on the page): 'Spiero is sinds 1996 rabbijn bij de Joodse Gemeente Haarlem' "
    "(rabbi of the Haarlem community since 1996). The community moved to Heemstede in 2013.")
put('118298', 1982, 'anniversary', 'medium',
    'https://www.nik.nl/2024/01/25/boek-van-rabbijn-shimon-evers-bij-zijn-afscheid-van-amersfoort',
    "NIK, 25 Jan 2024 (read Dec 10): Rabbi Shimon Evers took his leave of Amersfoort on 7 Jan 2024 "
    "after 42 years, so he began in 1982. The same on jonet.nl (4 Feb 2024) and nigamersfoort.nl. Rabbi Evers has "
    "retired; Sjaye Groenewoudt succeeded him.")

# Australia
put('117749', 1984, 'stated', 'high', 'https://www.chabadtas.com/templates/articlecco_cdo/aid/1678304/jewish/About-Us.htm',
    "Its own site, About Us (read Dec 10): 'founded in 1984 ... in the home of David and "
    "Pnina Clark in Hobart'.")
put('120143', 1984, 'stated', 'medium', 'https://www.chabadtas.com/templates/articlecco_cdo/aid/1678304/jewish/About-Us.htm',
    "Chabad of Tasmania's own site, About Us (read Dec 10): 'founded in 1984 ... in the "
    "home of David and Pnina Clark in Hobart'. Medium: matched by inference; this centre is at 93 Lord St, and its mikvah "
    "contact is Penina Clark. Filed with the mikvahs by the research page, because its name has 'Mikveh'.")
put('7205483', 2025, 'stated', 'high', 'https://standph.cremornesynagogue.com/rabbi/',
    "Cremorne Synagogue's own site (read Dec 10): the 'appointment of Rabbi Mendel and "
    "Chaya Slavin as its new communal leaders, commencing 9 March 2025'. The synagogue, 70 years old, is at 12a Yeo St, "
    "Neutral Bay (its 'getting here' page); this listing is at 12 Yeo St. Its chabad.org listing went up Apr 13 2026.")

# South Africa
put('1933916', 2006, 'news', 'medium', 'https://www.sajr.co.za/new-chassidim-shul-true-to-decades-old-foundations/',
    "SA Jewish Report, 27 Nov 2025, 'New Chassidim Shul true to decades-old foundations' (read Dec 10)"
    ": its young-adults minyan started in 2006 and took the name Chassidim Shul in 2012. The old Yeoville shul of "
    "that name was a different body. Its chabad.org listing went up Aug 16 2012.")
put('3130707', 2015, 'news', 'medium',
    'https://www.chabad.org/news/article_cdo/aid/3153401/jewish/Out-of-Africa-Two-New-Campus-Centers-to-Serve-Jewish-Students.htm',
    "Chabad.org News, 3 Dec 2015, 'Out of Africa: Two New Campus Centers to Serve Jewish Students' (read Dec 10)"
    ": the Johannesburg campus center 'opened in January' 2015 (the Lipskars). Medium: the listing is now "
    "under Rabbi Levitin, taken to be their successor. Its chabad.org listing went up Nov 24 2015.")

# Mexico
put('7011671', 1997, 'stated', 'medium',
    'https://www.chabadcv.com/templates/section_cdo/aid/2771845/jewish/Chabad-of-Mexico.htm',
    "Chabad of Mexico's page (read Dec 10): 'Chabad Guadalajara Rabbi Avraham & Elisheva "
    "Srugo Since 1997'. Medium: one line on the country page, not the center's own.")

# Hungary
put('6893293', 2024, 'news', 'medium', 'https://zsido.com/rozsadombi-hanukia-a-hello-budaban/',
    "zsido.com, 25 Dec 2024 (read Dec 10): Rabbi Áron Keszler's new community holds its Chanukah "
    "'idén először' (for the first time this year) at Hello Buda, 28 Dec 2024; a zsidoprogramok post calls it 'Az ország "
    "legújabb közössége' (the country's newest community). EMIH's leadership page (https://emih.org/vezetoseg): Keszler "
    "'2024 óta az EMIH munkatársa' (EMIH staff since 2024). Its chabad.org listing went up Jun 9 2025.")
put('6817736', 2022, 'stated', 'low', 'https://emih.org/vezetoseg',
    "EMIH's leadership page (read Dec 10): 'Az izraeli születésű Radziner Shalom sliách és "
    "közösségi rabbi Kecskeméten, 2022 óta tagja és munkatársa a közösségnek' (shliach and community rabbi in Kecskemét, "
    "a member and staff of the community since 2022). hiros.hu, 21 Mar 2023 (https://hiros.hu/ortodox-rabbi-tartott-imat-"
    "kecskemeten/): the first services in 70 years, 17-18 Mar 2023, with Radziner 'rendszeresen Kecskeméten tölti a "
    "hétvégéket' (regularly spending weekends in Kecskemét). Low: 'since 2022' may be when he joined EMIH, not when the "
    "Kecskemét house began. Its chabad.org listing went up May 14 2025.")
put('7109198', 2023, 'stated', 'low', 'https://emih.org/vezetoseg',
    "EMIH's leadership page (read Dec 10): 'Goldberg Menachem Mendel 2023-ban érkezett "
    "Budapestre Szentpétervárról ... a Jósika utcai zsinagógában szolgál' (arrived in Budapest from St Petersburg in 2023; "
    "serves the Russian-speaking community at the Jósika utca synagogue); Dafna Goldberg helps at Ohel Eszter (Jósika u. "
    "4), near this listing's point. Low: matched by inference (this listing says Ukrainian, EMIH says Russian-speaking). "
    "Its chabad.org listing went up Nov 18 2025.")

# Sweden, Spain, Switzerland
put('7113762', 2025, 'stated', 'medium', 'https://www.charidy.com/lidingo/ChabadStockholm',
    "Its Charidy campaign 'Lighting Up Lidingö' (read Dec 10 through Firecrawl), signed Avremel and "
    "Nechama Deutch: 'We are privileged to establish a Chabad House that will welcome and serve the Jews of Lidingö... As "
    "we embark on the Rebbe's Shlichus to Lidingö'. The campaign's images were uploaded 11-19 Nov 2025 (their file names' "
    "time stamps). Its chabad.org listing went up Nov 18 2025.")
put('7303611', 2026, 'news', 'high',
    'https://enfoquejudio.es/sant-cugat-se-suma-al-mapa-de-jabad-en-espana-con-la-apertura-de-un-nuevo-centro-comunitario/',
    "Enfoque Judío, 14 Jun 2026 (read Dec 10): Rabbi Shalom Ber and Rivka Libersohn 'han "
    "llegado a Sant Cugat del Vallès para inaugurar un nuevo Bet Jabad' (have come to Sant Cugat to open a new Chabad "
    "house). Its chabad.org listing went up Apr 30 2026, the same year.")
put('extra-switzerland-crans-montana', 2022, 'stated', 'high', 'https://fr.scribd.com/document/974805670/Annexe-9',
    "The community's own application to join the Swiss Federation of Jewish Communities, April 2024 ('Annexe 9', a copy "
    "on Scribd; read Dec 10): 'la CBYCM a démarré ses activités fin 2022 avec l'ouverture de la Synagogue Beit Yossef "
    "Crans-Montana' (began its activities at the end of 2022 with the opening of the synagogue), at Rue Centrale 35, its "
    "activities 'dirigées par le Rabbin Levi Yitzhak Pevzner'; the association itself was formed on 5 Mar 2024.")

# Caribbean
put('4578259', 2017, 'news', 'high',
    'https://www.chabad.org/news/article_cdo/aid/3850769/jewish/After-366-Years-the-Jews-of-Curaao-Welcome-Permanent-Chabad-Presence.htm',
    "Chabad.org News, 19 Nov 2017 (read Dec 10): 'Shaarei Tsedek Jewish Center will now be "
    "served by Rabbi Refoel and Chani Silver, who landed in Curaçao right before Rosh Hashanah' 2017. The shul itself "
    "dates from 1959 (its new building 2006); it gets the year the shluchim began serving it. The same couple runs Chabad "
    "of Curaçao (3764597, 2017). Its chabad.org listing went up Dec 25 2019.")
put('5780569', 2017, 'news', 'medium',
    'https://www.chabad.org/news/article_cdo/aid/3749420/jewish/Jamaicas-New-Hot-Spot-A-Beachside-Kosher-Eatery.htm',
    "Chabad.org News, 8 Aug 2017, 'Jamaica's New Hot Spot: A Beachside Kosher Eatery' (read Dec 10)"
    ": 'Chabad's Kosher Hot Spot, which opened on July 13 ... now they're operating a welcome center ... on a "
    "main waterfront route called the \"Hip Strip\"'. Medium: matched by its address (this listing is at 1-3 Gloucester "
    "Avenue, Shop 1, on the Hip Strip). Its chabad.org listing went up Jan 12 2023.")

# Saudi Arabia, Albania, India, Romania
put('extra-riyadh', 2021, 'anniversary', 'medium', 'https://www.ynet.co.il/judaism/article/syt6yfsp5',
    "Ynet, 9 Aug 2022, on the first Chabad house in Saudi Arabia (read Dec 10): Rabbi "
    "Yaakov Yisrael Herzog, 'העומד מאחורי בית חב\"ד החדש ומחלק את זמנו בין ריאד לירושלים' (behind the new Chabad house, "
    "dividing his time between Riyadh and Jerusalem): 'התחלנו לפני שנה לפעול באופן מעשי בשטח' (we began working on the "
    "ground a year ago), so 2021. ChabadInfo already called him 'the Chabad rabbi in Riyadh' on 11 Nov 2021 "
    "(https://chabad.info/news/734847, listed in Chabadpedia). Medium: counted back, and this dot (no address) is taken "
    "to be his. He set it up on his own initiative; Chabadpedia says he was barred from Saudi Arabia in Teves 5786.")
put('extra-albania-tirana', 2022, 'news', 'medium', 'https://www.jewishtraveler.co.il/albania-travel-jewish-heritage-guide/',
    "Jewish Traveler's Albania guide, 8 Aug 2025 (read Dec 10): 'In 2010, Rabbi Yoel Kaplan "
    "was appointed as Albania's Chief Rabbi, and in 2022, the \"Or Yitzhak\" Synagogue was established', the Chabad house "
    "on Helmut Kohl St. ('Chabad Jewish Center of Albania - Or Yitzhak Synagogue, Rr. Helmut Kohl 1' on its Purim 2025 "
    "post). Medium: one travel guide. Chabad.org, 11 Nov 2026: Rabbi Yossi and Etka Fridman, who came in Aug-Sept 2026, "
    "were named Albania's first permanent shluchim at the Kinus.")
put('extra-india-goa-anjuna', 2005, 'list', 'medium', 'https://www.chabad.fm/144/8770.html',
    "Chabad.fm, 9 Elul 5767 (Aug 2007), on India's tenth Chabad house (read Dec 10), lists "
    "each house with its starting year: 'גואה - הרב גיא אפרים (תשס\"ה)' (Goa: Rabbi Guy Efraim, 5765). Lubavitch.com, 3 "
    "Dec 2007, 'Chabad Now In Goa' (datelined Anjuna) names Guy and Mia Efraim as the Chabad representatives to Goa. "
    "Medium: a list, and this dot (from Chabad of India's directory) is taken to be their house.", heb=5765)
put('869991', 1999, 'stated', 'low',
    'https://www.chabad.org/library/article_cdo/aid/4549902/jewish/What-Its-Like-to-Be-a-Rabbi-in-Romania.htm',
    "Chabad.org, 13 Nov 2019, 'What It's Like to Be a Rabbi in Romania' (read Dec 10): "
    "Rabbi Naftali Deutsch came in 1999, and 'Shortly after we came, I became rabbi in a beautiful synagogue, the oldest in "
    "Bucharest, around 200 years old' (Yeshua Tova, built 1827). The shul gets the year the shliach began serving it. Low: "
    "'shortly after' may mean 2000. Its chabad.org listing went up Apr 6 2009.")

print(json.dumps(out, ensure_ascii=False, indent=1))
