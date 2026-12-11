# The Oholei Yosef Yitzchak network in Morocco, place by place, from Rabbi Shlomo Matusof's budget notebook as printed in
# "תולדות חב"ד במרוקו" (Rabbi Shneur Zalman Berger, Cheshvan 5777; Chabadpedia calls it "חב"ד במרוקו"), chapter 57,
# pp. 372-375. Read Dec 11 from the owner's copy (Otzar HaChochma, book 646616); the lists were read from the page images.
# The notebook starts in Iyar 5711 and adds towns and villages month by month; it leaves out the cities that had
# shluchim of their own (Casablanca, Meknes and others), whose budgets were kept apart. Owner (Dec 11): "Anything you
# have, though, please add, even if it closed."
BOOK = "תולדות חב\"ד במרוקו (Rabbi Shneur Zalman Berger, 5777)"
QUOTE = ("The book, p. 372: 'מנהל המוסדות הרב שלמה מטוסוב תיעד במחברת מיוחדת את התקציב השוטף עבור המוסדות שהוקמו בכל רחבי "
         "מרוקו. המחברת מתעדת את שנות ההקמה והפריחה - תשי\"א-תשי\"ד ומתחילה מחודש אייר תשי\"א, כאשר בכל חודש מתווספים עוד "
         "ועוד עיירות וכפרים לרשימה. ברשימה לא מוזכרות הערים בהן היו שלוחים קבועים'.")
