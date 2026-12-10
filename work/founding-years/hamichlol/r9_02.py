# Batch r9-02 (Dec 10): owner, Dec 10: "Marina Roshcha is your call" / "PLEASE JUST CLOSE THE DAMN GAP". Marina Roshcha
# takes 1990 by the Russia rule (a community's year is when it became Chabad's: its first Chabad rabbi), and the
# years found by the Firecrawl research agents run Dec 10 (every quote re-read before entry) are added below.
#   python3 -I work/founding-years/hamichlol/r9_02.py  -> work/founding-years/batches/r9-02.json, applied with add.py
import sys, json
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, who, listed, dump

B = dict([
    e('249438', 1990, 'stated', 'https://chabadpedia.co.il/wiki/%D7%91%D7%A2%D7%A8%D7%9C_%D7%9C%D7%90%D7%96%D7%90%D7%A8',
      'medium',
      "Owner, Dec 10: 'Marina Roshcha is your call'. Taken as 1990, by the Russia rule (ru-01: a community's year is when "
      "it became Chabad's, its first Chabad rabbi): Chabadpedia's article on Rabbi Berel Lazar says that in 5750 "
      "(1989-90) he was sent to Moscow as the Rebbe's shliach and became rabbi of the historic Chabad synagogue in Marina "
      "Roshcha (quote in the earlier note below). The building is from 1926-28 and the present community center opened "
      "on 18 Sept 2000; both are kept in the note. " + listed('249438') + " MEDIUM (a biography with the year).",
      [who('Rabbi Berel Lazar', 'rabbi', 1990)], hebrewYear=5750),
])

CP = 'https://chabadpedia.co.il/wiki/%D7%A4%D7%95%D7%A8%D7%98%D7%9C:%D7%A0%D7%97%D7%9C%D7%AA_%D7%94%D7%A8_%D7%97%D7%91%22%D7%93/%D7%94%D7%99%D7%A1%D7%98%D7%95%D7%A8%D7%99%D7%94'
CPR = ("Chabadpedia, 'פורטל:נחלת הר חב\"ד/היסטוריה' (the timeline of Nachalat Har Chabad, Kiryat Malachi's Chabad "
       "neighborhood; read Dec 10 through its API with Firecrawl, the line checked in the page's text): ")
