# Batch r6-02 (Dec 9): start years for undated listings outside Israel, the US and Canada (France first), from
# opening reports, the center's own statements and counted-back anniversaries. Each quote checked on its page.
# No directory lines, "there by" first mentions or listing dates.
# python3 -I work/founding-years/tools/r6/r602.py > work/founding-years/batches/r6-02.json
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
def put(i, year, how, confidence, src, note, heb=None):
    e = copy.deepcopy(fy[i])
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    e['note'] = (note + " Before: no year (" + (fy[i].get('confidence') or '') + "). " + (fy[i].get('note') or '')).strip()
    if heb: e['hebrewYear'] = heb
    out[i] = e
put('extra-fr-le-bourget', 2019, 'news', 'high',
    'https://www.lubavitch.com/photo_gallery/new-center-le-bourget-france-rabbi-shalom-and-chana-sara-zana/',
    "Lubavitch.com, 17 Apr 2019, photo gallery 'New Center: Le Bourget, France - Rabbi Shalom and Chana Sara Zana': "
    "'New center opens in Le Bourget, France! Welcome, Rabbi Shalom and Chana Sara Zana!' Not on chabad.org, so no "
    "listing date.")
put('118268', 2000, 'news', 'medium',
    'https://hassidout.org/21-hechvan-5761-19-novembre-2000-inauguration-du-complexe-scolaire-beth-haya-mouchka/',
    "Hassidout.org, 5 Nov 2023, looking back ('21 Hechvan 5761 - 19 novembre 2000 : inauguration du complexe scolaire "
    "Beth Haya Mouchka'): 'Ce jour-là était inauguré le nouveau complexe Beth Haya Mouchka dans le 19ème "
    "arrondissement' (49-51 rue Petit); the complex includes 'une synagogue'; students 'depuis son ouverture en "
    "septembre 2000'. Medium: a later look-back, and the synagogue opened as part of the school complex (opened Sept "
    "2000, inaugurated Nov 2000). Its chabad.org listing went up July 22 2004, later.")
put('extra-fr-arcueil', 2013, 'anniversary', 'medium', 'https://www.charidy.com/habadarcueil/AMMM',
    "Its own Charidy campaign (Beth Loubavitch Arcueil, ended 27 Dec 2023): 'Sans relâche, le Beth Loubavitch Arcueil "
    "se montre présent depuis 10 ans pour faire briller l'identité juive à Arcueil' (10 years back from 2023: 2013). "
    "Its next campaign (charidy.com/ARCUEIL25/cw, end of 2025, ended 1 Jan 2026): 'Depuis 11 ans, le Beth Habad "
    "Arcueil est bien plus qu'un lieu de prière' (back from 2025: 2014). So 2013-14; medium (counted back). The 2023 "
    "page's '1 AN DU BETH HABAD A ARCUEIL' is about its building and first synagogue in the town, not the start. "
    "Not on chabad.org, so no listing date.")
put('118466', 1999, 'anniversary', 'medium', 'https://www.charidy.com/paris18',
    "Its own Charidy campaign ('Beth Loubavitch Paris 18e - Rabbi Shmouel Touboul', part of Beth Loubavitch's Giving "
    "Day, ended 28 Sep 2017): 'le Beth Loubavitch du 18e fête ses 18 ans cette année' (18 years back from 2017: "
    "1999). Medium (counted back). Its chabad.org listing went up July 22 2004, later.")
put('extra-fr-paris-12e-ouest', 2014, 'anniversary', 'medium', 'https://www.charidy.com/paris12ouest',
    "Its own Charidy campaign ('Ensemble, construisons l'avenir ! - Rav Israel et Haya Nisenbaum', Paris 12 ouest, "
    "part of Beth Loubavitch's Giving Day of 20-21 Nov 2018, charidy.com/bl2018): 'Le Beth 'Habad Paris 12ème Ouest, "
    "c'est, depuis 4 ans, une présence constante auprès de vous dans le quartier Gare de Lyon, Aligre, Bastille' (4 "
    "years back from 2018: 2014). Medium (counted back). Not on chabad.org, so no listing date.")
put('2435282', 2012, 'stated', 'high', 'https://www.charidy.com/cmp/etudiants',
    "Its own Charidy campaign ('Beth Loubavitch Etudiants - Une Deuxième Maison', Beth Loubavitch des étudiants / "
    "Chabad on Campus, with Rabbi Arnauve's picture; Tishrei 5778, ended 28 Sep 2017): 'Ouverture du centre dans le "
    "5ème arrondissement en décembre 2012 (19 Kislev 5773)'; 'Depuis 2012, le Beth Loubavitch étudiant est au service "
    "de tous les étudiants' (it also says Beth Loubavitch has served Jewish students in France for 50 years, before "
    "this center). Its chabad.org listing went up Jan 19 2014, later.")
put('extra-brazil-sao-paulo-brooklin', 2000, 'stated', 'medium',
    'https://chabadpedia.co.il/wiki/%D7%99%D7%A2%D7%A7%D7%91_%D7%92%D7%A8%D7%A0%D7%A9%D7%98%D7%98',
    "Chabadpedia (the Chabad wiki encyclopedia), the article on Rabbi Yaakov Gerenstadt (read Dec 9): 'בשנת תש\"ס "
    "עבר לפעול בשכונת ברוקלין בעיר, ותוך זמן קצר ייסד במקום בית כנסת ומרכז קהילתי משגשג' (in 5760 he moved to "
    "work in the Brooklin neighbourhood of the city and soon founded a synagogue and community center there). 5760 = "
    "Sept 1999 - Sept 2000; medium (one secondary source). It also cites Beis Moshiach 309 (5761), 'Bringing the "
    "light from Brooklyn to Brooklin'. Not on chabad.org, so no listing date.", heb=5760)
print(json.dumps(out, ensure_ascii=False, indent=1))
