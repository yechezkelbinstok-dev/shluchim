# Batch hm-01 (Dec 10): undated listings dated from Hamichlol (hamichlol.org.il, the Hebrew encyclopedia that carries
# Chabad articles) and the Hiskashrus weekly's history columns (chabad.org.il). Owner, Dec 10: "most efficiently find
# undated ones and date them". Hamichlol answers plain requests with a bot check, so its MediaWiki API
# (/w/api.php?action=query&titles=A|B|..&prop=revisions&rvprop=content&rvslots=main&format=json) was read through
# Firecrawl, many articles a call; chabad.org.il refuses plain requests too and was read through Firecrawl.
#   python3 -I work/founding-years/hamichlol/hm01.py  -> work/founding-years/batches/hm-01.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, who, listed, dump, FY, LD, BAD, INFO

HM = 'https://www.hamichlol.org.il/'
R = "(read Dec 10 through Firecrawl, the quote checked in the article's text)"

TZ = HM + '%D7%91%D7%99%D7%AA_%D7%94%D7%9B%D7%A0%D7%A1%D7%AA_%D7%A6%D7%9E%D7%97_%D7%A6%D7%93%D7%A7_(%D7%99%D7%A8%D7%95%D7%A9%D7%9C%D7%99%D7%9D)'
KOLLEL_TZ = ("Hamichlol, 'בית הכנסת צמח צדק (ירושלים)' " + R + ": 'בראש חודש אלול ה'תשל\"ב נפתח בבית הכנסת כולל אברכים. "
             "ראשי הכולל הם הרב יוסף סגל והרב חיים שלום דייטש' (on Rosh Chodesh Elul 5732, August 1972, a kollel opened "
             "in the synagogue; its heads are Rabbi Yosef Segal and Rabbi Chaim Shalom Deitsch). ")

