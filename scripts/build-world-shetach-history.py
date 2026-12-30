#!/usr/bin/env python3
# writes data/world-shetach-history.json: the world's shetachim by year, as data/shetach-history.json is for the US and Canada
import json, sys
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = {s['id']: s for s in json.load(open(f'{ROOT}/data/shetachim.json'))['shetachim']}
def src(url, title, quote=None, date=None, via=None):
    d = {'url': url, 'title': title} if url else {'title': title}
    if date: d['date'] = date
    if quote: d['quote'] = quote
    if via: d['via'] = via
    return d
def cp(title, quote):
    return {'title': f'Chabadpedia, "{title}" (copy of 24 Dec 2026)', 'quote': quote}
FY = lambda cid: {'via': f'data/founding-years.json, {cid}'}
def H(head, frm=None, how='stated', conf='high', sources=(), note=None, bound=None, he=None, heb=None, to=None):
    d = {'head': head, 'from': frm}
    if bound: d['fromBound'] = bound
    if heb: d['fromHeb'] = heb
    d['how'] = how; d['confidence'] = conf
    if sources: d['sources'] = list(sources)
    if note: d['note'] = note
    if he: d['he'] = he
    return d
GAP = 'gap'  # a period with no head (the shetach empty)
heads, extra_area = {}, {}
def put(sid, *hs): heads[sid] = list(hs)

# ---------- Europe ----------
put('united-kingdom',
  H('Nachman Sudak', '1959', heb=5719, he='נחמן סודק', sources=[
    src('https://derher.org/wp-content/uploads/63-Kislev-5778-05.pdf', "A Chassidisher Derher, Kislev 5778, 'The Beis Chabad'", "When Rabbi Nachman Sudak, a\"h, left for England in 5719, the Rebbe instructed him to establish a branch of Merkos"),
    cp('נחמן סודק', 'הרב סודק הגיע לשליחות באנגליה בשנת תש"כ ... והוא היה השליח הראשון')],
    note='Chabadpedia has him arriving in 5720; the Derher has him leaving for England in 5719 (data/founding-years.json, 117824, 1959). Head shliach until his passing on 17 Sivan 5774 (15 June 2014; JTA, 16 June 2014).'),
  H('Hanholo of Chabad Lubavitch UK', None, how='range', conf='low', bound={'after': '2014-06-15'},
    note='The leadership board in place of a head shliach. When it took over is not found; it can only be after Rabbi Sudak\'s passing (15 June 2014). His son Rabbi Bentzi Sudak was then chief executive of Chabad Lubavitch UK (Jewish Journal, June 2014).'))
put('france',
  H('Shmuel Azimov', '1968', conf='low', he='שמואל עזימוב', sources=[src('https://www.lubavitch.com/leader-mentor-rabbi-shmuel-azimov-69-mourned-by-paris-jewish-community/', 'Lubavitch.com, on his passing, Nov 2014'), src('https://crownheights.info/notices/457932/boruch-dayan-hoemes-reb-shmuel-azimov-69-obm', 'CrownHeights.info notice, Nov 2014')],
    note='Head shliach of Paris from 1968 until his passing on 5 Nov 2014 (search excerpts, the pages not opened). Low: 1968 is also the year Merkos\'s list gives his center (data/founding-years.json, 330228). Earlier Chabad in France (Rabbi Binyomin Gorodetsky\'s European office in Paris from 1947, the Brunoy yeshiva) is not counted as this shetach.'),
  H('Mendy Azimov', None, how='range', conf='medium', bound={'after': '2014-11-05'}, he='מענדי עזימוב', sources=[src('https://www.chabad.org/2752911', "Chabad.org: 'his son and present head Shliach, Rabbi Mendel Azimov'")],
    note='His son; no dated handover found, so from his father\'s passing.'))
put('italy',
  H('Gershon Mendel Garelik', '1958-12-01', he='גרשון מענדל גרליק', sources=[src('https://www.chabad.org/news/article_cdo/aid/5045087', 'Chabad.org News, his obituary, Feb 2021', "On Dec. 1, that year corresponding to the 19th of Kislev, ... the Gareliks arrived in Milan to begin their work.")],
    note='Passed away 13 Feb 2021 (1 Adar 5781).'),
  H('Avraham Chazan', None, how='range', conf='low', bound={'after': '2021-02-13'}, he='אברהם חזן',
    note="Rabbi Garelik's son-in-law and a member of Milan's rabbinate (Hamichlol); named head shliach in an undated Anash.org report. When he became head is not found."))
put('belgium', H('Shabtai Slavaticki', '1977', conf='medium', he='שבתי סלבטיצקי', sources=[src('https://chabadpedia.com/index.php/Antwerp', 'Chabadpedia (English), Antwerp: sent by the Rebbe to Antwerp in 1977 (search excerpt)')], note='Head shliach of Belgium and Luxembourg (Chabadpedia).'))
put('netherlands',
  H('Yitzchak Vorst', '1964', he='יצחק פורסט', sources=[src('https://www.chabad.org/article.asp?aid=6262962', 'Chabad.org, on his passing, Sept 2023: he established Chabad in the Netherlands in 1964'), cp('הולנד', 'השליח הראשון - הרב משה יצחק פורסט')], note='Rabbi Moshe Yitzchak Vorst, the first shliach, in Amstelveen; passed away Sept 2023.'),
  H('Binyomin Jacobs', '1975', conf='low', he='בנימין ג׳ייקובס', sources=[src('https://www.jta.org/2014/08/05/global/attacks-have-a-dutch-chief-rabbi-thinking-of-abandoning-holland', "JTA, 2014: 'who in 1975 was named Dutch emissary for the Chabad-Lubavitch movement'")],
    note='Named the Dutch emissary in 1975; called head shliach by 2008 (CrownHeights.info, his installation as chief rabbi). When the lead passed from Rabbi Vorst to him is not stated: LOW.'))
