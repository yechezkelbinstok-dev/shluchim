# Earlier eras (Dec 8): the Rebbeim's shluchim and the Chabad communities of earlier periods in the FSU, as their own
# records in `eras` on today's listing for the place. Owner, Dec 8: "when I do the full history thing, absolutely, they
# are emissaries of the Rebbeim ... It just has to be done properly if there was no Hemshech till today". So each era has
# its own start and end, and `hemshech` says whether it runs on unbroken into today's center: "no" (a known break; the
# center's year is its own), "possible" (a line that may run on; the owner decides), or "unknown" (to check).
# Each era: what, where, people, sentBy, from, until, hemshech, sources, quote. Idempotent: replaces `eras`.
# python3 work/founding-years/fsu/eras01.py
import json, urllib.parse

P = 'data/founding-years.json'
D = json.load(open(P, encoding='utf-8'))
C = D['centers']


def cpd(t):
    return 'https://chabadpedia.co.il/wiki/' + urllib.parse.quote(t.replace(' ', '_'))


VEY = 'https://veyadata.org/ (data/veyadata, event'
QJL = ('https://www.queensjewishlink.com/index.php/local/20-community-corner/by-sergey-kadinsky/'
       '12106-rabbi-emanuel-shimonov-reflects-on-30-years-since-immigrating')

