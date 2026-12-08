# Igros Kodesh pass 1 (Dec 8): founding dates from the Rebbe's letters (Igros Kodesh, text via rebbesletters.com /
# chabadlibrary.org) and from veyadata.org (built on the Frierdiker Rebbe's Igros Kodesh). Run once.
import json
P = '/home/user/shetachim/data/founding-years.json'
D = json.load(open(P)); C = D['centers']
CL = 'https://chabadlibrary.org/books/'
VY = 'https://veyadata.org/'
IK = 'Igros Kodesh (the Rebbe)'
VYN = 'veyadata.org (וידעת, built on the Frierdiker Rebbe\'s Igros Kodesh and Sefer HaSichos)'

def change(k, note, keep_old=True, **f):
    v = C[k]; old = v.get('note', '')
    for a, b in f.items():
        if b is None: v.pop(a, None)
        else: v[a] = b
    v['note'] = note + ((' Before: ' + old) if keep_old and old else '')

def add(k, note, **f):
    v = C[k]
    for a, b in f.items():
        if b is None: v.pop(a, None)
        else: v[a] = b
    v['note'] = (v.get('note', '') + ' ' + note).strip()

# --- from veyadata (the Frierdiker Rebbe's letters) ---
change('119638', f"{VYN}: 'נוסדת אגודת חסידי חב\"ד בארץ ישראל', Tammuz 5701 (certainty high; on 19 Tammuz 5701 the Frierdiker Rebbe asked R' Chaim Yosef Rosenblum to join its founding committee, Igros Kodesh of the Frierdiker Rebbe vol 17; by Kislev 5702 the committee reported Agudos in ten places). The Rebbe wrote to its executive (ועד הפועל של אגודת חסידי חב\"ד בארה\"ק) on 24 Sivan 5711 ({IK} vol 4, letter 1,064, {CL}1200780301). Medium: the founding month is from the letters; the Merkos list's 1950 is later.",
       year=1941, hebrewYear=5701, hebrewDate='תמוז תש"א', date='1941-07', how='stated', confidence='medium', source=VY)
change('117958', f"{VYN}: 'נוסדת ישיבת תומכי תמימים בלוד', Shevat 5709, founded by R' Zushe Wilimovsky (certainty medium); the first group of Anash from Paris sailed from Marseille 14-18 Shevat 5709. The Rebbe's letters address it as 'ישיבת עולי רוסיא בלוד' (opening of its buildings 18 Elul 5711, {IK} vol 4 letter 1,200, {CL}1200780437). Medium: Merkos's list has 1948 (5709 began in Sept 1948).",
       year=1949, hebrewYear=5709, hebrewDate='שבט תש"ט', date='1949-02', how='stated', confidence='medium', source=VY)
change('117831', f"{VYN}: 'נוסד סניף תומכי תמימים בברינואה, והתלמידים מפריז עוברים אליו', Elul 5707 (the yeshiva had opened in Paris in Iyar-Sivan 5707 and moved to the 'Petit Château' in Brunoy). Agrees with Merkos's list (1947), so high.",
       hebrewYear=5707, hebrewDate='אלול תש"ז', date='1947-08', confidence='high', source=VY)
for k in ('117846', '5607696'):
    change(k, f"{VYN}: on 15 Kislev 5707 (Dec 8 1946) the Frierdiker Rebbe announced the opening of the office for refugees in Paris ('הרבי הריי\"צ מודיע על פתיחת הלשכה לעזרת הפליטים בפריז', certainty high); he founded the 'לשכת עזרה לפליטים וסידורם' in 5706-5707. Medium: that the listing continues the Lishka of 1946 is from its name; Merkos's list has 1947.",
           year=1946, hebrewYear=5707, hebrewDate='ט"ו כסלו תש"ז', date='1946-12-08', how='stated', confidence='medium', source=VY)
add('117625', f"{VYN}: 'נוסדת ישיבת \"אחי תמימים\" בבוסטון', 'שלהי חורף תש\"ג – יום ד' ט\"ו שבט תש\"ד' (certainty medium); on 3 Adar 5704 the Frierdiker Rebbe wrote to those founding it (certainty high). Agrees with the directory's 1944, so high.",
    hebrewYear=5704, hebrewDate='ט"ו שבט תש"ד', date='1944-02-09', confidence='high')
change('117961', f"{VYN}: 'נוסדת ישיבת \"אחי תמימים\" בניו הייבן', Thursday Rosh Chodesh Tammuz 5704 (June 22 1944; certainty high, from the Frierdiker Rebbe's letters). The school's own name today is 'Yeshivas Achei Temimim Lubavitch – Southern Connecticut Hebrew Academy'. High: a source from the time; the directory's 1945 is a year later.",
       year=1944, hebrewYear=5704, hebrewDate='ר"ח תמוז תש"ד', date='1944-06-22', how='stated', confidence='high', source=VY)
add('117628', f"{VYN}: 'נוסדת ישיבת \"אחי תמימים\" בספרינגפילד', winter 5705 (certainty low). Agrees with 1945.",
    hebrewYear=5705, hebrewDate='חורף תש"ה', season='winter')