put('austria', H('Yaakov Yitzchak Biderman', '1980', heb=5740, conf='medium', he='יעקב יצחק בידרמן', sources=[cp('יעקב יצחק בידרמן', 'בשנת תש"מ ... נאמר לו כי נבחר לשמש כשליח הרבי לאוסטריה')], **{}))
put('switzerland', H('Mendel Rosenfeld', '1982', heb=5742, he='מענדל רוזנפלד', sources=[cp('מנחם מענדל רוזנפלד', 'בשנת תשמ"ב הסכים להצעת מרכז לענייני חינוך לצאת לשליחות בשווייץ ויצא לציריך ... והיה השליח הראשון בשווייץ')]))
put('germany', H('Yisroel Diskin', '1989', he='ישראל דיסקין', sources=[src('https://derher.org/wp-content/uploads/5785-12-10.pdf', "A Chassidisher Derher, Elul 5785, 'Pinpoints – Munich'", "The Rebbe's blessing came in the winter of 5749, and the first shluchim ever sent to Germany were on their way")], note='Early 1989 (the Rebbe answered them on 7 Nissan 5749, after they arrived).'))
put('hungary', H('Baruch Oberlander', '1989', heb=5749, he='ברוך אוברלנדר', sources=[cp('ברוך אוברלנדר', 'בקיץ תשמ"ט ... נשלח לבודפשט על ידי הרבי')]))
put('moldova',
  H('Zalman Abelsky', '1989', heb=5749, he='זלמן אבלסקי', sources=[cp('זלמן טוביה אבלסקי', 'בקיץ תשמ"ט פנו אליו אנשי עזרת אחים וביקשוהו לנסוע לשליחות לקישינב ומולדובה')], note='Passed away 29 Sivan 5774 (27 June 2014).'),
  H('Zushe Abelsky', None, how='range', conf='medium', bound={'after': '2014-06-27'}, he='זושא אבלסקי', note='His son, head of Chabad\'s institutions in Moldova (Chabadpedia); no dated handover found.'))