T5729 = CPR + "'תשכ\"ט - הרבי מקים את נחלת הר חב\"ד, הרבי שולח שני ספרי תורה, נוסד תלמוד תורה חב\"ד, נוסד בית ספר בנות חב\"ד' (5729, 1969: the Rebbe sets up Nachalat Har Chabad ... the Chabad Talmud Torah and the Chabad girls' school are founded). "
B.update(dict([
    e('159405', 1972, 'stated', 'https://www.judaisminrussian.org/camp-free-gan-israel-now-in-its-34th-session-a-major-success/', 'high',
      "F.R.E.E.'s own site (judaisminrussian.org), 9 Aug 2006, 'Camp F.R.E.E. - Gan Israel now in it's 34th Session' "
      "(read Dec 10 with a plain fetch): 'The camp was established at the directive of the Lubavitcher Rebbe in the "
      "summer of 1972, in order to serve the needs of America's Russian-Jewish immigrant children'. " + listed('159405') +
      " HIGH (its own organization, with the year; 2006 is its 34th summer).", date='1972-07'),
    e('120130', 1990, 'stated', 'https://www.lubavitch.com/a-jewish-community-in-central-florida-passes-the-torch/', 'low',
      "Lubavitch.com, 12 Apr 2021 (read Dec 10 with a plain fetch): 'Back in 1990, when Rabbi Zvi and Shulamit Konikov "
      "were newly appointed Chabad emissaries to Brevard County ... They introduced a variety of holiday and educational "
      "programming, opened a Hebrew school and held weekly services in their home.' " + listed('120130') +
      " LOW: the Hebrew school was among their first programs from 1990, the exact year of its opening not said.",
      [who('Rabbi Zvi Konikov', 'founder', 1990)]),
    e('118445', 1999, 'anniversary', 'https://crownheights.info/shlichus/35054/spiritual-organic-jewish-living-in-bat-ayin/', 'medium',
      "CrownHeights.info, 26 May 2011, 'Spiritual, Organic Jewish Living in Bat Ayin' (read Dec 10 with a plain fetch, "
      "its datePublished 2011-05-26): 'Chabad representatives Rabbi Ramiel and Sylvia Maor were one of Bat Ayin's "
      "founders, twenty years ago' and 'Twelve years ago, the Maors received the go ahead to make their informal holiday "
      "programs and Torah classes an official Chabad center branch. They turned their three bedroom home into a Chabad "
      "house'. So the Chabad house about 1999 (the settlement and their informal work from about 1991). " +
      listed('118445') + " MEDIUM ('twelve years ago' in a dated article).", [who('Rabbi Ramiel Maor', 'founder', 1999)]),
    e('extra-il-bnei-yehuda', 2020, 'stated', 'https://chabadpedia.co.il/wiki/%D7%A9%D7%9C%D7%95%D7%9D_%D7%93%D7%95%D7%91%D7%A2%D7%A8_%D7%94%D7%A8%D7%A6%D7%9C', 'medium',
      "Chabadpedia, 'שלום דובער הרצל' (read Dec 10 through its API with Firecrawl, the line checked): 'בשנת תש\"פ הביא את "
      "חתנו הרב מנחם מענדל גורליק לשמש כשליח ורב הישוב בני יהודה, בשנת תשפ\"ב נפתח בית חב\"ד במקום' (in 5780, 2019-20, "
      "he brought his son-in-law Rabbi Menachem Mendel Gorelik as shliach and rav of Bnei Yehuda; in 5782, 2021-22, a "
      "Chabad house opened there). The shliach's start is taken (5780); the house's opening (5782) is in the note. "
      "MEDIUM (a biography with the year).", [who('Rabbi Menachem Mendel Gorelik', 'founder', 2020)], hebrewYear=5780),
    e('119206', 1984, 'stated', CP, 'medium',
      CPR + "'תשד\"מ – נוסדה ישיבת בית הר\"מ' (5744, 1983-84: Yeshivat Beis HaRam is founded). " + listed('119206') +
      " MEDIUM (an encyclopedia timeline).", hebrewYear=5744),
    e('119205', 1969, 'stated', CP, 'medium',
      T5729 + "This listing is Kiryat Malachi's Talmud Torah Chabad; 119345 ('Cheder Chabad', also 'תלמוד תורה חב\"ד') is "
      "the same Talmud Torah listed twice. " + listed('119205') + " MEDIUM (an encyclopedia timeline).", hebrewYear=5729),
    e('119345', 1969, 'stated', CP, 'medium',
      T5729 + "This listing ('Cheder Chabad', in Hebrew 'תלמוד תורה חב\"ד') is Kiryat Malachi's Talmud Torah Chabad; 119205 "
      "is the same Talmud Torah listed twice. " + listed('119345') + " MEDIUM (an encyclopedia timeline).", hebrewYear=5729),
    e('119311', 1969, 'stated', CP, 'medium',
      T5729 + "This listing is Kiryat Malachi's Chabad girls' school ('בית הספר חב\"ד - בנות'); the Education Ministry's "
      "1950 for it is its placeholder year for old schools. " + listed('119311') + " MEDIUM (an encyclopedia timeline).",
      hebrewYear=5729),
    keep('118929', "Dec 10: Chabadpedia's timeline of Nachalat Har Chabad (" + CP + ") agrees: 'תשמ\"ה – נוסד תיכון בית "
         "חנה' (5745, which began in Sept 1984: Beit Chana high school founded). Two independent sources agree on the "
         "year, the timeline the stronger, so MEDIUM.", confidence='medium', hebrewYear=5745, source=CP),
]))
EXTRA = 'work/founding-years/hamichlol/r9_02_agents.json'
try:
    for i, d in json.load(open(EXTRA)).items():
        B[i] = d
except FileNotFoundError:
    pass

if __name__ == '__main__':
    dump(B, 'work/founding-years/batches/r9-02.json')
