# Batch ru-03 (Dec 8): research on the 70 Russian listings left without a year after ru-01/ru-02 (32 batch,
# 17 fallback, 14 by2004, 4 range, 3 open). Run from the repo root *before* merging batches/ru-03.json.
import json

FY = json.load(open('data/founding-years.json'))['centers']
F = "(read Dec 8, the quote checked on the page)"
FC = "(found Dec 8 through a Firecrawl search, the quote re-checked on the page with a plain fetch)"
FJC = "FJC (the Federation of Jewish Communities of the CIS, Chabad's umbrella body), "
FEOR = "FEOR (the Federation of Jewish Communities of Russia, Chabad's umbrella body there), its page for "
F770 = "fond770.ru (Fund 770, Russian Chabad's site), its interview series with rabbis, "


def e(i, year, conf, source, note, people=None, how='stated', **kw):
    old = FY[i]
    d = dict(old)
    d.update({'year': year, 'confidence': conf, 'source': source, 'how': how,
              'note': note + f" Was {old.get('year') or 'no year'} {old['confidence']}. Earlier note: " + old['note']})
    d.update(kw)
    if people:
        d['people'] = people
    return i, d


def add(i, text):
    d = dict(FY[i])
    d['note'] = d['note'] + ' Research Dec 8 (ru-03): ' + text
    return i, d