put('russia', H('Berel Lazar', '1990', heb=5750, he='בערל לאזאר', sources=[cp('בערל לאזאר', 'בשנת תש"נ קיבל את ברכתו של הרבי ונשלח ... כשליח הרבי למוסקבה')]))
put('latvia', H('Mordechai Glazman', '1992', he='מרדכי גלזמן', sources=[src(None, "Lechaim, Feb 2000 (issue 94): 'С приездом в Ригу в 1992 году раввина Мордехая Глазмана'", **FY('117907'))]))
put('slovakia', H('Baruch Myers', '1993', heb=5753, he='ברוך מאיירס', sources=[src(None, "Shturem's ספר השלוחים און-ליין, 2016: 'מתי יצאתם לשליחות? בשנת תשנ\"ג'", **FY('117972'))]))
put('lithuania', H('Sholom Ber Krinsky', '1994', conf='high', he='שלום בער קרינסקי', sources=[cp('שלום דובער קרינסקי', 'בתחילת שנת תשנ"ה יצא לפעול בשליחות הרבי בווילנה')], note='The start of 5755: autumn 1994.'))
put('sweden', H('Alexander Namdar', '1991', conf='medium', he='אלכסנדר נמדר', sources=[src('https://collive.com/swede-success/', "COLlive: the Rebbe sent them to Gothenburg in 1991, the first Chabad outpost in Scandinavia (search excerpt)")], note='Lubavitch.com (2009): Leah Namdar 18 years in Gothenburg.'))
put('czech-republic', H('Manis Barash', '1996', conf='medium', he='מניס ברש', sources=[src('https://chabadprague.cz/en/en-about-us/', 'Chabad Prague, About us: he came with his family in 1996 to open the Chabad Center (search excerpt)')]))
put('denmark', H('Yitzi Lowenthal', '1996', conf='medium', he='יצחק לוונטל', sources=[src('https://www.chabad.org/article.asp?aid=3515732', 'Chabad.org: the Loewenthals came in 1996 (search excerpt)')], note='Lubavitch.com (2003) says 1997.'))
put('romania', H('Naftali Deutsch', '1999', he='נפתלי דויטש', sources=[src('https://www.chabadromania.com/about', 'Chabad-Lubavitch Romania, About: established in 1999 by Rabbi Naftali and Rebbetzin Risha Deutsch (search excerpt)')]))
put('bulgaria', H('Yosef Salamon', '2000-11-05', he='יוסף סלמון', sources=[src(None, "Shturem's ספר השלוחים און-ליין, 2016: 'בז' מר חשוון ה'תשס\"א ... יצאנו איש וביתו לבולגריה'", **FY('118478'))]))
put('ireland', H('Zalman Lent', '2000', conf='medium', he='זלמן לנט', sources=[src('https://www.chabad.org/library/article_cdo/aid/4679941/jewish/What-Its-Like-to-Be-Irelands-Only-Rebbetzin.htm', "Chabad.org, 'What It's Like to Be Ireland's Only Rebbetzin': in Ireland since 2000 (search excerpt)")], note='Summer 2000, first as youth rabbi of the Dublin Hebrew Congregation.'))
put('estonia', H('Shmuel Kot', '2001', heb=5761, he='שמואל קוט', sources=[cp('אפרים שמואל קוט', 'בשנת תשס"א יצא עם רעייתו לפעול בשליחות הרבי, וייסד את בית חב"ד בעיר טאלין')]))
put('greece', H('Mendel Hendel', '2001', conf='medium', he='מענדל הנדל', sources=[src('https://www.chabad.gr/66159', 'Chabad of Greece, About: a permanent center in Athens from spring 2001, run by Rabbi Mendel and Nechama Hendel (search excerpt)')]))
put('cyprus', H('Aryeh Zeev Raskin', '2002', heb=5762, he='אריה זאב רסקין', sources=[cp('אריה זאב רסקין', 'בשנת תשס"ב יצא בשליחות הרבי לקפריסין')]))
put('finland', H('Benyamin Wolff', '2003-09', conf='medium', he='בנימין וולף', sources=[src('https://www.lubavitch.fi/templates/articlecco_cdo/aid/1173229/jewish/About-Chabad.htm', 'Chabad of Finland, About: the Wolffs opened it in 2003 (search excerpt; September 2003 per Powerbase)')]))
put('norway', H('Shaul Wilhelm', '2004-06', conf='medium', he='שאול ווילהלם', sources=[src('https://www.chabad.org/article.aspx?aid=2923784', 'Chabad.org: the Wilhelms landed in Oslo in 2004 (search excerpt; June 2004 in another account)')]))
put('croatia', H('Pinny Zaklas', '2004', conf='medium', he='פיני זקלס', sources=[src('https://lubavitch.com/the-lamplighters-of-zagreb/', 'Lubavitch.com: Pini and Raizy Zaklas moved to Croatia in 2004 to found its first Chabad center (search excerpt)')]))
put('poland', H('Sholom Ber Stambler', '2005', conf='medium', he='שלום בער שטמבלר', sources=[src('https://www.lubavitch.com/new-chabad-house-opens-in-warsaw/', 'Lubavitch.com: the Stamblers came to Warsaw in late 2005 (search excerpt)')], note='With his brother Mayer; JTA then: Chabad\'s first full-time center in Poland.'))
put('northern-cyprus', H('Chaim Hillel Azimov', '2008-03', conf='medium', he='חיים הלל עזימוב', sources=[src('https://www.chabad.org/news/article_cdo/aid/995142/jewish/Community-Grows-in-North-Cyprus.htm', "Chabad.org, 'Community Grows in North Cyprus': the Azimovs moved to Kyrenia in March 2008 (search excerpt)")], note='Powerbase: in Nov 2023 the authorities sealed the center and he left with his family; not checked.'))
put('lower-balkans', H('Yoel Kaplan', '2008', heb=5768, he='יואל קפלן', sources=[cp('יואל קפלן', 'בשנת תשס"ח החל לפעול בשליחות הרבי בסלוניקי שביוון')], note='Crowned chief rabbi of Albania in 5770.'))
put('serbia', H('Yehoshua Kaminetzky', '2008', heb=5768, he='יהושע קמינצקי', sources=[cp('יהושע קמינצקי', 'בשנת תשס"ח הקים את בית חב"ד סרביה')]))
put('portugal', H('Eli Rosenfeld', '2010', conf='high', he='אלי רוזנפלד', sources=[src('https://www.chabad.org/article.asp?aid=1745454', 'Chabad.org: arrived at the end of 2010, the first full-time Chabad emissaries in Portugal (search excerpt)')]))
put('malta', H('Chaim Segal', '2012-12', he='חיים סגל', sources=[src(None, "CrownHeights.info, 8 July 2013: 'The Segals ... moved to Malta in December'", **FY('2015539'))]))
put('montenegro', H('Ari Edelkopf', '2017', conf='medium', he='ארי אדלקופף', sources=[src('https://www.chabad.org/article.asp?aid=3850927', 'Chabad.org: settled in Podgorica in time for the High Holidays of 2017 (search excerpt)')]))
put('iceland', H('Avraham Feldman', '2018', conf='medium', he='אברהם פלדמן', sources=[src('https://www.jpost.com/diaspora/iceland-to-receive-1st-resident-rabbi-in-recent-history-542385', 'Jerusalem Post, 2018: first visited in 2017, moved a year later (search excerpt)')]))
put('spain',
  H('Yitzchok Goldstein', '1977', conf='medium', he='יצחק גולדשטיין', sources=[src('https://powerbase.info/index.php/Chabad_Lubavitch_of_Spain', 'Powerbase, Chabad Lubavitch of Spain: the Rebbe sent him to Madrid in 1977, the first permanent Chabad emissaries in Spain (search excerpt)')], note='A travel site has Malaga in 1977 and Madrid from 1979. Passed away Aug 2023 (CrownHeights.info, via Powerbase).'),
  H('Shneur Zalman Goldstein', None, how='range', conf='low', bound={'after': '2023-08'}, he='שניאור זלמן גולדשטיין', note='His son, in Madrid from about 2017; no dated handover found.'))
put('ukraine', H(None, '1989', how='list', conf='medium', note="No head (noCentralLeadership). Counted from the first Chabad center in Ukraine in data/founding-years.json: the Jewish Community of Ivano-Frankovsk, 1989 (medium; Dnepr's is 1990, high)."))

