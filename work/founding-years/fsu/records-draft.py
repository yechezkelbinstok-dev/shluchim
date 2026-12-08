# DRAFT, not in use (Dec 8): waiting on the owner for where history records go and what they look like (he objected
# to calling them 'dots': the end result is the complete sourced history, who/where/when/what). The research is kept here.
# Earlier records (Dec 8): the Rebbeim's earlier shluchim and the earlier Chabad institutions and communities in the FSU,
# each its own dot: where it was, when it began (`from`), when it ended (`end`). Owner, Dec 8: "when I do the full
# history thing, absolutely, they are emissaries of the Rebbeim"; "Why does there have to be continuity? You know a dot
# can disappear, right?" So a dot appears in its start year and disappears in its end year; today's center is a
# separate dot with its own year. An end (or start) no source gives is a placeholder, flagged with `revisit` (owner,
# Nov 9, on the 1984 centres: "give them an ending date because they have to have one but absolutely needs to be noted
# somewhere that it needs to be revisited"). `near` is today's listing for the place (the research page shows the dots
# in its note panel). Writes data/earlier-dots.json (replaces it).
# python3 work/founding-years/fsu/dots01.py
import json, urllib.parse


def cpd(t):
    return 'https://chabadpedia.co.il/wiki/' + urllib.parse.quote(t.replace(' ', '_'))


VEY = 'https://veyadata.org/ (data/veyadata)'
QJL = ('https://www.queensjewishlink.com/index.php/local/20-community-corner/by-sergey-kadinsky/'
       '12106-rabbi-emanuel-shimonov-reflects-on-30-years-since-immigrating')
BM = 'https://beismoshiach.org/articles/chabad-empire-in-kazakhstan.html'
PLACES = {  # city centres
    'Kutaisi': ('GEO', 42.2662, 42.7180, '237922'), 'Samarkand': ('UZB', 39.6547, 66.9758, '249317'),
    'Tashkent': ('UZB', 41.2995, 69.2401, '117887'), 'Almaty': ('KAZ', 43.2389, 76.8897, '4936718')}


def dot(i, city, what, frm, end, sources, quote, people=(), sentBy='', fromNote='', endNote='', fromPh='', endPh=''):
    cc, lat, lon, near = PLACES[city]
    d = dict(id=i, city=city, country=cc, lat=lat, lon=lon, precision='city', near=near, what=what,
             people=list(people), sentBy=sentBy, **{'from': frm}, end=end, sources=sources, quote=quote)
    if fromNote: d['fromNote'] = fromNote
    if endNote: d['endNote'] = endNote
    if fromPh: d['fromIsPlaceholder'] = True; d['revisitFrom'] = fromPh
    if endPh: d['endIsPlaceholder'] = True; d['revisit'] = endPh
    return d


