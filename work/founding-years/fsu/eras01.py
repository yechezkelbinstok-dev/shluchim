# Earlier eras (Dec 8): the Rebbeim's shluchim and the Chabad communities of earlier periods in the FSU, as their own
# records in `eras` on today's listing for the place. Owner, Dec 8: "when I do the full history thing, absolutely, they
# are emissaries of the Rebbeim ... It just has to be done properly if there was no Hemshech till today". So each era has
# its own start and end, and `hemshech` says whether it runs on unbroken into today's center: "no" (a known break; the
# center's year is its own), or "unknown" (to check; if it did run on, the center's year goes back).
# Each era: what, where, people, sentBy, from, until, hemshech, sources, quote. Idempotent: replaces `eras`.
# python3 work/founding-years/fsu/eras01.py
import json, urllib.parse

P = 'data/founding-years.json'
D = json.load(open(P, encoding='utf-8'))
C = D['centers']


def cpd(t):
    return 'https://chabadpedia.co.il/wiki/' + urllib.parse.quote(t.replace(' ', '_'))


VEY = 'https://veyadata.org/ (data/veyadata, event'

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
   dict(what="The Rebbe Rashab's emissaries to Samarkand: Rabbi Shlomo Yehuda Leib Eliezrov (came often from Hebron, "
             "where he was rav), then his nephew Rabbi Avraham Chaim Naeh, who taught, fixed the shechita and printed "
             "'Chinuch LaNaar' for the Bukharan Jews",
        where='Samarkand', people=['Rabbi Shlomo Yehuda Leib Eliezrov', 'Rabbi Avraham Chaim Naeh (from 1911)'],
        sentBy='the Rebbe Rashab', **{'from': 'before 1911', 'until': ''}, hemshech='no', sources=[cpd('סמרקנד')],
        quote="'בשנת תרע\"א ... יצא הרב נאה בשליחות אדמו\"ר הרש\"ב, לעיר סמרקנד ... למלאות את מקום דודו הרב שלמה יהודה "
              "לייב אליעזרוב' (in 5671 Rabbi Naeh went on the Rebbe Rashab's shlichus to Samarkand, in his uncle "
              "Eliezrov's place)."),
   dict(what="The Rebbe Rayatz's emissary Rabbi Simcha Gorodetsky: a large Talmud Torah and 'Tiferes Bachurim' (150 "
             "students at first, about a thousand later, 25 melamdim), until WWII",
        where='Samarkand', people=['Rabbi Simcha Gorodetsky'], sentBy='the Rebbe Rayatz',
        **{'from': '1926', 'until': 'WWII'}, hemshech='no', sources=[cpd('סמרקנד'), VEY + ' 1926)'],
        quote="'מיד עם בואו לסמרקנד בשנת תרפ\"ו יסד \"תלמוד תורה\" גדול' (as soon as he came to Samarkand in 5686 he "
              "founded a large Talmud Torah)."),
   dict(what="The Chabad community of the war refugees and the Samarkand underground: Tomchei Tmimim Samarkand "
             "(reorganized Sept 1942, closed Dec 1945), then three minyanim and a yeshiva until most made aliyah",
        where='Samarkand', people=[], sentBy='', **{'from': '1941', 'until': 'early 1970s'}, hemshech='unknown',
        sources=[cpd('סמרקנד'), VEY + 's 1941-10, 1942-09, 1945-12)'],
        quote="'עד התחלות שנות הלמ\"דים הראשונות, חסידי חב\"ד בסמרקנד החזיקו מדי שבת 3 מניינים' (until the early 5730s "
              "the Chassidim kept three minyanim every Shabbos); 'בשנות הלמ\"דים הראשונות עלו רוב מוחלט של אנ\"ש לארץ "
              "הקודש'. Then in the 1990s 'הרב עמנואל שמעונוב - שליח ורב העיר'. Whether anyone carried on between "
              "was not found (to check).")],
 '117887': [dict(
    what="The Chabad community of Tashkent: war refugees from summer 1941 (part of the Moscow community moved there "
         "in 1942), a Tomchei Tmimim branch (about 60 boys), chadarim (Rabbi Aharon Chazan's four, about 80 children, "
         "from 5704), a Chabad shul and an underground mikvah; it lasted until most made aliyah in the early 1970s",
    where='Tashkent',
    people=['Rabbi Shneur Zalman Garelik (rav in WWII)', 'Rabbi Yaakov Shneur Zalman Pevzner (Bober), rav in the '
            '1950s-60s', 'Rabbi Aharon Chazan'],
    sentBy='', **{'from': '1941', 'until': 'early 1970s'}, hemshech='unknown',
    sources=[cpd('טשקנט'), VEY + 's: Tashkent 1941-1943)'],
    quote="'החסידים החלו להגיע לטשקנט בקיץ תש\"א' (the Chassidim began arriving in summer 5701); 'הקהילה המשיכה "
          "להתקיים עוד כחצי יובל שנים, עד שנות הלמ\"דים הראשונות, או אז רוב אנשי קהילת חב\"ד בעיר עלו לארץ הקודש' (it "
          "lasted about 25 more years, to the early 5730s, when most made aliyah). Gurevitch came in 1990; whether "
          "anyone carried on between was not found (to check).")],
 '4936718': [dict(
    what="Almaty's Chabad shul after WWII (refugees), Rabbi Yosef Nimotin's mikvah in his home (he kept the Ohel of "
         "Rabbi Levi Yitzchak), and R' Hillel Liberow, rav and shochet",
    where='Almaty', people=['R\' Hillel Liberow (until 1983)', 'Rabbi Yosef Nimotin'], sentBy='',
    **{'from': 'after WWII', 'until': '1990s'}, hemshech='unknown',
    sources=[cpd('קזחסטן'), 'https://beismoshiach.org/articles/chabad-empire-in-kazakhstan.html'],
    quote="Chabadpedia: 'לאחר סיום מלחמת העולם השנייה ... הוקם בית כנסת חב\"די שפעל עד שנות הנו\"נים' (after WWII a "
          "Chabad shul was set up that ran until the 5750s, the 1990s). Beis Moshiach, 2019: R' Hillel Liberow 'was rav "
          "of the community and a shochet in Alma Ata for many years. He remained on shlichus there until his passing "
          "in 5743'. Cohen came in 1994 and said Kazakhstan had no shliach; whether that shul was still running and "
          "passed to him is to check.")],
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