# ---------- the former Soviet Union, Asia ----------
put('armenia', H('Gershon Meir Burshtein', '1992', how='list', conf='low', he='גרשון מאיר בורשטיין', sources=[src('data/sources/kinus-5787-roll-call.json', 'Kinus HaShluchim roll call: Armenia, established 1992')], note="Chabadpedia: 'in 5755 he returned to Armenia to serve as the Rebbe's shliach and chief rabbi', so he was there before 5755."))
put('kazakhstan', H('Yeshaya Elazar Cohen', '1994-08', he='ישעיה אלעזר כהן', sources=[src(None, "Beis Moshiach, 31 Oct 2019: 'We arrived in Alma Ata exactly fifty years after the passing of R' Levi Yitzchok' (Av 5754)", **FY('4936718'))], note="Recognized by Rabbi Berel Lazar as head shliach of Kazakhstan in 5781 (Chabadpedia)."))
put('uzbekistan',
  H('Abba Dovid Gurevitch', '1990', conf='medium', he='אבא דוד גורביץ', sources=[src('https://www.jta.org/2008/04/13/default/uzbekistans-chief-rabbi-loses-accreditation', 'JTA, 13 Apr 2008: in Tashkent since 1990 (search excerpt)'), src('https://anash.org/rabbi-abba-dovid-gurevitch-88-ah', "Anash.org obituary: 'Head Shliach of Central Asia' (search excerpt)")], note='His visa was not renewed in 2008 and he had to leave.'),
  H('Chaim Moshe Mordechai Shaikevitz', '2023', how='list', conf='low', he='חיים משה מרדכי שייקביץ', note="The Rebbe's Impact's couple record (data/founding-years.json, 6656076). Between 2008 and then, Rabbi Gurevitch's grandson Rabbi Yisroel Ganzburg worked in Tashkent in his place (Anash.org); not counted as head."))
put('georgia-country', H('Meir Kozlovsky', '2005', heb=5765, conf='medium', he='מאיר קוזלובסקי', sources=[src('https://chabadtbilisi.ge/en/chabad-house/', 'Chabad House Tbilisi: the Kozlovskys went to Tbilisi in 5765 (search excerpt)')]))
put('kyrgyzstan', H('Arye Raichman', '2000', conf='medium', he='אריה רייכמן', sources=[src('https://www.chabad.org/article.asp?aid=1238721', 'Chabad.org: Chabad sent him to Bishkek; Powerbase: founded 2000 by Arie and Esther Raichman (search excerpt)')]))
put('azerbaijan',
  H('Meir Brook', '2001', conf='medium', he='מאיר ברוק', sources=[src(None, "Lechaim, May 2007 (issue 181): 'шесть лет назад в Баку приехал раввин Меир Брук – посланник Любавичского Ребе'", **FY('118599'))]),
  H('Shneor Segal', None, how='range', conf='low', bound={'after': '2002', 'by': '2010'}, he='שניאור סגל', note='Head shliach and Ashkenazi chief rabbi of Azerbaijan. Sources disagree on when he came: 2002 (Chabad of Baku), 2003, about 2008 (Ynet, 2022), 2010 (JTA).'))
put('china', H('Mordechai Avtzon', '1986-09-05', he='מרדכי אבצן', sources=[src('https://derher.org/wp-content/uploads/80-nissan-5779-rabbi-mordechai-avtzon-on-his-shlichus-to-hong-kong.pdf', "A Chassidisher Derher, Nissan 5779", "On Rosh Chodesh Elul that year (5746), we started \"Chabad of Hong Kong\"")], note='The Avtzons were in Hong Kong from 5745, within the community. He is called the regional director over Japan (Lubavitch.com) and oversaw the opening in Vietnam (Powerbase).'))
put('thailand', H('Yosef Chaim Kantor', '1993-05-05', he='יוסף חיים קנטור', sources=[cp('יוסף חיים קנטור', 'בי"ד אייר תשנ"ג הגיע לתאילנד יחד עם זוגתו וייסד בה את בית חב"ד')]))
put('singapore', H('Mordechai Abergel', '1994', conf='medium', he='מרדכי אברג׳ל', sources=[src('https://singaporejews.com/the-rabbi/', 'Jewish Community of Singapore, The Rabbi: came in 1994 (search excerpt)')]))
put('japan', H('Mendi Sudakevich', '2000', conf='low', he='מענדי סודקביץ׳', sources=[src('https://www.chabad.jp/templates/articlecco_cdo/aid/444010/jewish/About-Chabad-of-Japan.htm', 'Chabad of Japan, About: the Tokyo center from 2000 (search excerpt)')], note='Others: arrived 1998 (Chabad.org); invited full time in 2001 by the regional director, Rabbi Mordechai Avtzon (Lubavitch.com).'))
put('nepal', H('Chezky Lifshitz', '2000', conf='medium', he='חזקי ליפשיץ', sources=[src('https://www.jta.org/2016/03/28/united-states/the-worlds-largest-seder-in-nepal-will-go-on-despite-slow-earthquake-recovery', 'JTA, 28 Mar 2016: opened the Chabad House in 2000, the first permanent envoy (search excerpt)')], note='Some sources say 1999. Seders were held in Kathmandu from 1987-89 by visitors.'))
put('vietnam', H('Menachem Hartman', '2006-09', conf='medium', he='מנחם הרטמן', sources=[src('https://www.jpost.com/travel/travel-news/article-252620', 'Jerusalem Post: arrived in Saigon a few weeks before Rosh Hashanah (2006) (search excerpt)')]))
put('south-korea', H('Osher Litzman', '2008-04', conf='medium', he='אושר ליצמן', sources=[src('https://www.jta.org/archive/a-lubavitch-emissary-couple-arrived-in-seoul-recently', 'JTA: arrived in Seoul to establish the first Chabad House in South Korea; spring 2008, just before Pesach (search excerpt)')]))
put('taiwan', H('Shlomi Tabib', '2011-07-05', he='שלומי טביב', sources=[src(None, "Shturem's ספר השלוחים און-ליין, 2016: 'מתי יצאתם לשליחות? ג' תמוז תשע\"א'", **FY('2850083'))]))
put('india', H(None, '2000', how='assumed', conf='low', note="A territory of Thailand's shetach (Rabbi Kantor). When it came under him is not found; counted from the first dated center in India in data/founding-years.json, Chabad Dharamsala (2000)."))
put('israel',
  H('Vaad of Tzeirei Agudas Chabad', '1951', he='ועד צעירי אגודת חב״ד', sources=[src('https://chabadlibrary.org/books/1200780421', "Igros Kodesh vol 4, letter 1,184 (9 Elul 5711), to the 'ועד צעירי אגודת חב\"ד'", **FY('118095'))], note='Organized in summer 5711. Its chairman before 5718 is not found.'),
  H('Yisrael Leibov', '1958', heb=5718, he='ישראל לייבוב', sources=[cp('ישראל לייבוב', 'בשנת תשי"ד, מונה למרכז הפעילות של צעירי אגודת חב"ד, ובשנת ה\'תשי"ח הפך ליו"ר')], note='Chairman until his passing on 19 Adar 5754 (2 Mar 1994).'),
  H('Yossel Aharonov', '1994-03', how='stated', conf='medium', he='יוסל אהרונוב', sources=[cp('יוסף יצחק אהרונוב', 'ובשנת תשמ"ז מונה למנכ"ל הארגון ולאחר מכן ליושב הראש שלו'), src('https://www.hamichlol.org.il/יוסף_יצחק_אהרונוב', 'Hamichlol: chairman in 5754, after Rabbi Leibov\'s passing (search excerpt)')], note='Director-general from 5747.'))