DOTS = [
    # ---- Georgia
    dot('geo-levitin', 'Kutaisi',
        "Rabbi Shmuel Levitin's network in Georgia: chief rabbi of several towns from Kutaisi, about twenty Chabad "
        "families under him as rabbis, teachers and shochtim, and Tomchei Tmimim Kutaisi (about 600 students at its height)",
        1916, 1946, [cpd('גאורגיה'), VEY + ', place p031, event Levitin network 1916-1925'],
        "'השליח הראשון היה הרב שמואל לויטין שנשלח בשנת תרע\"ו לעיר כותאיס שבגרוזיה' (the first emissary was Rabbi Shmuel "
        "Levitin, sent in 5676 to Kutaisi); 'בשנת תש\"ו עזבו השלוחים את גיאורגיה' (in 5706 the emissaries left Georgia).",
        ['Rabbi Shmuel Levitin', 'Rabbi Avraham Levi Slavin (rav of Kutaisi 1925-1939)',
         "Rabbi Simon Yakobashvili (the Rebbe Rayatz's emissary, 1926)"], 'the Rebbe Rashab, then the Rebbe Rayatz'),
    dot('geo-tt-1931', 'Kutaisi', "Tomchei Tmimim's underground yeshiva in Kutaisi (moved from Baku)", 1931, 1933,
        [VEY + ', place p031; events 1931-06, 1932-01, 1933-04-10'],
        "veyadata: 'המחלקה הראשונה: תמוז תרצ\"א – ערב פסח תרצ\"ג' (the first department: Tammuz 5691 to Erev Pesach 5693, "
        "when its management was arrested).", ['Rabbi Michoel Lipsker', 'Rabbi Zalman Levitin'], 'the Rebbe Rayatz'),
    dot('geo-tt-1938', 'Kutaisi', "Tomchei Tmimim Kutaisi refounded, the centre of the yeshiva's departments in Georgia",
        1938, 1945, [VEY + ', place p031; events 1938-04, 1945-09'],
        "veyadata: 'המחלקה השנייה: סביבות פסח תרח\"צ – שלהי תש\"ה' (the second department: about Pesach 5698 to the end of "
        "5705); Sept 1945, the yeshiva closed and its last students moved to Samarkand.",
        ['Rabbi Yosef Goldberg', 'Rabbi Moshe Morozov', 'Rabbi Sholom Mendel Kalmenson'], 'the Rebbe Rayatz'),
    # ---- Samarkand
    dot('sam-eliezrov', 'Samarkand',
        "The Rebbe Rashab's shliach Rabbi Shlomo Yehuda Leib Eliezrov, rav of the city and its Bukharan community "
        "(with a beis din); from 1911 also his nephew Rabbi Avraham Chaim Naeh, who taught, fixed the shechita and "
        "printed 'Chinuch LaNaar' for the Bukharan Jews", 1890, 1920,
        [QJL, cpd('אוזבקיסטן'), cpd('סמרקנד'), cpd('חזקיהו קייקוב')],
        "Queens Jewish Link (5 Feb 2025): 'Chabad shliach Rabbi Shlomo Leib Eliezrov, who settled in Samarkand in "
        "1890'; Chabadpedia (Uzbekistan): sent 'בשנת תרנ\"ב (ואולי אף מספר שנים קודם)' (5652, 1892, perhaps a few years "
        "earlier); Chabadpedia (Kaikov): 'בשנת תר\"פ כאשר הרב אליעזרוב השלים את שליחותו' (in 5680 he finished his "
        "shlichus).", ['Rabbi Shlomo Yehuda Leib Eliezrov', 'Rabbi Avraham Chaim Naeh (from 1911)'], 'the Rebbe Rashab',
        fromNote='1890 (Queens Jewish Link); Chabadpedia: 1892 or a few years earlier'),
    dot('sam-kaikov', 'Samarkand',
        "Rabbi Chizkiyahu Kaikov, Eliezrov's student, rav and later chief rabbi of Samarkand and one of the heads of its "
        "Chabad group: underground chadarim, mikvaos (the Rebbe Rayatz's shlichus to him, 5686), shochtim; arrested "
        "1949 and sentenced to 25 years, freed after Stalin's death", 1920, 1966, [cpd('חזקיהו קייקוב')],
        "'בשנת תר\"פ ... הורה לו לחזור לסמרקנד ולמלא את תפקידו כרב' (in 5680 Eliezrov told him to go back to Samarkand "
        "and serve as rav); died 10 Teves 5726 (1966).", ['Rabbi Chizkiyahu Kaikov'],
        "Eliezrov (the Rebbe Rashab's shliach); the Rebbe Rayatz (mikvaos, 5686)"),
    dot('sam-shakarov', 'Samarkand',
        "Rabbi Daniel Shakarov's yeshiva, Eliezrov's student, taken underground when the government closed it: chadarim "
        "for Bukharan boys 'under a method created by Chabad' (ten who each taught ten)", 1930, 1986, [QJL],
        "Queens Jewish Link (5 Feb 2025), Rabbi Emanuel Shimonov: 'In the early Soviet years, Rabbi Shakarov operated a "
        "yeshivah. When it was closed by the government in 1930, he took the classes underground, continuing to educate "
        "generations of Bukharian youths during the Soviet period.'", ['Rabbi Daniel Shakarov'],
        fromNote='1930, when it went underground; the yeshiva itself ran from the early Soviet years',
        endPh="Placeholder end: the article says only 'during the Soviet period'; 1986 is glasnost, when synagogues and "
              "yeshivos reopened. Revisit (Niyazov's 'Defiance in Samarkand')."),
    dot('sam-gorodetsky', 'Samarkand',
        "The Rebbe Rayatz's shliach Rabbi Simcha Gorodetsky: a large Talmud Torah and 'Tiferes Bachurim' (150 students "
        "at first, about a thousand later, 25 melamdim)", 1926, 1941, [cpd('סמרקנד'), VEY + ', event 1926'],
        "'מיד עם בואו לסמרקנד בשנת תרפ\"ו יסד \"תלמוד תורה\" גדול' (as soon as he came in 5686 he founded a large Talmud "
        "Torah); 'פעל רבות ... עד למלחמת העולם השנייה' (worked there until WWII).", ['Rabbi Simcha Gorodetsky'],
        'the Rebbe Rayatz',
        endPh="Placeholder end: Chabadpedia says 'until WWII' (he was arrested several times). Revisit (Yahadus "
              "HaDemamah, his chapter)."),
    dot('sam-tt-1941', 'Samarkand', "Tomchei Tmimim Samarkand, the war refugees' yeshiva", 1941, 1946,
        [cpd('אוזבקיסטן'), VEY + ', events 1941-10, 1942-09, 1945-12'],
        "veyadata: the group of students from Yegorevsk reached Samarkand in Oct 1941; the yeshiva reorganized Sept "
        "1942; Dec 1945 'הישיבה בסמרקנד נסגרת'. Chabadpedia: 'המחלקה בעיר זו המשיכה להתקיים עד אמצע הקיץ תש\"ו' (it "
        "went on until the middle of summer 5706, 1946).",
        ['Rabbi Michoel Teitelbaum', 'Rabbi Nissan Nemanov', 'Rabbi Yona HaKohen'], 'the Rebbe Rayatz',
        endNote='1946 (Chabadpedia); veyadata: closed Dec 1945'),
    dot('sam-community', 'Samarkand',
        "The Chabad community of Samarkand (the war refugees and those who stayed after 1946): three minyanim every "
        "Shabbos, farbrengens, an underground yeshiva (refounded in the 5720s with ten students under Rabbi Michoel "
        "Mishulovin), Rabbi Eliyahu Levin its rav (died 1968)", 1941, 1972, [cpd('סמרקנד'), cpd('אוזבקיסטן'), cpd('אליהו לוין')],
        "'עד התחלות שנות הלמ\"דים הראשונות, חסידי חב\"ד בסמרקנד החזיקו מדי שבת 3 מניינים'; 'בשנות הלמ\"דים הראשונות עלו "
        "רוב מוחלט של אנ\"ש לארץ הקודש' (in the early 5730s nearly all made aliyah).",
        ['Rabbi Eliyahu Levin', 'Rabbi Michoel Mishulovin', 'Rabbi Hillel Zaltzman', 'Rabbi Mendel Futerfas'],
        endPh="Placeholder end: 'the early 5730s' (1970-1973); the year nearly all left was not found."),
    dot('sam-shimonov', 'Samarkand',
        "Rabbi Emanuel Shimonov, the Rebbe's shliach and the city's rabbi (born in Samarkand 1961, taught in its "
        "underground cheder)", 1990, 1994, [cpd('סמרקנד'), QJL],
        "Chabadpedia: 'הרב עמנואל שמעונוב - שליח ורב העיר בשנות הנ'' (shliach and the city's rabbi in the 5750s); Queens "
        "Jewish Link: his family left for Queens in 1994 (he served in Uzbekistan, from Tashkent, about three more years).",
        ['Rabbi Emanuel Shimonov'], 'the Rebbe',
        fromPh="Placeholder start: Chabadpedia says only 'in the 5750s'; he was already a shochet and mohel in the 1980s."),
    # ---- Tashkent
    dot('tas-community', 'Tashkent',
        "The Chabad community of Tashkent: war refugees from summer 1941 (part of the Moscow community moved there in "
        "1942), a Chabad shul, an underground mikvah, chadarim (Rabbi Aharon Chazan's four for other children, about 80, "
        "from 5704), Rabbi Shneur Zalman Garelik its rav in the war, then Rabbi Yaakov Shneur Zalman Pevzner (Bober)",
        1941, 1971, [cpd('טשקנט'), cpd('יעקב שניאור זלמן פבזנר'), cpd('שואל משה קליין'), cpd('אבא דוד גורביץ'),
                     VEY + ', place p505'],
        "'החסידים החלו להגיע לטשקנט בקיץ תש\"א'; 'הקהילה המשיכה להתקיים ... עד שנות הלמ\"דים הראשונות, או אז רוב אנשי קהילת "
        "חב\"ד בעיר עלו לארץ הקודש'. Its rav Pevzner died in Tashkent on 13 Nisan 5731 (1971); its leaders left in 1971 "
        "(Pressman and Gurevitch in 5731, Kozliner early 5732, Klein reached Eretz Yisrael 19 Kislev 5732).",
        ['Rabbi Shneur Zalman Garelik', 'Rabbi Yaakov Shneur Zalman Pevzner (Bober)', 'Rabbi Aharon Chazan',
         'Rabbi Mordechai Kozliner', 'Reb Shaul Moshe Klein'],
        endNote='1971: its rav died and its leaders left; a few stayed'),
    dot('tas-tt', 'Tashkent', "Tomchei Tmimim Tashkent (about 60 boys in the war; the seat of Rabbi Yona HaKohen)", 1943, 1969,
        [cpd('שואל משה קליין'), VEY + ', place p505'],
        "Chabadpedia (Klein): he came to Tashkent at 16 (1943) and joined the group of bochurim 'שהיוותה את הבסיס להקמתה "
        "של ישיבת תומכי תמימים טשקנט'; 'עם סגירת סניף ישיבת תומכי תמימים בטשקנט בשלהי שנות הכ\"פים' (it closed at the end "
        "of the 5720s).", ['Rabbi Shlomo Chaim Kesselman', 'Rabbi Yona HaKohen'], 'the Rebbe Rayatz',
        endPh="Placeholder end: 'the end of the 5720s' (about 1967-1970)."),
    # ---- Almaty
    dot('alm-shul', 'Almaty', "Almaty's Chabad shul, set up by the war refugees", 1945, 1994,
        [cpd('קזחסטן'), BM],
        "Chabadpedia: 'לאחר סיום מלחמת העולם השנייה הגיעו למדינה פליטי המלחמה מאירופה. בזמן זה הוקם בית כנסת חב\"די שפעל עד "
        "שנות הנו\"נים' (after WWII ... a Chabad shul was set up that ran until the 5750s). When Rabbi Yeshaya Cohen came "
        "in 1994 the shul he found opened only on Shabbos 10:00-12:00, with a gabbai and no rav (Beis Moshiach, 2019).",
        fromNote="'after the end of WWII'",
        endPh="Placeholder end: 'until the 5750s'; 1994 is when Cohen came. Revisit."),
    dot('alm-liberow', 'Almaty', "Rabbi Hillel Liberow, rav and shochet of Almaty's community (kept there by the Rebbe)",
        1945, 1982, [cpd('הלל ליברוב'), BM],
        "Chabadpedia: 'שימש כרב הקהילה והשוחט באלמא אטא במשך כמה שנים'; asked about leaving, 'הרבי ענה שעליו להישאר "
        "באלמא אטא'; died there on 8 Cheshvan 5743 (25 Oct 1982).", ['Rabbi Hillel Liberow'],
        fromPh="Placeholder start: when he became rav was not found (he had fled the Nazis in the war)."),
    dot('alm-nimotin', 'Almaty',
        "Rabbi Yosef Nimotin: a kosher mikvah in his home, and the upkeep of the Ohel of Rabbi Levi Yitzchak", 1944, 1979,
        [cpd('יוסף נימוטין'), cpd('קזחסטן')],
        "'לאחר פטירתו של ר' לוי יצחק עסק באחזקת וניקיון הציון עד יציאתו מרוסיה בשנת תשל\"ט' (after Rabbi Levi Yitzchak's "
        "passing, Av 5704, he kept the tziyun until he left Russia in 5739); 'הקים בביתו מקוה טהרה'.",
        ['Rabbi Yosef Nimotin'], fromNote='1944, Rabbi Levi Yitzchak\'s passing (the mikvah from the war years)'),
]

OUT = {'about': "Earlier Chabad dots: the Rebbeim's earlier shluchim and earlier Chabad institutions and communities, "
                "each its own dot from its start (`from`) until it ended (`end`); a dot can disappear, and today's "
                "center at the same place is a separate dot with its own year. Placeholder starts and ends are flagged "
                "(`fromIsPlaceholder`/`endIsPlaceholder`, with `revisitFrom`/`revisit`). `near` is today's chabad.org "
                "listing for the place. Started Dec 8 with the FSU outside Russia and Ukraine "
                "(work/founding-years/fsu/dots01.py).",
       'dots': DOTS}
open('work/founding-years/fsu/records-draft.json', 'w', encoding='utf-8').write(json.dumps(OUT, indent=1, ensure_ascii=False) + '\n')
print(len(DOTS), 'dots;', sum(1 for d in DOTS if d.get('endIsPlaceholder') or d.get('fromIsPlaceholder')), 'with a placeholder')
