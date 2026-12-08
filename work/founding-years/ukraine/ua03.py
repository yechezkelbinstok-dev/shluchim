# Batch ua-03 (Dec 8): Ukraine, third round, from the federation's own site, fjc.org.ua (owner, Dec 8, passing on the
# earlier session's lead: "Best new source: the Ukrainian federation's own site (fjc.org.ua) ... It's what should date
# most of the remaining schools and kindergartens. I graded it high"). Read through Firecrawl (plain fetch is refused).
#   python3 -I work/founding-years/ukraine/ua03.py  -> work/founding-years/batches/ua-03.json, applied with add.py
import json
import sys
from collections import Counter

sys.path.insert(0, 'work/founding-years/ukraine')
H = {}
exec(open('work/founding-years/ukraine/ua02.py').read().split('\nB = dict([')[0], H)  # (ua02's helpers, not its batch)
e, rng, keep, who, FY, L = H['e'], H['rng'], H['keep'], H['who'], H['FY'], H['L']
FJC, fjc = H['FJC'], H['fjc']
F = "(read Dec 8 through Firecrawl, the quote checked on the page)"
LN = H['LN']
def SCH(aid):  # a school's own page under the federation's "Еврейские школы" list (aid 2835188)
    return f'https://www.fjc.org.ua/templates/section_cdo/aid/{aid}/jewish/page.htm'
BATCH = "Its chabad.org listing went up Jan 6 2005, in a batch (not used)."