ERAS = {
 '237922': [dict(
    what="Rabbi Shmuel Levitin's network in Georgia: chief rabbi of several towns from Kutaisi, about twenty Chabad "
         "families under him as rabbis, teachers and shochtim, and Tomchei Tmimim Kutaisi (about 600 students at its "
         "height; underground 1931-1933, refounded 1938, closed Sept 1945)",
    where='Kutaisi and towns of Georgia (Tbilisi too)',
    people=['Rabbi Shmuel Levitin', 'Rabbi Avraham Levi Slavin (rav of Kutaisi 1925-1939)',
            'Rabbi Simon Yakobashvili (the Rebbe Rayatz\'s emissary, 1926)'],
    sentBy='the Rebbe Rashab, then the Rebbe Rayatz', **{'from': '1916', 'until': '1946'}, hemshech='no',
    sources=[cpd('גאורגיה'), VEY + 's: Levitin network 1916-1925; the Kutaisi yeshiva 1931-1933, 1938, closed 1945-09)'],
    quote="'השליח הראשון היה הרב שמואל לויטין שנשלח בשנת תרע\"ו לעיר כותאיס שבגרוזיה' (the first emissary was Rabbi "
          "Shmuel Levitin, sent in 5676 to Kutaisi); 'בשנת תש\"ו עזבו השלוחים את גיאורגיה' (in 5706, 1946, the "
          "emissaries left Georgia). Today's center: 1987 (Merkos); Kozlovsky in Tbilisi from 5765 (2005).")],
 '249317': [
   dict(what="The Rebbe Rashab's emissaries to Samarkand: Rabbi Shlomo Yehuda Leib Eliezrov (sent from Hebron, rav of "
             "the city and of its Bukharan community, a beis din), then also his nephew Rabbi Avraham Chaim Naeh, who "
             "taught, fixed the shechita and printed 'Chinuch LaNaar' for the Bukharan Jews",
        where='Samarkand', people=['Rabbi Shlomo Yehuda Leib Eliezrov (about 1890-1920)', 'Rabbi Avraham Chaim Naeh (from 1911)'],
        sentBy='the Rebbe Rashab', **{'from': '1890', 'until': '1920'}, hemshech='possible',
        sources=[cpd('אוזבקיסטן'), cpd('סמרקנד'), cpd('חזקיהו קייקוב'), QJL],
        quote="Chabadpedia (Uzbekistan): Eliezrov 'נשלח בשנת תרנ\"ב (ואולי אף מספר שנים קודם) ... ובברכת רבו אדמו\"ר "
              "הרש\"ב, שם שימש כרב העיר והקהילה הבוכרית' (sent in 5652, 1892, perhaps a few years earlier, with the "
              "Rebbe Rashab's blessing; rav of the city and the Bukharan community); Queens Jewish Link (2025): 'Chabad "
              "shliach Rabbi Shlomo Leib Eliezrov, who settled in Samarkand in 1890'. Chabadpedia (Kaikov): 'בשנת "
              "תר\"פ כאשר הרב אליעזרוב השלים את שליחותו' (in 5680, 1920, he finished his shlichus). Hemshech: see the "
              "Bukharan line below."),
   dict(what="The Bukharan rabbis Eliezrov taught, and their underground: Rabbi Chizkiyahu Kaikov, Eliezrov's student, "
             "whom Eliezrov sent back in 1920 to serve as rav, later chief rabbi of Samarkand and one of the heads of its "
             "Chabad group, given the shlichus of mikvaos by the Rebbe Rayatz in 5686 (died 1966); Rabbi Daniel "
             "Shakarov, Eliezrov's student, who ran a yeshiva and took it underground when it was closed in 1930, "
             "'continuing to educate generations of Bukharian youths during the Soviet period' with a method Chabad "
             "made; and Rabbi Emanuel Shimonov (born 1961 in Samarkand, taught in that underground), whom Chabadpedia "
             "calls the Rebbe's shliach and the city's rabbi in the 1990s (his family left in 1994; he served in "
             "Uzbekistan about three more years)",
        where='Samarkand',
        people=['Rabbi Chizkiyahu Kaikov (rav from 1920, died 10 Teves 5726, 1966)', 'Rabbi Daniel Shakarov',
                'Rabbi Emanuel Shimonov (1990s)'],
        sentBy='Eliezrov (the Rebbe Rashab\'s shliach); Kaikov also by the Rebbe Rayatz', **{'from': '1920', 'until': 'mid 1990s'},
        hemshech='possible', sources=[cpd('חזקיהו קייקוב'), QJL, cpd('אוזבקיסטן')],
        quote="Queens Jewish Link (5 Feb 2025), Shimonov: 'This underground cheder operated under a method created by "
              "Chabad ... Among his teachers was Rabbi Daniel Shakarov, a talmid of Chabad shliach Rabbi Shlomo Leib "
              "Eliezrov ... When it was closed by the government in 1930, he took the classes underground'. If this "
              "line counts as Chabad's, Samarkand runs unbroken from about 1890 to the mid 1990s. Still to check: "
              "1997-2005, before Rabbi Yitzchak Jacobson (Merkos's record, 2005; 'Samarkand's chief Rabbi Isaac "
              "Jacobson', FJC, April 2007)."),
   dict(what="The Rebbe Rayatz's emissary Rabbi Simcha Gorodetsky: a large Talmud Torah and 'Tiferes Bachurim' (150 "
             "students at first, about a thousand later, 25 melamdim), until WWII",
        where='Samarkand', people=['Rabbi Simcha Gorodetsky'], sentBy='the Rebbe Rayatz',
        **{'from': '1926', 'until': 'WWII'}, hemshech='no', sources=[cpd('סמרקנד'), VEY + ' 1926)'],
        quote="'מיד עם בואו לסמרקנד בשנת תרפ\"ו יסד \"תלמוד תורה\" גדול' (as soon as he came to Samarkand in 5686 he "
              "founded a large Talmud Torah)."),
   dict(what="The Chabad community of the war refugees and the Samarkand underground: Tomchei Tmimim Samarkand "
             "(reorganized Sept 1942, closed Dec 1945; refounded underground in the 1950s with ten students under Rabbi "
             "Michoel Mishulovin), three minyanim, and Rabbi Eliyahu Levin, rav of the Lubavitch community (died 1968)",
        where='Samarkand', people=['Rabbi Eliyahu Levin (died 2 Adar 5728, 1968)', 'Rabbi Michoel Mishulovin',
                                   'Rabbi Hillel Zaltzman'],
        sentBy='', **{'from': '1941', 'until': 'early 1970s'}, hemshech='no',
        sources=[cpd('סמרקנד'), cpd('אליהו לוין'), cpd('אוזבקיסטן'), VEY + 's 1941-10, 1942-09, 1945-12)'],
        quote="'עד התחלות שנות הלמ\"דים הראשונות, חסידי חב\"ד בסמרקנד החזיקו מדי שבת 3 מניינים' (until the early 5730s "
              "the Chassidim kept three minyanim every Shabbos); 'בשנות הלמ\"דים הראשונות עלו רוב מוחלט של אנ\"ש לארץ "
              "הקודש' (in the early 5730s nearly all made aliyah). The Bukharan line above carried on."),
 ],
 '117887': [dict(
    what="The Chabad community of Tashkent: war refugees from summer 1941 (part of the Moscow community moved there "
         "in 1942), a Tomchei Tmimim branch (about 60 boys), chadarim (Rabbi Aharon Chazan's four, about 80 children, "
         "from 5704), a Chabad shul and an underground mikvah; it lasted until most made aliyah in the early 1970s",
    where='Tashkent',
    people=['Rabbi Shneur Zalman Garelik (rav in WWII)', 'Rabbi Yaakov Shneur Zalman Pevzner (Bober), rav in the '
            '1950s-60s', 'Rabbi Aharon Chazan'],
    sentBy='', **{'from': '1941', 'until': '1971-72'}, hemshech='no',
    sources=[cpd('טשקנט'), VEY + 's: Tashkent 1941-1943)', cpd('יעקב שניאור זלמן פבזנר'), cpd('אבא דוד גורביץ'),
             cpd('שואל משה קליין'), cpd('לוי פרסמן'), cpd('מרדכי קוזלינר')],
    quote="'החסידים החלו להגיע לטשקנט בקיץ תש\"א' (the Chassidim began arriving in summer 5701); 'הקהילה המשיכה "
          "להתקיים עוד כחצי יובל שנים, עד שנות הלמ\"דים הראשונות, או אז רוב אנשי קהילת חב\"ד בעיר עלו לארץ הקודש' (it "
          "lasted about 25 more years, to the early 5730s, when most made aliyah). Checked Dec 8: its rav, Rabbi Pevzner, "
          "died in Tashkent on 13 Nisan 5731 (1971), and its leaders left in 1971-72 (Pressman and Gurevitch in 5731, "
          "Kozliner early 5732, Klein Kislev 5732). Gurevitch, 'one of its former sons', came back from Crown Heights "
          "on the Rebbe's shlichus in 5750 (1990). No one is known to have led a Chabad community there between, so "
          "no hemshech; today's year (1990) stands. Loose end: Rabbi Emanuel Shimonov (Queens Jewish Link, 5 Feb 2025) "
          "says he learned in Tashkent, apparently in the late 1970s, with 'Rabbi Moshe Aron Geisinsky', but the "
          "Chassid of that name left Russia in 1946 (CrownHeights.info, 15 Dec 2012), so who it was is unclear.")],
 '4936718': [dict(
    what="Almaty's Chabad shul after WWII (refugees), Rabbi Yosef Nimotin's mikvah in his home (he kept the Ohel of "
         "Rabbi Levi Yitzchak), and R' Hillel Liberow, rav and shochet",
    where='Almaty', people=['R\' Hillel Liberow (died 8 Cheshvan 5743, Oct 1982)',
                            'Rabbi Yosef Nimotin (left the USSR in 5739, 1979)'], sentBy='',
    **{'from': 'after WWII', 'until': '1982'}, hemshech='no',
    sources=[cpd('קזחסטן'), cpd('הלל ליברוב'), cpd('יוסף נימוטין'),
             'https://beismoshiach.org/articles/chabad-empire-in-kazakhstan.html'],
    quote="Chabadpedia: 'לאחר סיום מלחמת העולם השנייה ... הוקם בית כנסת חב\"די שפעל עד שנות הנו\"נים' (after WWII a "
          "Chabad shul was set up that ran until the 5750s, the 1990s). Beis Moshiach, 2019: R' Hillel Liberow 'was rav "
          "of the community and a shochet in Alma Ata for many years. He remained on shlichus there until his passing "
          "in 5743'. Checked Dec 8: Liberow, 'rav of the community and shochet in Alma Ata', stayed on the Rebbe's word "
          "and died there on 8 Cheshvan 5743 (25 Oct 1982); Nimotin, who kept the Ohel, left in 5739 (1979). When "
          "Cohen came in 1994 there was no shliach in Kazakhstan, and the shul he found opened only on Shabbos "
          "10:00-12:00 with a gabbai, no rav (Beis Moshiach, 2019). So no hemshech: 12 years with no Chabad rav; "
          "today's year (1994) stands.")],
}

OLD = ("Owner, Dec 8: earlier eras like this were separate periods, not necessarily continuous to today, like the "
       "shadarim (shluchei derabanan) sent to places in Ukraine; so they don't set the year.")
NEW = ("Owner, Dec 8: the Rebbeim's earlier shluchim are part of the full history, recorded as their own eras (start and "
       "end, in 'eras'); today's center takes its own year only where there was no continuity (hemshech) to today.")
n = 0
for i, eras in ERAS.items():
    C[i]['eras'] = eras
for i, e in C.items():
    if OLD in e.get('note', ''):
        e['note'] = e['note'].replace(OLD, NEW); n += 1
open(P, 'w', encoding='utf-8').write(json.dumps(D, indent=1, ensure_ascii=False) + '\n')
print(len(ERAS), 'listings with eras;', n, 'notes reworded')