LISTS = {
    'A': ('1951', "in the notebook's first list, Iyar 5711 to Cheshvan 5712 (May-Nov 1951), p. 372"),
    'B': ('1952', "first in the list for Kislev to Tammuz 5712 (Dec 1951-Jul 1952), p. 374"),
    'C': ('1952', "first in the list for Shevat to Tammuz 5712 (Feb-Jul 1952), p. 374"),
    'D': ('1952', "first in the list for Menachem Av 5712 to the end of January 1953, p. 375 (the list of 69)"),
}
# (key, Hebrew as printed (variants joined by ' / '), English where it is clear, first list, number in the list of 69,
#  lat, lon)
PLACES = [
    ('missour', 'מיסור', 'Missour', 'A', 60, 32.860, -3.987),
    ('ksari', 'קסארי', '', 'A', 61, None, None),
    ('erfoud', 'ערפוד / ארפוד', 'Erfoud', 'A', 55, 31.433, -4.233),
    ('settat', 'סעטאט', 'Settat', 'A', 1, 33.001, -7.616),
    ('oued-zem', 'אדזעם / אד זעם', 'Oued Zem', 'A', 2, 32.863, -6.574),
    ('taourirt', 'תאורירת', 'Taourirt', 'A', 67, None, None),
    ('tadla', 'תאדלא', 'Tadla (Kasba Tadla)', 'A', 3, 32.598, -6.265),
    ('tamza', 'תמזא', '', 'A', None, None, None),
    ('ksar-es-souk', 'קסערסוק / קסאר סוק', 'Ksar es-Souk (today Errachidia)', 'A', 56, 31.931, -4.424),
    ('aslin', 'אסלין', '', 'A', 18, None, None),
    ('agouim', 'אגויים', 'Agouim', 'A', 17, None, None),
    ('briza', 'בריזה', '', 'A', 7, None, None),
    ('sde-chaim', 'שדה חיים', '', 'A', None, None, None),
    ('tahasint', 'תאחאסינת אורזאזאת / תאבאסינת אורזאזאת', '(Ouarzazate)', 'B', 21, None, None),
    ('talmasla', 'תלמסל-אורזאזאת / תלמסלא', '(Ouarzazate)', 'B', 23, None, None),
    ('aslim-agdz', 'אסלים אגדז', '(Agdz)', 'B', 25, None, None),
    ('tamnougalt', 'תאמנוגאלת-אגדז / תאמנוגאלת', 'Tamnougalt (Agdz)', 'B', 26, None, None),
    ('lksaba', 'לכסבא-תינזולין / ליכסבא', 'Lksaba (Tinzouline)', 'B', 28, None, None),
    ('rbat-tinzouline', 'רבאט-תינזולין / רבאט תינזולין', 'Rbat (Tinzouline), not the city of Rabat', 'B', 27, None, None),
    ('timsla', 'תימסלא', '', 'B', 30, None, None),
    ('aklouf', 'אכללוף / אכלוף', '', 'B', 29, None, None),
    ('arwaiat-zagora', 'ערואיאית-זאגורא', '(Zagora)', 'B', None, None, None),
    ('mhamid', 'למחמיד-לגזלאן / למחמיד', "M'Hamid El Ghizlane", 'B', 35, 29.826, -5.722),
    ('beni-hayoun', 'בני חיון / בני חיון תאגונית', '', 'B', 34, None, None),
    ('tikirt', 'תיכרת', 'Tikirt', 'B', 20, None, None),
    ('taourirt-ouarzazate', 'תאורירת-אורזאזאת / תאורירת', 'Taourirt (Ouarzazate)', 'B', 22, None, None),
    ('min-dlimibi', 'מין דלימיבי', '', 'B', None, None, None),
    ('boulemane', 'בולאמן / בולמאן', 'Boulemane', 'B', 59, 33.362, -4.730),
    ('sefrou', "צ'פרו / ציפרו", 'Sefrou', 'B', 69, 33.831, -4.837),
    ('marrakech', 'מאראקעש / מאראקש', 'Marrakech', 'B', 6, 31.629, -7.981),
    ('ait-boudlal', 'איית בודלאל אורזאזאל / איית בודלאל', 'Ait Boudlal (Ouarzazate)', 'B', 24, None, None),
    ('ouled-bouamir', 'אולאד בועאמיר / אולאד בו עאמיר', 'Ouled Bouamir', 'B', 37, None, None),
    ('lahara', 'לאארא / לחארא', '', 'B', 38, None, None),
    ('imiguern', 'אמכסוד-ימיגראן / אכסוד ימיגראן', '(Imiguern)', 'B', 39, None, None),
    ('tondout', 'תתנדות / תונדות', '', 'B', 40, None, None),
    ('ait-zagar', 'איית זאגאר / איית זאגאר ימיגזא', '', 'B', 41, None, None),
    ('targa', 'תארקא / תארגא', '', 'B', 42, None, None),
    ('ksaat', 'קסאאת / גססאת', '', 'C', 43, None, None),
    ('tilit-dades', 'תיילית דאדש', '(Dades valley)', 'C', 44, None, None),
    ('ait-ouzzine', 'איית ווזזין / אייתי וזזין', '', 'C', 45, None, None),
    ('ibergouchen', 'יברגושין', '', 'C', 46, None, None),
    ('tinghir', 'תינגיר', 'Tinghir', 'C', 47, 31.515, -5.533),
    ('imaounin', 'מאונין תלבאת / ימאונין תלבאת', '', 'C', 11, None, None),
    ('igil-lbayan', 'יגיל לבייאן', '', 'C', 12, None, None),
    ('younin', 'יוניק / יונין', '', 'C', 13, None, None),
    ('tabougimt', 'תאבוגיאת / תאבוגימת', '', 'C', 14, None, None),
    ('igraysh', 'יגרייש', '', 'C', 15, None, None),
    ('kelaa-mgouna', 'אלקלעא די מגונא / אל קלעא די מגונא', "El Kelaa M'Gouna", 'C', 49, 31.240, -6.128),
    ('asfalou-tinghir', 'אספאלם טינגיר / אספאלו תינגיר', '(Tinghir)', 'C', 48, None, None),
    ('tizi-telouet', 'תיזרי תליואת', '', 'C', None, None, None),
    ('mansouria-zagora', 'מנצורייא זאגורא / מנצוריא', 'Mansouria (Zagora)', 'C', 32, None, None),
    ('astour-zagora', 'אסתור זאגורא / אסתור', '(Zagora)', 'C', 33, None, None),
    ('outat', 'אוטאט', 'Outat El Haj', 'C', 62, 33.345, -3.705),
    ('petitjean', 'פטיזשאן', 'Petitjean (today Sidi Kacem)', 'C', None, 34.226, -5.708),
    ('tizgin', 'תיזגין', '', 'C', 8, None, None),
    ('rissani', 'ריסאני', 'Rissani', 'C', 52, 31.282, -4.264),
    ('sifa', 'סיפא', '', 'C', 53, None, None),
    ('tinjdad', 'תינזאד / תינזראד', 'Tinjdad', 'C', 50, 31.513, -5.026),
    ('goulmima', 'גולמימא', 'Goulmima', 'C', 51, 31.694, -4.958),
    ('jorf', 'זרף / זשארף', 'Jorf', 'C', 54, 31.493, -4.403),
    ('zerktan', 'זארקטאן', '', 'C', None, None, None),
    ('rich', 'ריש', 'Rich', 'C', 57, 32.264, -4.503),
    ('tagmout', 'תאגמית / תאגמות', '', 'C', 10, None, None),
    ('el-aioun', 'לעיון', 'El Aioun', 'C', 66, 34.585, -2.505),
    ('berguent', 'ברגנת', 'Berguent (today Ain Bni Mathar)', 'C', 63, 34.009, -2.025),
    ('berfan', 'ברפאן', '', 'C', None, None, None),
    ('achkir', 'אחכיר', '', 'C', None, None, None),
    ('taza', 'תאזא', 'Taza', 'C', 68, 34.210, -4.010),
    ('tanant', 'תאנאנת', 'Tanant', 'D', 4, None, None),
    ('ait-rba', 'איית רבע', '', 'D', 9, None, None),
    ('tizgi', 'תיזגי', '', 'D', 16, None, None),
    ('imini', 'ימיני', 'Imini', 'D', 19, None, None),
    ('arimimt-zagora', 'ערימימת זאגורא', '(Zagora)', 'D', 31, None, None),
    ('ouled-yaakoub-skoura', 'אולאד יעקוב סקורא', 'Ouled Yaakoub (Skoura)', 'D', 36, 31.061, -6.555),
    ('kerrando', 'קראנדו', 'Kerrando', 'D', 64, None, None),
    ('martimprey', 'מארטאמפרי דו קיס', 'Martimprey-du-Kiss (today Ahfir)', 'D', 65, 34.952, -2.101),
]
# also in the lists, kept on their own records: Zaouia Sidi Rahal (first list; no. 5 of 69) on mor-sidi-rahal, Midelt
# (first list; no. 58 of 69) on mor-midelt. 'לעמרם אזולאי' in the Shevat list is a payee (the inspector Amram Azoulay),
# not a place. No. 64's line also has 'ברקאן' (Berkane) circled.
NOTES = {
    'ksar-es-souk': "Rabbi Makhlouf Crispin, Erfoud's director from Sivan 5713, also ran small schools in the villages "
                    "around it: 'מידלת, תינזדאד, ריס, קצר סוק, זורף וריסאני' (the book, p. 86).",
    'erfoud': "Rabbi Makhlouf Crispin came to run Erfoud's Talmud Torah in Sivan 5713 and later headed the network in the "
              "Tafilalt; in Kislev 5715 it had 202 boys and 121 girls (the book, pp. 79-80); teachers still listed in 1962-63 "
              "(p. 410).",
    'sefrou': "Its Beis Rivkah, opened at the end of Kislev 5712, was the network's first school for girls (the book, p. 72); "
              "teachers still listed in 1962-63 (p. 410).",
    'marrakech': "Run at first through Rabbi Raphael Ben Shimol; a permanent shliach, Rabbi Mordechai Blinov, came at the "
                 "start of 5721 and opened a yeshiva (the book, p. 87); teachers still listed in 1962-63 (p. 410).",
    'tinjdad': "Also among Erfoud's village schools under Rabbi Crispin (the book, p. 86).",
    'jorf': "Also among Erfoud's village schools under Rabbi Crispin (the book, p. 86).",
    'rissani': "Also among Erfoud's village schools under Rabbi Crispin (the book, p. 86).",
    'rich': "Also among Erfoud's village schools under Rabbi Crispin (the book, p. 86).",
}


