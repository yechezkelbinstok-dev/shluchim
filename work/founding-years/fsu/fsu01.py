# Batch fsu-01 (Dec 8): the former Soviet Union outside Russia and Ukraine (Central Asia, Belarus, Moldova, the Baltics,
# the Caucasus; 70 listings). Sources: Lechaim (the FJC's monthly, lechaim.ru/ARHIV, plain fetch), CrownHeights.info and
# ChabadInfo.com (their WordPress JSON, plain fetch), Chabadpedia (one Firecrawl call), and The Rebbe's Impact records.
# Run from the repo root *before* merging batches/fsu-01.json, or the "Was ... Earlier note" parts get doubled.
# python3 work/founding-years/fsu/fsu01.py > work/founding-years/batches/fsu-01.json
import json, urllib.parse

FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))['dates']
RS = json.load(open('web/data/research.json'))
ROWS = {str(r[0]): r for r in (RS['rows'] if isinstance(RS, dict) else RS)}
TRI = "The Rebbe's Impact (therebbesimpact.com, from Merkos L'Inyonei Chinuch's records)"


def lech(path):
    return f"https://lechaim.ru/ARHIV/{path}"


def cpd(title):
    return 'https://chabadpedia.co.il/wiki/' + urllib.parse.quote(title.replace(' ', '_'))


def base(i):
    if i in FY:
        return dict(FY[i])
    r = ROWS[i]
    return {'name': r[1], 'city': r[2], 'shetach': r[3], 'note': '', 'people': []}


def was(i):
    o = FY.get(i)
    if not o:
        return " Was not in the founding-years file (no year)."
    return f" Was {o.get('year') or 'no year'} {o.get('confidence')}. Earlier note: " + o.get('note', '')


def e(i, year, conf, source, note, people=None, how='stated', **kw):
    d = base(i)
    d.update({'year': year, 'confidence': conf, 'source': source, 'how': how, 'note': note + was(i)})
    for k in ('by', 'after', 'date', 'hebrewYear', 'hebrewDate'):
        d.pop(k, None)
    d.update(kw)
    if people:
        d['people'] = people
    return i, d


def add(i, text):
    d = base(i)
    d['note'] = d['note'] + ' Checked Dec 8 (fsu-01): ' + text
    return i, d


def P(name, role='director', **kw):
    return dict(name=name, role=role, **kw)