put('turkey', H('Mendy Chitrik', '2001', conf='medium', he='מענדי חיטריק', sources=[src('https://en.wikipedia.org/wiki/Mendy_Chitrik', 'Wikipedia: moved to Istanbul in 2001 (search excerpt)')], note='Rabbi of the Ashkenazi community from 2003.'))
put('united-arab-emirates', H('Levi Duchman', '2020-10', he='לוי דוכמן', sources=[src(None, "CrownHeights.info, 24 Oct 2020: 'the Chabad-Lubavitch movement announced its appointment of Rabbi Levi Duchman ... as the Chabad emissary to the UAE'", **FY('4920073'))]))
put('qatar', H('Eli Chitrik', None, how='range', conf='low', bound={'after': '2022-11', 'by': '2026-12-06'}, he='אלי חיטריק', sources=[src('https://timesofisrael.com/qatars-jewish-community-holds-its-first-public-hanukkah-lighting/', "Times of Israel (JTA), Dec 2026: 'the Chabad rabbi of Qatar's Jewish community' (search excerpt)")], note='At the World Cup (Nov 2022) he ran a temporary kosher service and Qatar had no resident emissary (JTA, 22 Nov 2022).'))
put('saudi-arabia', H('Peretz Garelik', None, how='range', conf='low', bound={'after': '2021-12', 'by': '2026-11'}, he='פרץ גרליק', sources=[src('https://www.moroccoworldnews.com/2026/11/346760/husband-of-moroccos-first-female-head-of-government-prays-at-rebbes-ohel-in-new-york/', "Morocco World News, Nov 2026: 'his son, Rabbi Peretz Garelik, who is active in the Jewish community of Riyadh' (search excerpt)")], note='In Dec 2021 a Chabad spokesman said there was no emissary to Saudi Arabia (Powerbase). Rabbi Yaakov Herzog, in Riyadh from 2021, was not appointed by Merkos.'))

# ---------- Africa ----------
put('morocco',
  H('Shlomo Matusof', '1951', heb=5711, he='שלמה מטוסוב', sources=[cp('שלמה מטוסוב', 'בשנת תשי"א נשלח על ידי הרבי למרוקו וניהל שם את מוסדות רשת אהלי יוסף יצחק עד לשנת תנש"א'), src('https://derher.org/wp-content/uploads/61-Tishrei-5778-05.pdf', "A Chassidisher Derher, Tishrei 5778: 'The first one was Rabbi Matusof, who arrived in the beginning of 5711'")], note='Directed the Oholei Yosef Yitzchak network until 5751. Rabbi Michoel Lipsker had come to Meknes in Iyar 5710, for its yeshiva.'),
  H('Yehuda Leib Raskin', '1991', heb=5751, how='assumed', conf='low', he='יהודה לייב רסקין', note='In Morocco from 5720 (Chabadpedia), until his passing in 2004. Counted as head from the end of Rabbi Matusof\'s tenure (5751): our reading, not a source.'),
  H('Raizel Raskin', '2004', conf='medium', he='רייזל רסקין', note='His widow directs the operation (Chabad.org); she appointed the Banons.'),
  H('Levi Banon', '2008', conf='medium', he='לוי בנון', sources=[src('https://religionnews.com/2023/05/22/in-morocco-conference-brings-together-rabbis-from-three-continents/', "RNS, 22 May 2023: 'Rabbi Levi Banon ... who took over Raskin's work in 2008' (search excerpt)")], note='Chabad.org: in Casablanca since 2009.'))
put('tunisia',
  H('Nissan Pinson', '1960-01-10', he='ניסן פינסון', sources=[cp('ניסן פינסון', 'בי"א טבת תש"כ נשלח למדינת תוניסיה')], note='Passed away 24 Kislev 5768 (4 Dec 2007).'),
  H('Pinson family', None, how='range', conf='medium', bound={'after': '2007-12-04'}, he='משפחת פינסון'))