add('119653', f"{VYN}: 'נוסדת ישיבת \"אחי תמימים\" בפיטסבורג, הראשונה ברשת': R' Altein was sent on 17 Kislev 5702 and the decision to found the yeshiva was made on 28 Shevat 5702 (certainty high). Agrees with 1942, so high.",
    hebrewYear=5702, hebrewDate='כ"ח שבט תש"ב', date='1942-02-15', confidence='high')
add('117633', f"{VYN}: 'נוסדת ישיבת \"אחי תמימים\" בוורססטר', 12 Tammuz 5702 by the yeshivos' booklet ('according to the letters it was founded before 9 Tammuz'; certainty high); on 21 Elul 5702 R' Moshe Yitzchok Hecht was sent to run it.",
    hebrewYear=5702, hebrewDate='י"ב תמוז תש"ב', date='1942-06-27')
add('117808', f"{VYN}: the nine students from Shanghai reached Montreal on Friday 3 Cheshvan 5702 and founded Tomchei Tmimim there (its yeshivas table: arrival 2 Cheshvan, decision to found 16 Cheshvan).",
    hebrewDate='ג\' מרחשון תש"ב', date='1941-10-24')
add('1678406', f"{VYN}: founding meeting 9 Adar II 5700, opened on Shushan Purim 5700 (or 10 Adar II; the sources differ).",
    hebrewYear=5700, hebrewDate='ט\' אדר ב\' ת"ש', date='1940-03-19')
add('118192', f"{VYN}: Kehot was founded in 5702 (from the introduction to the Rebbe's Igros Kodesh vol 1), which ran from Sept 1941 to Sept 1942, so both 1941 and 1942 can be right.",
    hebrewYear=5702)
add('117670', f"{VYN} gives 'הרבי הריי\"צ מייסד את \"מרכז לעניני חינוך\"' in Tammuz 5701 (July 1941, certainty high), the summer the Rebbe reached New York; kept at 5702 from the sources above.")

# --- from the Rebbe's Igros Kodesh ---
change('118095', f"{IK}: on 24 Sivan 5711 the Rebbe wrote to the executive of Agudas Chasidei Chabad in Eretz Yisroel 'לדעתי באה העת לארגן מחלקה מיוחדת בין הצעירים מאנ\"ש' (vol 4 letter 1,064, {CL}1200780301), and on 9 Elul 5711 he answered the 'ועד צעירי אגודת חב\"ד' on the minutes of their meeting, 'אשר כבר עורכים תכנית לעבודה ממשית' (letter 1,184, {CL}1200780421). So it was organized in summer 5711. Agrees with Merkos's list (1951), so high.",
       hebrewYear=5711, hebrewDate='קיץ תשי"א (בין כ"ד סיון לט\' אלול)', season='summer', how='stated', confidence='high', source=CL + '1200780421')
change('117932', f"{IK} vol 8, letter 2,247 (5 Tishrei 5714, to Kfar Chabad's committee, on where to build the agricultural school and the vocational school), the editor's note: 'המוסד הוקם באמצע שנת תשי\"ד שלפנינו' (it was set up in the middle of 5714); it had been discussed through 5712-5713 (in Sivan 5712 a loan was offered for 'בנין בית ספר מקצועי בהכפר'). On 6 Shevat 5716 the Rebbe wrote to 'הנהלת בתי ספר למלאכה ע\"י ישיבת חב\"ד ליובאוויטש'. Medium: 'the middle of 5714' is about early 1954; Merkos's list has 1956 (the year of the attack on its students).",
       year=1954, hebrewYear=5714, hebrewDate='אמצע שנת תשי"ד', how='stated', confidence='medium', source=CL + '1200820003')
change('119331', f"{IK}: on 19 Sivan 5712 the Rebbe answered the teacher's letter 'ע\"ד עבודתה בבית רבקה אשר בכפר חב\"ד, ואשר ת\"ל עשתה פירות ומספר התלמידות הגיע ל-38' (vol 6 letter 1,645, {CL}1200800118); the same day he wrote to Kfar Chabad's committee 'שמחתי להודע, אשר בית הספר בית-רבקה בהכפר הולך ומתפתח', and on 1 Elul 5712 that it and the kindergarten 'הלכו והתפתחו במשך שנה העברה' ({CL}1200800294). The first mention found, so medium; it began by 5711-5712. Its continuity with today's school (ministry no. 440214) is from the name and place.",
       year=1952, hebrewYear=5712, hebrewDate='י"ט סיון תשי"ב', date='1952-06-12', how='first-mention', confidence='medium', source=CL + '1200800118')