B = dict([
    # ---- Kazakhstan
    e('249280', 1999, 'high', lech('128/fede.htm'),
      "Lechaim (the FJC's monthly), December 2002 (issue 128), its FJC news page: 'ШКОЛЕ «ОР АВНЕР» ТРИ ГОДА. Минувшей "
      "осенью еврейский учебно-воспитательный комплекс Алматы «Ор Авнер – Хабад-Любавич, Гершуни» отметил день рождения: "
      "три года назад он начал свою работу с сорока учениками' (Or Avner school is three: this past autumn Almaty's Jewish "
      "educational complex 'Or Avner – Chabad-Lubavitch, Gershuni' marked its birthday; it began three years ago with forty "
      "pupils). So it began in autumn 1999, the year Merkos's record gives too."),
    e('251606', 2001, 'medium', lech('137/fede.htm'),
      "Lechaim, September 2003 (issue 137), FJC news: 'Третий год подряд в бывшей столице Казахстана Алма-Ате работал "
      "летний детский лагерь при еврейском учебно-воспитательном комплексе «Гершуни»' (for the third year running, a "
      "children's summer camp of the Gershuni Jewish educational complex, i.e. Or Avner Chabad, ran in Almaty). The third "
      "summer was 2003, so the first was 2001. Medium: that this is the camp the listing names (put up 6 Jan 2005 in a batch "
      "upload) is likely but not stated."),
    e('249353', 1994, 'medium', 'https://beismoshiach.org/articles/chabad-empire-in-kazakhstan.html',
      "A community's year is its first Chabad rabbi's: Rabbi Yeshaya Cohen came to Almaty in Av 5754 (1994; see the Jewish "
      "Center Chabad Lubavitch listing, 4936718, high). Merkos's record for this listing gives 1999 (" + TRI + "), probably "
      "the community's own start as an organization. Earlier people: Beis Moshiach's 2019 interview with the Cohens (also "
      "on ChabadInfo.com, 'The Chabad Empire In Kazakhstan'): 'R' Hillel Liberow, was rav of the community and a shochet "
      "in Alma Ata for many years. He remained on shlichus there until his passing in 5743' (8 Cheshvan 5743, 25 Oct 1982, per Chabadpedia). Whether Soviet-era "
      "Chassidim like him set a year is a question for the owner; not used for now.",
      [P('Rabbi Yeshaya Elazar Cohen', 'founder', **{'from': '1994'}),
       P('Rabbi Hillel Liberow', 'rav (Soviet era)', note='until his passing on 8 Cheshvan 5743 (25 Oct 1982)')], how='same-place'),
    e('4936729', 2019, 'high', 'https://chabadinfo.com/news/75th-yahrtzeit-new-shluchim-to-kazakhstan/',
      "ChabadInfo.com, 20 Aug 2019 ('75th Yahrtzeit, New Shluchim to Kazakhstan'): 'Rabbi Mordechai and Shoshana Morosow "
      "with their three children, landed last night in Almaty, on their way to the city of their Shlichus ... This is the "
      "seventh Chabad house in Kazakhstan ... It will open in the city of Shymkent.' Merkos's center record gives 2019 as "
      "well (its record for the couple says 2018, and a 2024 Chabad.org story says 'In 2018 ... moved to the region'); the "
      "news from the time says August 2019.",
      [P('Rabbi Mordechai Aharon Morozow', **{'from': '2019'}), P('Shoshana Morozow', **{'from': '2019'})], date='2019-08'),
    e('4936722', 2015, 'medium', 'https://chabadinfo.com/news/chabad-karaganda-celebrates-anniversary/',
      "ChabadInfo.com, 19 Jul 2016 ('Chabad Karaganda Celebrates Anniversary'): 'One year ago, a renaissance of Jewish life "
      "was successfully launched in Karaganda with the opening of the Chabad House of Karaganda', with the emissaries "
      "'Rabbi Asher and Mrs. Rachel Tumarkin'. Merkos gives 2015 for both the center and the Tumarkins (" + TRI + "). "
      "Earlier people: Lubavitch.com, 11 Aug 2008 (CrownHeights.info 13167, 'Chabad to Open New Center in Kazakhstan'): "
      "'Rabbi Chaim Shalom and Chaya Mushka Segal ... will be leaving their native Israel after the High Holy Days to serve "
      "the local Jewish community', where an Ohr Avner school with 100 pupils already ran. Whether the Segals came, and for "
      "how long, was not found; if they did, the year would be 2008. Medium until that is settled. Before that only visits: "
      "Lechaim, June 2002, shluchim ran the Pesach seders in Karaganda and five other cities.",
      [P('Rabbi Asher Eliyahu Tumarkin', **{'from': '2015'}), P('Rachel Chaya Tumarkin', **{'from': '2015'}),
       P('Rabbi Chaim Shalom Segal', 'announced', seen='2008', note='announced Aug 2008; arrival not confirmed')]),
    e('4936723', 2009, 'low', 'https://therebbesimpact.com/',
      TRI + ": its 'Chabad Center' record 'Chabad Kostanay' gives 2009, but its record for the shluchim, Menachem Mendel "
      "and Dvora Zalmanov, gives 2015, and who ran it from 2009 was not found. Before that only visits (Lechaim, May 2001 "
      "and June 2002: visiting rabbis ran the Pesach seders in Kostanay). Low: Merkos's two records disagree.",
      [P('Rabbi Menachem Mendel Zalmanov', **{'from': '2015'}), P('Dvora Zalmanov', **{'from': '2015'})], how='list'),
    e('4936727', 2002, 'medium', 'https://therebbesimpact.com/',
      TRI + ": its 'Chabad Center' record 'Chabad Pavlodar' gives 2002 (owner, Dec 7: use it when there isn't a better "
      "source). No record for a couple. Beis Moshiach, 2019: 'Rabbi Shimon Ash who directs the activities in the Pavlodar "
      "area', brought out by the Astana shliach. Medium until a source from the time turns up.",
      [P('Rabbi Shimon Ash', seen='2019')], how='list'),
    # ---- Belarus
    e('249351', 2004, 'high', lech('143/FEDE/36.htm'),
      "Lechaim, March 2004 (issue 143), FJC news: 'В конце января раввин – посланник Любавичского движения Шарон Эршко с "
      "супругой Лиорой прибыли в ... Оршу' (at the end of January Rabbi Sharon Ershko, an emissary of the Lubavitch "
      "movement, and his wife Liora arrived in Orsha). Merkos's record says 2026 (wrong: the listing has been up since 6 Jan "
      "2005).", [P('Rabbi Sharon Ershko', **{'from': '2004'}), P('Liora Ershko', **{'from': '2004'})], date='2004-01'),
    e('249349', None, 'range', lech('180/region.htm'),
      "Lechaim, April 2007 (issue 180), on a Torah celebration in Grodno: 'приехали раввины – посланники Любавичского Ребе "
      "в Бобруйске, Бресте, Минске, Могилеве, Орше' (rabbis came, the Lubavitcher Rebbe's emissaries in Bobruisk, Brest, "
      "Minsk, Mogilev, Orsha). So there was a Chabad rabbi in Bobruisk by April 2007, and the listing has been up since 6 "
      "Jan 2005; who he was and when he came was not found. Merkos gives 2010 for the center and for Shaul and Mina Hababo; "
      "Chabadpedia (" + cpd('בוברויסק') + "): 'משנת תשע\"ד פועלים רשמית שם שלוחי הרבי הרב שאול ורעייתו הרבנית מינדי "
      "חבבו' (from 5774, 2014, the Hababos officially serve there). Those are later people, so no year: by 2005.",
      [P('Rabbi Shaul Hababo', **{'from': '2010'}), P('Mina Hababo', **{'from': '2010'})], how='range', by=2005),
    e('817733', 2004, 'medium', 'https://therebbesimpact.com/',
      TRI + ": its 'Chabad Center' record 'Chabad Jewish Center' (Mogilev) gives 2004, and its record for Menachem Mendel "
      "and Rivka Alperovitch gives 2004 too. Lechaim, April 2007 (issue 180, " + lech('180/region.htm') + ") names a "
      "Lubavitcher emissary in Mogilev then. The listing went up 26 Jan 2009. Medium until a source from the time turns up.",
      [P('Rabbi Menachem Mendel Alperovitch', **{'from': '2004'}), P('Rivka Alperovitch', **{'from': '2004'})],
      how='list'),
    # ---- Latvia
    e('157624', 2002, 'high', lech('128/fede.htm'),
      "Lechaim, December 2002 (issue 128), FJC news: 'Минувшей осенью евреев Риги ожидал сюрприз: в городе открылось "
      "кошерное кафе «Лехаим»' (this past autumn a surprise awaited Riga's Jews: a kosher café 'Lechaim' opened in the "
      "city). Autumn 2002."),
    e('119244', 1995, 'high', lech('94/fede.htm'),
      "Lechaim, February 2000 (issue 94), on Riga's Chabad school: 'С приездом в Ригу в 1992 году раввина Мордехая "
      "Глазмана и его супруги Ривки начинается активная работа, целью которой является создание школы ... Уже в 1995 году "
      "были открыты детский сад и два класса школы «Хабад-Любавич»' (with Rabbi Mordechai Glazman's and his wife Rivka's "
      "arrival in Riga in 1992 work began to create a school ... already in 1995 the kindergarten and two classes of the "
      "'Chabad-Lubavitch' school opened)."),
    e('119245', 1995, 'high', lech('94/fede.htm'),
      "Lechaim, February 2000 (issue 94), on Riga's Chabad school: 'Уже в 1995 году были открыты детский сад и два класса "
      "школы «Хабад-Любавич»' (already in 1995 the kindergarten and two classes of the 'Chabad-Lubavitch' school opened)."),
    e('117907', 1992, 'high', lech('94/fede.htm'),
      "Lechaim, February 2000 (issue 94): 'С приездом в Ригу в 1992 году раввина Мордехая Глазмана и его супруги Ривки' "
      "(with the arrival in Riga in 1992 of Rabbi Mordechai Glazman and his wife Rivka). Chabadpedia (" + cpd('לטביה') +
      "): 'השליח ... הוא הרב מרדכי גלזמן ורעייתו רבקה אשר הגיעו בשנת תשנ\"ב' (arrived in 5752). Merkos gives 1992 for the "
      "center and the Glazmans. Three sources agree, one from eight years after.",
      [P('Rabbi Mordechai Glazman', 'founder', **{'from': '1992'}), P('Rivka Glazman', 'founder', **{'from': '1992'})],
      hebrewYear=5752),
    e('5678212', 2022, 'low', 'https://crownheights.info/chabad-news/827745/jurmala-latvian-resort-city-welcomes-new-rabbi/',
      "Merkos gives 2022 for the center and for Menachem Mendel and Shoshana Bluma Zilbershtrom (" + TRI + "), and the "
      "chabad.org listing went up 14 Nov 2022. But CrownHeights.info, 3 Jul 2023 ('Jurmala: Latvian Resort City Welcomes "
      "New Rabbi'): the Zilbershtroms 'have arrived from Israel ... Their newly establish Chabad House', the new rabbi 'will "
      "be acting alongside the current synagogue's rabbi'. So they were named in 2022 and came in summer 2023; nobody "
      "earlier was found. Low (2022 or 2023).",
      [P('Rabbi Menachem Mendel Zilbershtrom', **{'from': '2023'}), P('Shoshana Bluma Zilbershtrom', **{'from': '2023'})],
      how='list'),
    # ---- Azerbaijan
    e('118599', 2001, 'medium', lech('181/region.htm'),
      "Lechaim, May 2007 (issue 181), on Azerbaijan: 'шесть лет назад в Баку приехал раввин Меир Брук – посланник "
      "Любавичского Ребе' (six years ago Rabbi Meir Brook, the Lubavitcher Rebbe's emissary, came to Baku). May 2007 less "
      "six years is 2001. Merkos's 2003 is when the community center and synagogue opened (Lechaim, April 2003: opened in "
      "March 2003). A community's year is its first Chabad rabbi's. Medium: 'six years ago' is a round count.",
      [P('Rabbi Meir Brook', 'founder', **{'from': '2001'}), P('Sarit Brook', 'founder', **{'from': '2001'})]),
    e('433796', 2006, 'low', lech('181/region.htm'),
      "Lechaim, May 2007 (issue 181), its visit to Sumgait: 'не так давно у них появился свой молодой раввин, посланник "
      "Любавичского Ребе Менахем-Мендл Лейхтер' (not long ago they got their own young rabbi, the Lubavitcher Rebbe's "
      "emissary Menachem-Mendl Leichter). The chabad.org listing went up 6 Oct 2006. Low: the year is the listing's, "
      "backed by 'not long ago' in May 2007.",
      [P('Rabbi Menachem Mendel Leichter', seen='2007')], how='first-mention'),
    # ---- notes only
    add('117887', "Earlier people (Chabadpedia, " + cpd('טשקנט') + "): Chassidim came to Tashkent from summer 5701 (1941) as "
        "war refugees and kept a Chabad community there for decades; 'הרב שניאור זלמן גרליק רב קהילת חב\"ד בטשקנט בתקופת "
        "מלחמת העולם השניה' (Rabbi Shneur Zalman Garelik, rav of the Chabad community in Tashkent in WWII). Whether that "
        "Soviet-era community sets the year is a question for the owner; not used for now. Rabbi Abba Dovid Gurevitch, "
        "the shliach from 1990, was expelled in 2008."),
    add('249317', "Earlier people (Chabadpedia, " + cpd('סמרקנד') + "): the Rebbe Rashab's emissaries Rabbi Shlomo Yehuda "
        "Leib Eliezrov and Rabbi Avraham Chaim Naeh (who came in 5671, 1911, to take his uncle Eliezrov's place), and the "
        "Rebbe Rayatz's emissary Rabbi Simcha Gorodetsky, who founded a Talmud Torah on arriving in 5686 (1926); in the "
        "1990s 'הרב עמנואל שמעונוב - שליח ורב העיר' (Rabbi Emanuel Shimonov, shliach and the city's rabbi). Whether "
        "pre-Soviet emissaries set the year is a question for the owner. Not dated for now."),
    add('237922', "Chabadpedia (" + cpd('גאורגיה') + "): the first emissary was Rabbi Shmuel Levitin, sent in 5676 (1916) "
        "to Kutaisi by the Rebbe Rashab; Chabad emissaries served there until 1946. In Tbilisi: 'בשנת תשס\"ה הגיעו לעיר "
        "הבירה טבילסי הרב מאיר וציפי קוזלובסקי וייסדו בה בית חב\"ד' (in 5765, 2005, Meir and Tzipi Kozlovsky came and "
        "founded a Chabad house; Merkos says 2003 for them). Ours stays 1987 (Merkos) until the owner says whether pre-war "
        "emissaries set the year."),
    add('249363', "CrownHeights.info, 15 Apr 2010: 'Rabbi Reichman, who has served in Bishkek since 2002'. Merkos gives 2000 "
        "for Arye and Ester Raichman and 1998 for the community. Who led it in 1998 was not found. Not changed."),
    add('118417', "Merkos gives 2001 for Shmuel and Chana Kot. CrownHeights.info, 10 May 2007: 'Chief Rabbi Shmuel Kot, the "
        "country's first Rabbi since the early 1940s'; the synagogue opened 16 May 2007. Not changed."),
    add('249350', "Merkos gives 2003 for Yitzchak and Nechama Kofman too. CrownHeights.info, 28 Aug 2007: 'Chief Rabbi of "
        "Grodno Itzak Kofmann ... ever since arriving here to serve as a Chabad Lubavitch emissary'. Not changed."),
    add('7239104', "ChabadInfo.com, 26 Jan 2026: 'Shifra Pewnser, the newly appointed Chabad emissary to Klaipeda'. So the "
        "shluchim began in 2025 or 2026; the listing (13 Apr 2026) stays the fallback. Earlier: a 'first community-wide "
        "Shabbaton' in Klaipeda in 2006 (CrownHeights.info, 3 Mar 2006), a visit."),
    add('4936718', "Earlier people: R' Hillel Liberow, a Chassid, was rav and shochet in Alma Ata until his passing on 8 Cheshvan 5743 "
        "(25 Oct 1982) (Beis Moshiach, 2019; Chabadpedia). Not used. Owner, Dec 8: earlier eras like this were separate periods, not necessarily continuous to today, like the shadarim (shluchei derabanan) sent to places in Ukraine; so they don't set the year."),
])

# keep the old people lists where none were given
for i, d in B.items():
    if 'people' not in d and i in FY and FY[i].get('people'):
        d['people'] = FY[i]['people']
# owner, Dec 8: the earlier shluchim are their own history records (the wording above was written before he answered)
R = ("Owner, Dec 8: the Rebbeim's earlier shluchim are part of the full history: each is its own record, with its own "
     "start and end, in data/history-records.json (a record can simply end). Today's center keeps its own year.")
REPS = {"Whether Soviet-era Chassidim like him set a year is a question for the owner; not used for now.": R,
        "Whether that Soviet-era community sets the year is a question for the owner; not used for now.": R,
        "Whether pre-Soviet emissaries set the year is a question for the owner. Not dated for now.": R + " Not dated for now.",
        "Ours stays 1987 (Merkos) until the owner says whether pre-war emissaries set the year.": "Ours stays 1987 (Merkos). " + R,
        "Not used; question for the owner.": "Not used. " + R}
for d in B.values():
    for x, y in REPS.items():
        d['note'] = d['note'].replace(x, y)
print(json.dumps(B, indent=1, ensure_ascii=False))