B = dict([
    e('118427', 1976, 'stated', HM + '%D7%91%D7%99%D7%AA_%D7%93%D7%99%D7%9F_%D7%A8%D7%91%D7%A0%D7%99_%D7%97%D7%91%22%D7%93',
      'medium',
      "Hamichlol, 'בית דין רבני חב\"ד' " + R + ": 'הגוף הוקם ביוזמת רבי מנחם מנדל שניאורסון בשנת ה'תשל\"ו (1976) ... "
      "ההוראה להקמת בית הדין נתקבלה בכ\"א באב תשל\"ו. המשימה הוטלה על הרב שלמה יוסף זוין' (the body was set up on the "
      "Rebbe's initiative in 5736, 1976; the instruction to set up the Beit Din came on 21 Av 5736, 17 Aug 1976; Rabbi "
      "Shlomo Yosef Zevin was charged with it). Its offices were first in Jerusalem, then Kfar Chabad, Nachalat Har Chabad "
      "and now Rechovot (same article). The article cites COL's 'חשיפה: כך הוקם בית דין רבני חב\"ד בארץ הקודש' "
      "(documents of its founding). " + listed('118427') + " MEDIUM (an encyclopedia article with a dated instruction).",
      [who('Rabbi Shlomo Yosef Zevin', 'first head', 1976)], hebrewYear=5736, hebrewDate='21 Av 5736',
      date='1976-08-17'),
    e('119622', 1972, 'stated', TZ, 'medium',
      KOLLEL_TZ + "The listing's address (Chabad Street 53, Old City) is the Chabad courtyard of the Tzemach Tzedek "
      "synagogue (Chabad Street 31); 119624 is the same kollel listed twice. " + listed('119622') +
      " MEDIUM (an encyclopedia article).", hebrewYear=5732, hebrewDate='Rosh Chodesh Elul 5732', date='1972-08'),
    e('119624', 1972, 'stated', TZ, 'medium',
      KOLLEL_TZ + "The listing's address (Chabad Street 31) is the synagogue's own; 119622 is the same kollel listed "
      "twice. " + listed('119624') + " MEDIUM (an encyclopedia article).", hebrewYear=5732,
      hebrewDate='Rosh Chodesh Elul 5732', date='1972-08'),
    e('119035', 1879, 'stated', TZ, 'medium',
      "Hamichlol, 'בית הכנסת צמח צדק (ירושלים)' " + R + ": the infobox gives 'תאריך התחלה = 1879' and its picture is "
      "captioned 'ביהכנ\"ס צמח צדק נוסד במנחם אב תרל\"ט' (the Tzemach Tzedek synagogue was founded in Menachem Av 5639, "
      "1879); the text: 'בית הכנסת נקנה ב-ה'תרי\"ח (1858), ומשנת ה'תרכ\"ו (1866) נקרא במסמכים הרשמיים \"כנסת אליהו\". "
      "בשנת ה'תרל\"ט (1879) נבנתה בו קומה שנייה' (the building was bought in 1858 and called Knesset Eliyahu in official "
      "papers from 1866; in 1879 the second floor, where the synagogue prays today, was built and dedicated with the "
      "Sassoons' gift). Renamed Tzemach Tzedek in 1928. The building survived 1948-67 under Jordanian rule with no Jews "
      "in the Old City; after 1967 the Rebbe named a committee on 2 Nisan 5728 (1968) to redeem, restore and run it. "
      "1879 is the dedication; the 1858 purchase and the 1948-67 break are for the owner. " + listed('119035') +
      " MEDIUM (an encyclopedia article).", hebrewYear=5639, hebrewDate='Menachem Av 5639'),
    e('119363', 1989, 'stated', HM + '%D7%90%D7%94%D7%9C%D7%99_%D7%A9%D7%9D', 'medium',
      "Hamichlol, 'אהלי שם' " + R + ": 'המכון הוקם בכפר חב\"ד ב' בשנת תשמ\"ט לעילוי נשמת הרבנית חיה מושקא שניאורסון, "
      "על ידי הרב אליהו יוחנן גוראריה' (the institute was set up in Kfar Chabad B in 5749, 1988-89, in memory of "
      "Rebbetzin Chaya Mushka Schneerson, by Rabbi Eliyahu Yochanan Gurary); its journal 'אהלי שם' came out 5749-5753. "
      "chabad.org lists it as a day school; it is the research and publishing institute. " + listed('119363') +
      " MEDIUM (an encyclopedia article).", [who('Rabbi Eliyahu Yochanan Gurary', 'founder', 1989)], hebrewYear=5749),
    e('118275', 1977, 'stated', 'https://safed.co.il/?p=359', 'medium',
      "safed.co.il, 'Chabad Lubavitch Girls' Seminary' (read Dec 10 with a plain fetch): 'Established in 1977, the Machon "
      "Alte Seminary was the first of its kind as the only Chabad-Lubavitch seminary for women in Israel' (the article, "
      "written about 1997, says 'over the past 20 years, almost 3000 young adult Jewish women have attended'; director "
      "Rabbi Joseph Rosenfeld). Zissil's article on it says the same: 'Machon Alte was established in 1977' "
      "(https://www.zissil.com/topics/Machon-Alte-Seminary-of-Tzfat, read Dec 10). It fits the Rosenfelds' coming to "
      "Safed with the Rebbe's ten families of 5736 (1976). " + listed('118275') +
      " MEDIUM (two secondary pages, likely one text).", [who('Rabbi Yosef Rosenfeld', 'founder')]),
    e('119320', 1950, 'stated', HM + '%D7%A8%D7%A9%D7%AA_%D7%97%D7%99%D7%A0%D7%95%D7%9A_%D7%97%D7%91%22%D7%93', 'medium',
      "Hamichlol, 'רשת חינוך חב\"ד' " + R + ": in summer 5710 (1950) the Rebbe asked Rabbis Zusha Wilimovsky and Zalman "
      "Abelsky to look into a new school network; 'הרשת נפתחה עם ארבעה בתי ספר יסודיים: בזרנוגה שברחובות, יפו, כפר סבא "
      "וירושלים' (the network opened with four elementary schools: Zarnuga in Rechovot, Jaffa, Kfar Saba and "
      "Jerusalem). The Education Ministry's school data (data.gov.il, 'מאפייני מוסדות חינוך', 2011-2015) gives Kfar "
      "Saba's 'ממ\"ד חב\"ד' (symbol 410928) the founding year 1950 (that field spikes at 1950, so alone it would mean "
      "little). This listing is Kfar Saba's Chabad school, on Chabad Street. " + listed('119320') +
      " MEDIUM (an encyclopedia article, the ministry's year agreeing).", hebrewYear=5710),
    e('119359', 1965, 'stated', 'https://www.chabad.org.il/Magazines/Article.asp?ArticleID=289&CategoryID=375', 'medium',
      "Hiskashrus no. 477 (Rabbi Mordechai Menashe Laufer, 'חינוך על טהרת הקודש', on chabad.org.il, read Dec 10 through "
      "Firecrawl): 'חדר חב\"ד בבני-ברק הוקם בשנת תשכ\"ה עם שלושה תלמידים' (the Chabad cheder in Bnei Brak was set up "
      "in 5725, 1964-65, with three pupils), its board then Rabbis Moshe Yehuda Leib Landa, Yehuda Leib Zalmanov, Yaakov "
      "Katz, Shimon Moshe Diskin and Mordechai Goldschmid; the Rebbe wrote of it in 5730 as 'the only institution I have "
      "in Bnei Brak'; a new building for the Talmud Torah and Chabad synagogue was begun on 5 Kislev 5740. This listing "
      "is Bnei Brak's Talmud Torah Chabad. " + listed('119359') + " MEDIUM (a history column, not of the time).",
      hebrewYear=5725),
    e('119618', 1978, 'stated', 'https://www.chabad.org.il/Magazines/Article.asp?ArticleID=16513&CategoryID=2526', 'low',
      "Hiskashrus no. 1358 (Rabbi Mordechai Menashe Laufer, '\"ויהי בארבעים שנה\" כולל תפארת זקנים – לוי יצחק', on "
      "chabad.org.il, read Dec 10 through Firecrawl): 'כולל בעלי-הבתים בכפר חב\"ד הוקם כבר בשנת תשל\"ח' (Kfar Chabad's "
      "kollel for householders was set up already in 5738, 1977-78; the village secretary wrote of it on Rosh Chodesh "
      "Sivan 5738, citing 'כפר חב\"ד' part 2, Bukiet, p. 221); when the Rebbe launched the Tiferet Zkenim kollels in Av "
      "5740 its secretary wanted to rename it, but the Rebbe answered 'לכבוד כולל בית מנחם' and it kept its name. This "
      "listing, 'Colel Tiferet Zkenim', is at the Beit Menachem synagogue in Kfar Chabad. " + listed('119618') +
      " LOW: the column's kollel kept the name Beit Menachem, the listing says Tiferet Zkenim; probably the same "
      "kollel at the same synagogue, and it was there by 5738.", hebrewYear=5738),
])

if __name__ == '__main__':
    dump(B, 'work/founding-years/batches/hm-01.json')