add('117928', f"{IK}: on 18 Tishrei 5716 the Rebbe wrote to Kfar Chabad's committee about 'בית ספר לבנות הכפר שגמרו לימודן בבית רבקה' (a school for the village girls who finished Beis Rivkah) and funds for it (vol 12, {CL}1200860024); the elementary Beis Rivkah is in the Kfar by Sivan 5712 (listing 119331).")
change('117782', f"{IK}: the yeshiva Oholei Yosef Yitzchok moved from Shepparton to Melbourne: on 7 Kislev 5712 the Rebbe answered the committee 'המתעסק בסידור הישיבות בשפרטון ומלבורן' about the Melbourne meeting's decision to move it and blessed the dedication of its house set for 10 Kislev 5712 (vol 5 letter 1,280, {CL}1200790059); on 15 Shevat 5712 he asked for news of 'ישיבת אהל\"י במעלבורן ובפרט שזה חדשים הראשונים להוסדה' ({CL}1200790201). In Elul 5711 they had found a building for it. High: letters from the time; Merkos's list has 1952.",
       year=1951, hebrewYear=5712, hebrewDate='י\' כסלו תשי"ב', date='1951-12-09', how='stated', confidence='high', source=CL + '1200790059',
       earlier=[{'where': 'Shepparton, Victoria', 'from': None, 'until': 1951, 'source': CL + '1200770229', 'note': 'the yeshiva at Shepparton existed by 15 Sivan 5710 (the Rebbe: \'הבשורה הטובה מקיומה של הישיבה בשעפערטאן\')'}])
add('117956', f"{IK}: on 1 Chol HaMoed Sukkos 5707 (Oct 1946) the Rebbe sent a letter 'לועד הסניפי לבית רבקה' (for the refugees who came from Russia in summer 5706; vol 2 letter 253, {CL}1200760088), and on Rosh Chodesh Adar 5707 he wrote 'לועד בית הספר לנערות \"בית רבקה\" בפאריז' that by the Frierdiker Rebbe's order it had been registered in Merkos's network of schools (letter 266, {CL}1200760101). With Merkos's 1946, high.",
    confidence='high', earlier=[{'where': 'Paris', 'from': 1946, 'until': None, 'source': CL + '1200760101'}])
add('119334', f"{IK}: on 27 Adar II 5719 the Rebbe wrote to 'הנהלת ישיבת קרית גת מסונפת לישיבת תו\"ת דלוד' (vol 18, {CL}1200920285); later 'ישיבת קישינוב קרית גת', its building going up in 5721-5722. A letter from the time, so high.",
    confidence='high')
change('119332', f"{IK}: in Elul 5732 (ימי הסליחות) the Rebbe wrote to 'תלמידי ישיבות תומכי תמימים אשר בנחלת הר חב\"ד' (vol 27, {CL}1200710489). The first mention found, so medium; Merkos's list has 1973.",
       year=1972, hebrewYear=5732, hebrewDate='ימי הסליחות תשל"ב', date='1972-09', how='first-mention', confidence='medium', source=CL + '1200710489')
add('440645', f"{IK}: on Chanukah 5733 (Dec 1972) the Rebbe wrote to 'חברי ועד נחלת הר חב\"ד' ({CL}1200720065); Nachalat Har Chabad itself was settled from 5729.")
add('119207', f"{IK}: on 26 Shevat 5733 the Rebbe wrote 'אל תלמידות בית ספר חב\"ד בנחלת הר חב\"ד' ({CL}1200720127); whether that girls' school is this listing is not checked.")
add('119511', f"{IK}: on 18 Elul 5733 the Rebbe wrote to its members 'בנועם נתקבלה הידיעה על דבר יסוד הכולל בעיה\"ק צפת והתחלת הלימודים בו' ({CL}1200720352).")
add('119338', f"{IK}: telegram for the cornerstone of 'ישיבת מגדל העמק' sent with a letter of 13 Menachem Av 5735 (vol 30, https://hebrewbooks.org/58801); in 5737 students were sent from Tomchei Tmimim Kfar Chabad to strengthen it.")
add('119048', f"{IK}: the cornerstone of Kfar Chabad's big shul ('בית הכנסת הגדול \"בית מנחם\"') was laid at Yud Shevat 5731; the Rebbe's message of 8 Shevat 5731 to the Kfar's committee (vol 27, {CL}1200710078).")
add('119322', f"{IK}: on 25 Tishrei 5732 the Rebbe wrote to 'הנהלת מוסדות החינוך ת\"ת, בית חנה, גני חנה וכו', אשר בירושלים' ({CL}1200710250), and on 17 Sivan 5733 to the graduates at 'סיום המחזור הראשון בית חנה – חב\"ד בירושלים' ({CL}1200720251). So a Beis Chana in Jerusalem existed by 1971; whether its first class (1973) was this high school's is not checked.")
add('117800', f"{IK}: letters of 5703-5704 speak of founding a 'בית רבקה' in Montreal (14 Shevat 5704: 'קבלנו מכתב מהר' יוסף שי' ראדאל והר' מ\"א גרליצקי בענין \"בית רבקה\" במאנטרעאל', vol 1, {CL}1200750132); its continuity with the 1956 school is not known, so not used.")

json.dump(D, open(P, 'w'), indent=1, ensure_ascii=False); open(P, 'a').write('\n')
print('ok')