put('south-africa', H('Mendel Lipskar', '1972-02', he='מענדל ליפסקר', sources=[src('https://www.sajr.co.za/lipskars-celebrate-50-years-of-following-their-calling/', "SA Jewish Report, 'Lipskars celebrate 50 years': arrived February 1972, the first Chabad rabbi sent as shliach to southern Africa (search excerpt)")]))
put('central-africa', H('Shlomo Bentolila', '1991-01-16', he='שלמה בנטולילה', sources=[src(None, "Shturem's ספר השלוחים און-ליין, 2016: 'מתי יצאתם לשליחות? ר\"ח שבט ה'תשנ\"א'", **FY('117894'))]))
put('mauritius', H('Laima Barber', '2011', conf='medium', he='ליימה ברבר', sources=[src('https://www.chabad.org/6839588', 'Chabad.org: the Barbers have served Mauritius since 2011 (search excerpt)')]))
put('reunion', H('Menahem Mendel Sibony', '2018', how='list', conf='low', he='מנחם מענדל סיבוני', note="The Rebbe's Impact's year for Chabad La Réunion (data/founding-years.json, 4379754). No other source found."))

# ---------- Oceania ----------
put('victoria',
  H('Yitzchak Dovid Groner', '1958', heb=5718, he='יצחק דוד גרונר', sources=[cp('יצחק דוד גרונר', 'ובשנת תשי"ח נשלח על ידי הרבי לאוסטרליה והקים שם מעצמה של מוסדות ופעילות')], note='Passed away 4 Tammuz 5768 (7 July 2008).'),
  H('Chaim Tzvi Groner; Yossel Gutnick', None, how='range', conf='low', bound={'after': '2008-07-07'}, he='חיים צבי גרונר; יוסל גוטניק', note='Rabbi Chaim Tzvi Groner replaced his father (Chabadpedia, English). When Rabbi Gutnick took his part is not found.'))
put('new-south-wales', H('Pinchus Feldman', '1968', heb=5728, he='פנחס פלדמן', sources=[cp('פנחס פלדמן', 'בשנת תשכ"ח נשלח על ידי הרבי לאוסטרליה')]))
put('tasmania', H('Yossi Gordon', '1984', conf='medium', he='יוסי גורדון', sources=[src('https://www.chabadtas.com/templates/articlecco_cdo/aid/3826619/jewish/Our-Team.htm', 'Chabad of Tasmania, Our Team: founded in 1984 (search excerpt)')], note='From Melbourne, as visiting rabbi; his son Rabbi Yochanan Gordon lives there from Sept 2011.'))
put('new-zealand', H('Menachem Mendel Goldstein', '2007', conf='medium', he='מנחם מענדל גולדשטיין', sources=[src('https://www.lubavitch.com/chabad-to-open-kosher-restaurant-in-christchurch-nz/', "CrownHeights.info/Lubavitch.com, 14 May 2008: 'Since their arrival from Brooklyn, NY, a year ago'", **FY('extra-chabad-new-zealand'))]))
put('new-caledonia', H('Menachem Sabbach', '2017-01', conf='medium', he='מנחם סבח', sources=[src('https://jta.org/?p=1329466', 'JTA, 17 Feb 2017: Chabad New Caledonia opened (January 2017) (search excerpt)')]))

# ---------- the Americas ----------
put('argentina',
  H('Berel Baumgarten', '1957', how='stated', he='בערל בוימגרטן', sources=[src(None, "Itón Gadol, 7 Mar 2018: 'se estableció en Buenos Aires en 1957'", **FY('117745'))], note='Chabadpedia: settled there in 5718. Passed away in Adar 5738.'),
  H('Tzvi Grunblatt', '1978', he='צבי גרינבלט', sources=[cp('ארגנטינה', 'לאחר פטירת הרב בוימגרטן בחודש אדר תשל"ח נשלח הרב צבי יחיאל גרינבלט על ידי הרבי כדי להחליף את מקומו')]))
put('brazil',
  H('Zvi Hirsch Chitrik', '1952-09-23', he='צבי הירש חיטריק', sources=[cp('צבי הירש חיטריק', 'בד\' תשרי תשי"ג הגיע בשליחות הרבי לעיר פאולו בברזיל')], note='Left for New York at the end of 5720 (1960).'),
  H(GAP, '1960-09', how='stated', conf='medium', note='The Chitriks left at the end of 5720 (Chabadpedia); no shliach heading Brazil until Rabbi Alpern came, as far as found.'),
  H('Shabsi Alpern', '1961', conf='medium', he='שבתי אלפרן', note='Arrived in Rio de Janeiro in 1961, then São Paulo (1963 in Chabadpedia\'s Brazil article) (search excerpts).'))
put('chile', H('Menashe Perman', '1981', he='מנשה פרמן', sources=[src(None, "Lubavitch.com, 5 Mar 2010: 'In Chile since 1981'", **FY('117811'))], note='Chabadpedia: sent in 5742.'))
put('colombia', H('Yehoshua Rosenfeld', '1981', he='יהושע רוזנפלד', sources=[src(None, "Lubavitch.com, 4 Feb 2003: 'directing Chabad activities there since 1981'", **FY('117813'))]))
put('venezuela', H('Moshe Perman', '1975', heb=5735, he='משה פרמן', sources=[cp('משה פרמן', 'ובשנת תשל"ה יצא בהוראת הרבי לשליחות הרבי לוונצואלה')]))
put('uruguay', H('Eliezer Shemtov', '1985', he='אליעזר שם טוב', sources=[{'title': 'the head center\'s year', 'via': 'data/founding-years.json (1985, high)'}]))
put('costa-rica', H('Hershel Spalter', '1987', conf='medium', he='הערשל שפלטר', sources=[src('https://www.hadassahmagazine.org/?p=7446', "Hadassah Magazine, Dec 2006: 'Chabad's Rabbi Hersh Spalter, who moved to Costa Rica in 1987'", **FY('117814'))], note='Lubavitch.com (2010) says since 1989.'))
put('peru',
  H('Schneur Zalman Blumenfeld', '1987-11-08', he='שניאור זלמן בלומנפלד', sources=[cp('שניאור זלמן בלומנפלד', 'בט"ז מרחשון תשמ"ח יצא לשליחות הרבי ללימה פרו')], note='Passed away in 2021 (Chabad.org obituary, 1 Nov 2021).'),
  H('Blumenfeld family', None, how='range', conf='medium', bound={'after': '2021-10'}, he='משפחת בלומנפלד'))