B = dict([
    # ---- fallback ----
    e('2104600', 2007, 'low', 'https://www.kommersant.ru/doc/999978',
      f"Kommersant, June 12, 2007 {F}: Rabbi Tzvi Hershkovich has just come to Ivanovo, and 'Прежде у общины своего "
      "раввина не было' (before that the community had no rabbi of its own). Kavkaz-uzel (2009) calls him FEOR's rabbi. "
      "He moved on (Stavropol, by 2009); later Rabbi Ruppo of Kostroma served Ivanovo (FJC, 2015) and Rabbi Shalamov "
      "from Feb 2019. LOW: one press report, and nothing ties the current listing (up Jan 2013) to him directly.",
      [{'name': 'Rabbi Tzvi Hershkovich', 'role': 'first rabbi', 'from': '2007'}]),
    e('1018094', 2001, 'medium', 'https://chabadpedia.co.il/wiki/%D7%96%D7%9C%D7%9E%D7%9F_%D7%92%D7%95%D7%A8%D7%91%D7%99%D7%A5%27',
      "Chabadpedia, the article on Rabbi Gurevich: 'בשנת תשס\"א התמנה לשמש כרב הראשי של מערב סיביר והעיר טיומן' (in "
      "5761 he was appointed chief rabbi of West Siberia and the city of Tyumen). Rabbi Gorelik (2011, FJC and STMEGI) "
      "was a successor. Chabadpedia alone, so MEDIUM.", hebrewYear=5761),
    e('436791', 2006, 'high', 'https://fjc-fsu.org/news/ulyanovsk-rabbi-opens-house-heart-city-teenagers/',
      f"{FJC}news, July 6, 2016 {F}: 'ten years ago, in 2006, without a rabbi and a synagogue ... That is when rabbi "
      "Yosef Morozov and his wife Suri came'. The listing went up Oct 18, 2006.",
      [{'name': 'Rabbi Yosef Morozov', 'role': 'founder', 'from': '2006'}]),
    e('6597990', 2024, 'medium', 'https://fjc-fsu.org/',
      f"{FJC}news, Dec 3, 2024 {F}: Rabbi Paer appointed to Naberezhnye Chelny; the listing went up Oct 30, 2024. "
      "FEOR has a community there since 2001 but names no earlier Chabad rabbi, so MEDIUM."),
    e('6764367', 2021, 'medium', 'https://fjc-fsu.org/',
      f"{FJC}news, Nov 9, 2025 {F}: 'Since arriving in 2021, Rabbi Tkach'. The community itself formed in 1996 (FEOR) "
      "with no earlier Chabad rabbi named, so MEDIUM.",
      [{'name': 'Rabbi Tkach', 'role': 'rabbi', 'from': '2021'}]),
    e('7085241', 2024, 'high', 'https://fjc-fsu.org/',
      f"{FJC}news, Jan 5, 2025 {F}: the Chabad House opened on the 5th night of Chanukah 2024, and Rabbi Kleinberg "
      "was appointed 'to establish the new Chabad House'.",
      [{'name': 'Rabbi Kleinberg', 'role': 'founder', 'from': '2024'}], date='2024-12'),
    add('579606', "Rabbi Tzvi Hershkovich was FEOR's chief rabbi of Stavropol until he was expelled in March 2009 "
        "(he had been in Ivanovo in June 2007); Rabbi Nesterov later (chief rabbi by 2015; fond770, 2020). The listing "
        "went up Oct 2007. Not dated closely enough; left fallback."),
    e('5276354', 2021, 'high', 'https://fond770.ru/about/blog/intervyu-s-ravvinami/',
      f"{F770}Rabbi Boroda {F}: 'В 2021 году мы открыли синагогу и воскресную школу' (in 2021 we opened the synagogue "
      "and Sunday school). The listing went up Oct 12, 2021; FJC (Jan 2024) says 'about two years ago'.",
      [{'name': 'Rabbi Boroda', 'role': 'founder', 'from': '2021'}]),
    e('4935712', 2010, 'medium', 'https://fjc-fsu.org/',
      f"{FJC}news, July 19, 2021 {F}: 'In 2010, the new Jewish community was established'; jeps.ru (23.03.2011) "
      "'Пурим в новой синагоге в Московском районе' (Purim in the new synagogue in the Moskovsky district). Rabbi "
      "Chitrik himself came in 2012 (fond770, Apr 24, 2023), so the founding rabbi is not named; MEDIUM."),
    e('6671666', None, 'range', 'http://old.jeps.ru/modules.php?name=News&file=article&sid=7940',
      f"jeps.ru sid 7940 (24.04.2011) {F}: the Seder at the community center on Vasilyevsky Island led by Rabbi "
      "Tolochinsky; jeps.ru sid 7402 (22.10.2010) still calls him only 'ректором петербургской ешивы' (rector of the "
      "St. Petersburg yeshiva). Rabbi Chitrik says the district branches began opening about 2011. So 2010-2011. "
      "The listing went up Dec 2024.", after=2010, by=2011),
    e('417748', 2000, 'high', 'https://evreinn.tilda.ws/',
      f"The Nizhny Novgorod community's own site {F}: 'Еврейский детский сад «Ган Менахем» Открыт с 2000 года' (open "
      "since 2000)."),
    # ---- by2004 ----
    e('118864', 2000, 'high', 'https://www.stmegi.com/',
      f"STMEGI and Lechaim news {F}: 'Средняя школа «Ор Авнер» Нижнего Новгорода была открыта в 2000 году' (the Or "
      "Avner school of Nizhny Novgorod opened in 2000)."),
    e('118865', 2002, 'medium', 'https://oravner63.com/?page_id=422',
      f"The school's official information page {FC}: 'Дата создания образовательной организации | 2002 г.' (founded "
      "2002); the registry has 30.04.2002. A legal founding date, so MEDIUM."),
    e('119572', 1991, 'medium', 'https://lechaim.ru/ARHIV/110/',
      f"Lechaim (FEOR's magazine) no. 110, its 10th anniversary {F}: 'В 1991 году ... Луиза Бреслер создала' (Luiza "
      "Bresler founded it in 1991); the ORT St. Petersburg page says she founded it 'при активном содействии «Ор Авнер "
      "Хабад Любавич»' (with Or Avner Chabad Lubavitch's active help). Rabbi Pewzner came only in 1992, so MEDIUM.",
      [{'name': 'Luiza Bresler', 'role': 'founder', 'from': '1991'}]),
    add('118244', "Rabbi Yitzchak Roitman has been Bryansk's rabbi since 1992 (jewish.ru interview 10286, 2001; "
        "Lechaim no. 92 in FEOR's news); whether he came as Chabad's is not stated. Rabbi Zaklas came in 2006. "
        "Left by2004."),
    # ---- batch ----
    e('6211984', 2022, 'high', 'https://krasnogorsk770.ru/',
      f"The community's own site {F}: 'Община «Шней Ор» была основана 19 мая 2022 года' (founded May 19, 2022).",
      date='2022-05-19'),
    e('251393', 2001, 'high', 'https://feor.ru/administrative-units/volgograd/',
      f"{FEOR}Volgograd {F}: 'С декабря 2001 года работает дошкольная группа «Ган Геула»' (the Gan Geula preschool "
      "group works since December 2001); Lechaim no. 128 says 'Около года работает' (working about a year).",
      date='2001-12'),
    e('251128', 2001, 'high', 'https://fond770.ru/about/blog/intervyu-s-ravvinami/',
      f"{F770}Rabbi Meir Fischer (Feb 10, 2022) {F}: 'В 2001 году мы приехали туда и открыли ешиву для подростков' "
      "(in 2001 we came there and opened a yeshiva for teenagers).",
      [{'name': 'Rabbi Meir Fischer', 'role': 'founder', 'from': '2001'}]),
    e('249466', 2000, 'high', 'https://xn----8sbgm3bcof.xn--p1ai/doshkolnoe_otdelenie/',
      f"The Orenburg school's own site {F}: 'Школа «ОР-АВНЕР» была создана в 2000 г. и начала свою деятельность 1 "
      "сентября 2000 г.' (founded 2000, opened Sept 1, 2000; license of Dec 15, 2000). FJC (Dec 2026) counts a 25th "
      "anniversary, which would mean 2001; the school's own date is kept.", date='2000-09-01'),
    e('251184', 2000, 'high', 'https://xn----8sbgm3bcof.xn--p1ai/doshkolnoe_otdelenie/',
      f"The Orenburg school's own site {F}: 'Детский сад ОР-АВНЕР был открыт вместе со школой' (the kindergarten "
      "opened together with the school, 2000); jewish.ru 109984 (June 2007): 'Первых ребят приняли весной 2000 года' "
      "(the first children came in spring 2000)."),
    e('250918', 1995, 'low', 'https://oravner32.ru/index_osn_svedeniya.html',
      f"Its parent body, the Or Avner primary school of Bryansk (school plus preschool section) {F}: 'Дата создания: "
      "25 июля 1995 года' (founded July 25, 1995). The kindergarten's own start is not dated, so LOW."),
    add('249424', "Rabbi Stiefel came about 2012 (FJC, 2015: 'three years ago'; 'A rabbi in Lipetsk is still a pretty "
        "novel concept'), after the listing date. Left batch."),
    add('251070', "Beit Chabad Sokolniki opened March 6, 2019 (FEOR, mos.ru), after the listing date; may be a "
        "re-opening. Left batch."),
    add('251073', "vsesinagogi gives 2012 and its VK group 2016, both after the listing date. Left batch."),
    add('251256', "Rabbi Ash came in 2007 and opened the Primorsky center Oct 29, 2011 (jeps.ru sid 8298; "
        "Chabadpedia 5771). Which center this listing is isn't clear. Left batch."),
    add('249409', "jewish.ru events/955 reports the Khabarovsk school's first bell on Sept 1, but its page date "
        "(11.05.2000) is unreliable. Left batch."),
    # ---- open ----
    e('extra-moscow-chistye-prudy', 2020, 'high', 'https://fond770.ru/about/blog/intervyu-s-ravvinami/',
      f"{F770}Rabbi Kuperman (Oct 29, 2020) {F}: 'Первая наша молитва прошла в Пурим ... через пару дней ... "
      "закрываться из-за пандемии коронавируса' (our first prayer was on Purim; a couple of days later we had to close "
      "for the pandemic), so Purim 2020.", [{'name': 'Rabbi Kuperman', 'role': 'founder', 'from': '2020'}],
      date='2020-03'),
    add('extra-moscow-izmailovo', "Rabbi Bar has been in Moscow about 20 years (2020 interview), but nothing dates "
        "Izmailovo. Left open."),
    # ---- corrections ----
    e('249460', 2001, 'medium', 'https://fond770.ru/about/blog/intervyu-s-ravvinami/',
      f"{F770}Rabbi Zaklos of Novosibirsk {F}: '1 сентября 2001 года приняли первых учеников' (the first pupils came "
      "Sept 1, 2001)."),
    e('250830', 2001, 'medium', 'https://fond770.ru/about/blog/intervyu-s-ravvinami/',
      f"{F770}Rabbi Zaklos of Novosibirsk {F}: '1 сентября 2001 года приняли первых учеников' (the first pupils came "
      "Sept 1, 2001)."),
    add('251635', "Rabbi Zaklos (fond770) dates the school's first pupils to Sept 1, 2001; the kindergarten is not "
        "dated there. Left as is."),
    add('118481', "vechufa.ru has Rabbi Krichevsky coming in Jan 2000; FEOR's bio says 1999. Left HIGH 1999."),
])
for k, v in B.items():
    if v.get('year') is None:
        v.pop('year', None) if v['confidence'] not in ('range',) else None
print(len(B))
json.dump(B, open('work/founding-years/batches/ru-03.json', 'w'), ensure_ascii=False, indent=1)