from morocco_geo import GEO


def notebook_records():
    out = []
    for key, he, en, lst, n69, lat, lon in PLACES:
        frm, how = LISTS[lst]
        name = (he.split(' / ')[0] + (' ' + en if en.startswith('(') else '')) if (not en or en.startswith('(')) else en
        place = {k: v for k, v in dict(name=name, name_he=he, lat=lat, lon=lon).items() if v is not None}
        if lat is None and key in GEO:
            glat, glon, approx, gnote = GEO[key]
            place.update(lat=glat, lon=glon, geo=gnote)
            if approx:
                place['approx'] = True
        where = f"no. {n69} of the list of 69" if n69 else "not in the list of 69 (Av 5712 to Jan 1953)"
        r = dict(id='mor-nb-' + key, kind='institution',
                 title=f"Oholei Yosef Yitzchak Lubavitch school in {name}, one of the network's towns and villages "
                       f"(closed; when, from the Joint's files, is in endHow)",
                 who=[], sentBy='', place=place, **{'from': frm}, end=None,
                 sources=[BOOK + ', ch. 57, pp. 372-375 (Rabbi Matusof\'s notebook)'], quote=QUOTE, via='our research',
                 sentByRecord='mor-network', listings=['117865'], fromNote=f"{how}; {where}")
        if key in NOTES:
            r['ourNote'] = NOTES[key]
        out.append(r)
    return out


def last_list(key):
    """The last date a notebook village is documented open: the end of the list of 69 (January 1953) if it is in it,
    else the end of the list it first appears in."""
    for k, he, en, lst, n69, lat, lon in PLACES:
        if k == key:
            return '1953-01' if n69 else {'A': '1951-11', 'B': '1952-07', 'C': '1952-07', 'D': '1953-01'}[lst]
    raise KeyError(key)