put('paraguay',
  H('Yehoshua Forma', '1988', he='יהושע פורמה', sources=[src(None, "Lubavitch.com, 30 July 2003: 'Chabad representative to the country since 1988'", **FY('117866'))]),
  H('Levi Feigelstock', '2004', how='list', conf='low', he='לוי פייגלשטוק', note='Powerbase (a wiki): led by the Feigelstocks since 2004. Not checked.'))
put('panama',
  H('Zushe Wilhelm', '1986', heb=5746, he='זושא ווילהלם', sources=[src(None, 'COLlive: the first shliach, 5746, left in April 1988', **FY('extra-panama-beth-el'))]),
  H(GAP, '1988-04', note='Rabbi Wilhelm left in the crisis, April 1988 (COLlive).'),
  H('Ari Laine', '1994', he='ארי ליין', sources=[src('https://blogs.timesofisrael.com/exploring-the-jewish-community-in-panama-an-interview-with-rabbi-aaron-laine/', "Interview, March 2025: 'In 1994, I made my way to Panama'")]))
put('guatemala', H('Shalom Pelman', '2000', heb=5760, conf='medium', he='שלום פלמן', sources=[cp('שלום פלמן', 'בשנת תש"ס יצא יחד עם אשתו יעל לפעול בשליחות הרבי בגואטמלה')]))
put('mexico', H('Yoske Mayzlesh', '2000', heb=5760, conf='medium', he='יוסקה מייזליש', sources=[cp('יוסף יצחק מייזליש', 'בשנת תש"ס יצא בשליחות הרבי למקסיקו, שם פועל בעיר מקסיקו סיטי')], note='Chabad was in Mexico City by 1984 (an old directory, data/founding-years.json, 6260059) and Rabbi Chaim Swued was sent there, undated; who headed it then is not found. Tijuana (Rabbi Polichenco, 1993) is in the West Coast\'s shetach.'))
put('caribbean', H('Mendel Zarchi', '1999-01', he='מענדל זרחי', sources=[src('https://www.jewishpuertorico.com/templates/articlecco_cdo/aid/2941853/jewish/The-Challenges-and-Joys-of-Building-A-Community-in-Puerto-Rico.htm', "Chabad of Puerto Rico: they came to Puerto Rico 'in the rainy January of 1999' (search excerpt)")], note='The first permanent Chabad presence in the Caribbean; he helped open the houses in St. Maarten, the Dominican Republic, Martinique, Grenada, Jamaica and the Cayman Islands.'))
put('nicaragua', H('David Atar', '2012', he='דוד עטר', sources=[src('https://chabadnicaragua.com/about', "Its own site: 'נוסד על ידי הרב דוד עטר והרבנית חני עטר בשנת 2012'", **FY('5544455'))], note='In July 2018 the unrest forced them to close and leave (ChabadInfo, 17 July 2018); later reports have him leading Chabad of Nicaragua again, undated.'))
put('ecuador',
  H('Uri Tawil', '2012', conf='medium', he='אורי טוויל', note="Guayaquil's first director (CrownHeights.info, Dec 2012; data/founding-years.json, 4211957). Whether he headed Ecuador is not stated."),
  H('Mendy Fried', '2017', conf='medium', he='מענדי פריד', sources=[src('https://www.lubavitch.com/gateway-to-the-galapagos/', 'Lubavitch.com, 3 Sept 2020: the community appointed him in 2017')]))
put('monsey', H(GAP, None, how='owner', note='Blank (owner, Nov 3: "don\'t make them their own thing just take them out").'))


# as the main map shows them (data/shetachim.json, web/data/he.json): a leadership that is an organisation, two head
# shluchim, a territory overseen by another's head, no central leadership; today's head by the main map's Hebrew name
HEJ = json.load(open(f'{ROOT}/web/data/he.json'))['shetachim']
for sid, hs in heads.items():
    last = hs[-1]
    if last['head'] and last['head'] == S[sid].get('headShliach') and (HEJ.get(sid) or {}).get('headShliach'):
        last['he'] = HEJ[sid]['headShliach']
def org(h, he, members=None):
    h.update({'role': 'Leadership', 'roleHe': 'הנהלה', 'org': True, 'he': he})
    if members: h['members'] = members
org(heads['united-kingdom'][-1], 'הנהלת חב״ד ליובאוויטש בבריטניה', S['united-kingdom'].get('vaadMembers'))
org(heads['israel'][0], 'ועד צעירי אגודת חב״ד')
v = heads['victoria'][-1]
v.update({'head': 'Chaim Tzvi Groner', 'he': 'חיים צבי גרונר', 'with': [{'name': 'Yossel Gutnick', 'he': 'יוסל גוטניק', 'role': 'Head shliach', 'roleHe': 'שליח ראשי'}]})
# Saudi Arabia: two, as Australia (owner, Dec 27: "Make Saudi Arabia also like Australia with another shliach Mendel Azimov")
sa = heads['saudi-arabia'][-1]
# disputed between the two (owner, Dec 27: "You could do head shliach disputed for Saudi Arabia")
sa.update({'with': [{'name': 'Mendel Azimov', 'he': 'מענדל עזימוב', 'role': 'Head shliach', 'roleHe': 'שליח ראשי'}],
           'role': 'Head shliach (disputed)', 'roleHe': 'שליח ראשי (במחלוקת)'})