B = dict([
    e('249726', 2000, 'stated', fjc(5375408), 'high',
      f"{FJC}, 'Частная еврейская школа \"Ор-Авнер \"Хабад Любавич\"' (Zaporozhye; {fjc(5375408)}) {F}: 'Частная "
      "еврейская школа \"Ор-Авнер \"Хабад Любавич\" создана в 2000 году по инициативе раввина Н.Эрентроя и рабанит "
      "Д.Эрентрой. С 2001 года это специализированная школа «Хабад Любавич»' (the private Jewish school Ohr Avner Chabad "
      "Lubavitch was created in 2000 on the initiative of Rabbi N. Ehrentreu and Rebbetzin D. Ehrentreu; since 2001 it is "
      f"a specialized Chabad Lubavitch school). {BATCH} HIGH (the federation's own page).",
      [who('Rabbi Nochum Ehrentreu', 'founder', 2000), who('D. Ehrentreu', 'founder', 2000)]),

    e('1125565', 1997, 'stated', SCH(4404942), 'high',
      f"{FJC}, 'г. Житомир \"Частная гимназия «Ор Авнер»\"' ({SCH(4404942)}) {F}: 'Еврейская гимназия «Ор Авнер» была "
      "открыта 1 сентября 1997 года и на сегодняшний день является одним из образцовых учебных заведений г. Житомир' (the "
      "Jewish gymnasium Ohr Avner was opened on September 1 1997). Zhitomir's one Ohr Avner school, so this listing. Its "
      "chabad.org listing went up Feb 15 2010, long after (not used). HIGH (the federation's own page, to the day).",
      date='1997-09-01'),
    e('119612', 1998, 'stated', SCH(4404956), 'high',
      f"{FJC}, 'г. Николаев \"Николаевская специализированная частная школа I-III ст. \"Ор Менахем\"\"' ({SCH(4404956)}) "
      f"{F}: 'Школа была открыта в 1998 г.' (the school was opened in 1998). It agrees with {LN}Oct 1999 (no. 90, "
      "https://lechaim.ru/ARHIV/90/fede.htm): 'Стараниями Шолома Готлиба, под его руководством в Николаеве открыта школа "
      "\"Ор Менахем\"' (through Sholom Gottlieb's efforts the Ohr Menachem school was opened in Nikolayev); the Gottliebs "
      "came in 1996. HIGH (the federation's own page, agreeing with a report of the time)."),
    e('249764', 2003, 'stated', SCH(4412445), 'high',
      f"{FJC}, 'г. Черкассы \"Черкасская частная общеобразовательная школа I-III ступеней №770\"' ({SCH(4412445)}) {F}: "
      "'Черкасская частная общеобразовательная школа I-III ступеней №770 открыла свои двери 1 сентября 2003 года. Школа "
      "была создана по инициативе раввина Дова Аксельрот, посланника Любавического Ребе' (Cherkassy private school no. "
      "770 opened its doors on September 1 2003; it was created on the initiative of Rabbi Dov Axelrod, the Lubavitcher "
      "Rebbe's emissary). The page says the Ohr Avner fund pays for it and it hosted the Ohr Avner schools' seminar in "
      f"2006, so it is Cherkassy's Ohr Avner school. {BATCH} HIGH (the federation's own page, to the day).",
      [who('Rabbi Dov Axelrod', 'founder', 2003), who('Chana Axelrod', 'founder', 2003)], date='2003-09-01'),
    e('251719', 2001, 'stated', SCH(4405758), 'medium',
      f"{FJC}, 'г. Киев \"Частное учебное заведение \"Учебно-воспитательное объединение \"Перлына\"\"' ({SCH(4405758)}) "
      "{F}: 'Частное учебное заведение \"Учебно-воспитательное объединение \"Перлына\", начало свою историю деятельности "
      "с 2001 года' (the private school-and-kindergarten complex Perlyna began its work in 2001); 'C детского сада "
      f"воспитанники получают...' (from the kindergarten on). {BATCH} MEDIUM (the federation's own page, but the year is "
      "the whole complex's; the kindergarten is likely as old, not stated)."),
    e('119602', 1993, 'stated', SCH(4405676), 'high',
      f"{FJC}, 'г. Херсон \"Учебно-Воспитательное Объединение \"ХАБАД\"\"' ({SCH(4405676)}) {F}: 'Школа была основана в "
      "1993 году ... Организовал процесс создания школы и возглавлял ее в течение 17 лет (1993-2010 гг) ... Бронштейн "
      "Виталий Авраамович и помогал ему раввин Херсона и Херсонской области ... Иосиф Ицхак Вольф' (the school was "
      "founded in 1993; Vitaly Bronshtein set it up and headed it for 17 years, 1993-2010, helped by Kherson's rabbi "
      "Yosef Yitzchak Wolff). It agrees with the Wolffs' arrival in 1993. HIGH (the federation's own page)."),
    e('119608', 1991, 'stated', SCH(4405092), 'high',
      f"{FJC}, 'г. Киев \"Специализированная школа II-III ступени №325 \"Счастье\"' ({SCH(4405092)}) {F}: "
      "'Государственный еврейский учебный комплекс «Симха-Хабад» созданный в 1991 году по указанию Любавичского Ребе "
      "организацией «Цеирей Хабад» и Гос.Администрацией г. Киева' (the state Jewish school complex Simcha-Chabad, "
      "created in 1991 on the Lubavitcher Rebbe's instruction by Tzeirei Chabad and Kiev's city administration). "
      "The Rebbe's Impact (Merkos's records) gives 1992, perhaps the first classes. HIGH (the federation's own page)."),
    rng('249758', fjc(5524355),
        f"{FJC} on Vinnitsa's education ({fjc(5524355)}) {F}: 'В 1992 году в Виннице была открыта еврейская школа, которая "
        "на протяжении 15 лет своего существования выпустила 156 выпускников' (in 1992 a Jewish school opened in "
        "Vinnitsa, which in its 15 years has had 156 graduates). Its 2010 list of the Ohr Avner schools "
        f"({fjc(1150134)}) names it 'Общеобразовательная школа \"Яд Вээзер\"'; its school page ({SCH(4406270)}) says Ohr "
        "Menachem was founded in 2011 'на базе школы « Яд Веезер »' by Rabbi Shaul and Chana Horowitz. So the listed "
        "school (Jan 2005) is the community's 1992 school, which became Chabad's after the Horowitzes came in September "
        "2002 (249716); when exactly is not stated. Its chabad.org listing went up Jan 6 2005, in a batch, so by then.",
        after=2002, by=2005),
    e('118700', 1994, 'stated', fjc(1150159), 'high',
      f"{FJC} on Donetsk's kindergarten, in its 2010 list of the Ohr Avner kindergartens ({fjc(1150159)}) {F}: "
      "'Еврейский детский сад «Ган-Менахем» ... Национальный еврейский детский сад \"Ган Менахем\" был открыт в 1994 году' "
      "(the national Jewish kindergarten Gan Menachem was opened in 1994). HIGH (the federation's own page)."),
    e('251634', 1999, 'stated', fjc(1150162), 'high',
      f"{FJC} on Lugansk's kindergarten, in its 2010 list of the Ohr Avner kindergartens ({fjc(1150162)}) {F}: "
      "'Детский сад «Бейт Менахем» создан в 1999 году' (the Beit Menachem kindergarten was created in 1999). It is the "
      "one Jewish kindergarten the federation lists for Lugansk, so this listing; the Gopins came to Lugansk in 1999. "
      f"{BATCH} HIGH (the federation's own page)."),
    e('119296', 1996, 'stated', fjc(1394905), 'medium',
      f"{FJC} on Kherson, its year-by-year history of the community's revival (2010; {fjc(1394905)}) {F}, under 1996: "
      "'Набор первой группы детского сада «Ор - Хана»' (the first group of the Ohr Chana kindergarten enrolled). But "
      f"its page on the kindergarten itself, 'Детский сад \"ОР Хана Хабад\", г. Херсон' (2010; {fjc(1150157)}) {F}, says "
      "'Дошкольное отделение учебно-воспитательного объединения «Хабад» было основано в 1999 году' (the preschool "
      "department of the Chabad school complex was founded in 1999). 1996 is kept: Lechaim, July 1999 (no. 87), already "
      "has Rabbi Wolff saying 'У нас действуют детские сады' (we have kindergartens), and 1999 may be when it became a "
      "department of the complex. MEDIUM (the federation's two pages disagree)."),
    rng('119220', fjc(1394905),
        f"{FJC} on Kherson, its year-by-year history (2010; {fjc(1394905)}) {F}: under 1994 'Получение школьного здания, "
        "ремонт его, организация учебного процесса в режиме 1 – 9 классов' (the school building received and classes 1 to "
        "9 organized), and under 1996 'Первый выпуск учащихся 11 класса общеобразовательной еврейской школы №59' (the "
        "first 11th-grade graduates of Jewish school no. 59). So the upper classes began in 1994 or 1995. The federation's "
        f"page on the school complex ({SCH(4405676)}) dates the school itself to 1993.", after=1994, by=1995),
    e('117987', 1992, 'stated', fjc(1394905), 'high',
      f"{FJC} on Kherson, its year-by-year history of the community's revival (2010; {fjc(1394905)}) {F}, under 1992: "
      "'Приезд раввинов ХАБАДА Авроома Вольфа и Давида Мондшайна. Ремонт и обустройство синагоги. Организация бесплатного "
      "питания для малоимущих' (the arrival of the Chabad rabbis Avraham Wolff and David Mondshine; the synagogue "
      f"repaired and fitted out; free meals for the poor organized). {FJC} on Rabbi Avraham Wolff ({fjc(1237679)}) {F}: "
      "'С 1992 г. по август 1998 г. осуществлял духовное руководство еврейской общиной Херсона' (from 1992 to August 1998 "
      "he was the spiritual leader of Kherson's Jewish community). Rabbi Yosef Yitzchak Wolff, its rabbi since, answered "
      "Shturem (2016) that he went out on shlichus in 5753 (Sept 1992 to Sept 1993), which fits. Chabadpedia has Avraham "
      "Wolff and his wife going to Kherson on 5 Tammuz 5754 (June 1994), after their wedding; the work began before. "
      "HIGH (the federation's own pages, two of them).",
      [who('Rabbi Avraham Wolff', 'founder', 1992), who('Rabbi David Mondshine', 'founder', 1992),
       who('Rabbi Yosef Yitzchak Wolff', 'director')]),
    keep('117885', f"Also (Dec 8): {FJC} on Rabbi Avraham Wolff ({fjc(1237679)}) {F}: 'В августе 1998 года принял "
         "руководство Одесской объединенной еврейской общиной, Одесской еврейской религиозной общиной «Шомрей Шабос»' (in "
         "August 1998 he took over the leadership of Odessa's united Jewish community and its religious community Shomrei "
         "Shabbos)."),
    keep('117994', f"Also (Dec 8): {FJC} on Nikolayev's community history (2011; {fjc(1402125)}) {F}: 'Новое развитие "
         "община получила в 1995 году с приездом раввина Шолома Готтлиба и ребецн Дины' (the community developed anew in "
         "1995 with the arrival of Rabbi Sholom and Rebbetzin Dina Gottlieb). His own '1996' (CrownHeights.info) is kept; "
         "1995 is noted."),
    keep('118455', f"Also (Dec 8): {FJC} on Lugansk's community history (2010; {fjc(1396063)}) {F}: 'Новая страница ... "
         "открылась в 1998 году с приездом в наш город посланника Любавического Ребе – Главного раввина Луганского региона "
         "Шалома Гопина и рабанит Ханы Гопин' (a new page opened in 1998 with the arrival of the Rebbe's emissary Sholom "
         "Gopin and Rebbetzin Chana Gopin). Like Lechaim's 2004 '1998', it is later than the July 1999 report of the time, "
         "which is kept."),
    e('251459', 2003, 'stated', fjc(1402237), 'high',
      f"{FJC} on Cherkassy's education (2011; {fjc(1402237)}) {F}: 'В июне 2003 г. создан еврейский детский сад на базе "
      "городского детского сада. В этом году д/сад отметил свой 5-летний юбилей' (in June 2003 a Jewish kindergarten was "
      "created on the base of a city kindergarten; this year it marked its fifth anniversary). Cherkassy's one Jewish "
      f"kindergarten on the federation's pages, so this listing. {BATCH} HIGH (the federation's own page, to the month).",
      date='2003-06'),
    e('119611', 1998, 'stated', fjc(1402127), 'high',
      f"{FJC} on Nikolayev's education (2011; {fjc(1402127)}) {F}: 'В 1998 году в Николаеве открылась общеобразовательная "
      "еврейская школа «Ор Менахем» и еврейский детский сад «Хая Мушка»' (in 1998 the Ohr Menachem Jewish school and "
      "the Chaya Mushka Jewish kindergarten opened in Nikolayev). HIGH (the federation's own page, by name)."),
    e('249763', 2004, 'stated', fjc(1402160), 'high',
      f"{FJC} on Poltava's education (2011; {fjc(1402160)}) {F}: 'В 2004 году в Полтаве открыт еврейский "
      "учебно-воспитательный комплекс «Ор-Авнер», включающий в себя детский сад и школу' (in 2004 the Ohr Avner Jewish "
      f"school complex, with a kindergarten and a school, opened in Poltava). {BATCH} HIGH (the federation's own page)."),
    e('251631', 2001, 'stated', fjc(1403378), 'high',
      f"{FJC} on Kirovograd's education (2011; {fjc(1403378)}) {F}: 'В 2001 году в Кировограде открыт еврейский "
      "учебно-воспитательный комплекс «Школа Ор-Авнер», включающий в себя детский сад и школу' (in 2001 the Ohr Avner "
      "school complex, with a kindergarten and a school, opened in Kirovograd). The school (249617) is dated Jan 2001 "
      f"from Lechaim. {BATCH} HIGH (the federation's own page)."),
    e('249647', 1999, 'stated', fjc(1149163), 'high',
      f"{FJC} on Lugansk's school, in its 2010 list of the Ohr Avner schools ({fjc(1149163)}) {F}: 'С 1999 года в "
      "Луганске открыта школа «Бейт Менахем» для еврейских детей из Луганска и Луганской области' (since 1999 the Beit "
      "Menachem school has been open in Lugansk). It agrees with the Rebbe's Impact (Merkos's records), which also gives "
      "1999. HIGH (the federation's own page, agreeing; was medium)."),
    e('118637', 2001, 'stated', fjc(1337529), 'high',
      f"{FJC} on Dneprodzerzhinsk (now Kamianske; 2010; {fjc(1337529)}) {F}: 'В 2001 году в Днепродзержинске "
      "организована еврейская община' (in 2001 a Jewish community was organized in Dneprodzerzhinsk); the page names "
      "its rabbi Levi Stambler and Rebbetzin Dina Stambler. CrownHeights.info (3 May 2006) has their school inaugurated "
      "about 2001. HIGH (the federation's own page; was a range, by 2001).",
      [who('Rabbi Levi Yitzchak Stambler', 'founder', 2001), who('Dina Stambler', 'founder', 2001)]),
    rng('119599', fjc(1407791),
        f"{FJC} on Kharkov's education (2011; {fjc(1407791)}) {F}: 'Когда школа открывалась в 1993 году, в ней было только "
        "три класса. Сегодня школа гордится 500 учениками, занимающимися в классах с 1-го по 11-й' (when the school opened "
        "in 1993 it had only three classes; today 500 pupils in grades 1 to 11). So its high-school grades came after "
        "the school's start (Feb 1992 by chabad.org and Chabadpedia, 1993 by this page). Its chabad.org listing is in the "
        "first online directory (July 22 2004).", after=1992, by=2004),
    keep('249329', f"Also (Dec 8): {FJC} on Kharkov's education (2011; {fjc(1407791)}) {F}: 'Когда школа открывалась в "
         "1993 году, в ней было только три класса' (when the school opened in 1993 it had only three classes). Feb 1992 "
         "(chabad.org, Chabadpedia's Adar I 5752) is kept; 1993 may be its first full school year in a building."),
])
for v in B.values():
    v['note'] = v['note'][:1].upper() + v['note'][1:]
print(len(B), 'entries'); print(Counter(v['confidence'] for v in B.values()))
json.dump(B, open('work/founding-years/batches/ua-03.json', 'w'), ensure_ascii=False, indent=1)