u = heads['ukraine'][0]
u.update({'head': 'No centralized leadership', 'he': 'אין הנהגה מרכזית', 'group': [], 'role': 'No centralized leadership', 'roleHe': 'אין הנהגה מרכזית'})
i = heads['india'][0]
i.update({'head': 'Yosef Chaim Kantor', 'he': 'יוסף חיים קנטור', 'role': 'Overseen by', 'roleHe': 'בהנהגת'})
i['note'] = "A territory of Thailand's shetach (data/shetachim.json), overseen by its head, as the main map shows it. When it came under him is not found; counted from the first dated center in India in data/founding-years.json, Chabad Dharamsala (2000)."

# gaps (no head on the ground) go on the areas, as a period with no shetach; the heads list holds real heads only
GAPS = {}
for sid, hs in heads.items():
    g = [h for h in hs if h['head'] == GAP]
    if g: GAPS[sid] = g
    heads[sid] = [h for h in hs if h['head'] != GAP]
heads.pop('monsey', None)  # blank, in the US history's Monsey cut-out
GAPS.pop('monsey', None)
gap_end = {'brazil': '1961', 'panama': '1994'}

geo = json.load(open(f'{ROOT}/web/data/geo.json'))
pieces = [g['properties'] for g in geo['objects']['areas']['geometries']]
HOME = {'central-africa': 'COD', 'caribbean': 'PRI', 'china': 'HKG', 'lower-balkans': 'GRC'}
def startOf(h):
    if h.get('from'): return h['from']
    b = h.get('fromBound') or {}
    return b.get('by') or b.get('after')
areas = {}
for pc in pieces:
    pid, sid = pc['id'], pc.get('shetach')
    if sid not in heads: continue
    code = pid.split(':')[0]
    hs = heads[sid]; st = startOf(hs[0])
    terr = S[sid].get('territory', [])
    first = terr[0] if terr and isinstance(terr[0], str) else None
    home = HOME.get(sid, first)
    per = {'shetach': sid, 'from': st}
    if code == home or len(terr) == 1 or sid in ('victoria', 'new-south-wales', 'mexico'):
        per['how'] = hs[0]['how'] if hs[0]['head'] else hs[0]['how']
        if sid in ('victoria', 'new-south-wales', 'mexico') and code != home:
            per['how'] = 'assumed'; per['note'] = f"Counted from the shetach's start: when {pc.get('name') or code} came under it is not found."
    else:
        per['how'] = 'assumed'
        per['note'] = f"Counted from the shetach's start: when {pc.get('name') or code} came under it is not found."
    ps = [per]
    if pid == 'UKR:russia':
        ps = [{'shetach': 'ukraine', 'from': startOf(heads['ukraine'][0]), 'how': 'list'},
              {'shetach': 'russia', 'from': '2022-02-24', 'how': 'assumed', 'note': "Occupied Ukraine, shown as Russia's on the Countries map (data/shetachim.json): counted as Russia's shetach from the invasion of 24 Feb 2022. Crimea was taken in 2014; it is in the same piece."}]
    for g in GAPS.get(sid, []):
        ps.append({'shetach': None, 'from': g['from'], 'how': g['how'], 'note': g.get('note')})
        ps.append({'shetach': sid, 'from': gap_end[sid], 'how': 'stated'})
    areas[pid] = ps

about = ("The world's shetachim by year, outside the US and Canada (whose history is data/shetach-history.json), in the same form: "
  "'heads' is keyed by shetach id (data/shetachim.json), its heads oldest first, each {head, from, fromBound, fromHeb, how, confidence, sources, note, he}; "
  "'areas' is keyed by the map's piece id ('<country or state>:<shetach id>', as in web/data/geo.json), its periods oldest first, each {shetach, from, how, note}; "
  "a period with shetach null is a gap (no shliach heading it then), dated when its head left: web/growth.html counts it from the year after, the shetach still there the year he left. Before the first period the area was in no shetach. "
  "A shetach starts when its first head began there. Researched Dec 24, 2026 (owner, Dec 24: 'There should also be an option in the growth map to do by shetachim'; "
  "asked how to date the shetachim outside the US and Canada, the owner chose 'Research first'). Sources: the Chabadpedia copy (24 Dec 2026), data/founding-years.json, "
  "and web searches; 'search excerpt' marks a quote read in a search result, its page not opened. Hebrew years are given as the slot h−3760 (5740 is 1980), with fromHeb. "
  "how: stated (a source states it), news, list (a list or directory year: The Rebbe's Impact, the Kinus roll call; LOW), range (only bounds), "
  "assumed (our reading, not a source: mostly the other countries of a shetach with several, counted from its start), owner. Confidence as in data/founding-years.json.")
out = {'about': about, 'heads': heads, 'areas': areas}
json.dump(out, open(f'{ROOT}/data/world-shetach-history.json', 'w'), ensure_ascii=False, indent=1)
import collections
print(len(heads), 'shetachim;', len(areas), 'pieces;', collections.Counter(p[0]['how'] for p in areas.values()))
print('pieces with no history:', [pc['id'] for pc in pieces if pc.get('shetach') and pc['shetach'] not in heads and pc['id'].split(':')[0][:2] not in ('US','CA')][:20])
