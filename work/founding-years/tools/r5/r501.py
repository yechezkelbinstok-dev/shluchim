# Batch r5-01 (Dec 9): years from the round-5 news sweep (COLlive, CrownHeights.info, ChabadInfo, Anash.org: the
# director's surname with the city, every undated listing outside the US and Canada), each quote checked on its page.
# python3 -I work/founding-years/tools/r5/r501.py > work/founding-years/batches/r5-01.json
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
def was(e):
    c = e.get('confidence'); y = e.get('year')
    if y: return f"{c.upper()} {y}"
    return {'by2004': 'no year (by 2004)', 'fallback': 'no year (fallback, the listing date kept)'}.get(c, f'no year ({c})')
def put(i, year, how, confidence, source, lead):
    e = copy.deepcopy(fy[i]); w = was(e)
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=source)
    e['note'] = (lead.strip() + f" Before: {w}. " + (e.get('note') or '')).strip()
    out[i] = e
put('118498', 2001, 'anniversary', 'medium', 'https://chabadinfo.com/news/germany-shliach-in-dusseldorf-attacked/',
    "ChabadInfo, 19 June 2019 (from the German news agency dpa), on Rabbi Chaim Barkahn, the director: 'Barkahn said it "
    "was his first such experience in a city in which he has lived and served the Jewish community for 18 years' (the "
    "same words in COLlive, 18 June 2019, collive.com/germany-2-jews-with-kippahs-targeted-in-separate-cities). 2019 "
    "less 18: about 2001. COLlive, 2013 (collive.com/new-shluchim-to-dusseldorf): 'served until today by Shluchim Rabbi "
    "Chaim and Dvora Barkahn, co-directors of the Rohr Chabad Lubavitch Center in Dusseldorf'. Counted back, so medium.")
put('118147', 1983, 'news', 'medium', 'https://collive.com/chabad-rabbi-wishes-whatsapp-was-down-for-longer/',
    "COLlive, 10 Oct 2021: 'Rabbi Chaim Shlomo Diskin, has been serving as the Head Shliach of the northern Israeli city "
    "of Kiryat Ata since 1983'. JEM's My Encounter (2015, collive.com/sand-from-the-holy-land): 'has served as Chabad "
    "emissary in Israel since 1983'. Chabad.org, Sep 2012 (crownheights.info/shlichus/47140): 'was sent to the Haifa "
    "suburb of Kiryat Ata by the Rebbe ... 30 years ago' (about 1982). Diskin is this listing's director; one news "
    "statement, years later, so medium.")
put('896685', 2008, 'news', 'high', 'https://collive.com/cambridge-ends-first-year/',
    "Lubavitch UK (Daniel Lowe) in COLlive, 29 June 2009, 'Cambridge Ends First Year': 'Cambridge Hebrew School "
    "celebrated the completion of its first academic year this week ... The school opened its doors in September 2008 "
    "and is jointly run by Chabad of Cambridge and Cambridge Traditional Jewish Community', principal Rochel Leigh. "
    "A report of the time on the school itself: high.")
put('2659350', 2009, 'first-mention', 'medium', 'https://collive.com/menorah-at-kristalnacht-site/',
    "First mention: 2009, the earliest dated mention found (the start may be earlier; to research). COLlive, 22 Dec "
    "2009: 'For the first time, Chanukah was celebrated in the center of the city of Krefeld, Germany ... The Menorah "
    "was lit by Rabbi Yitzchak Mendel Wagner' (this listing's director). Chabad.org, May 2011 (crownheights.info/"
    "shlichus/34274): 'the first and only rabbi in the German city of Krefeld since World War II', a Mayanot student "
    "whom the community's board asked to take the post; no year given for that (lubavitch.com, Fall 2020, none either).")
put('3409050', 2016, 'news', 'high', 'https://collive.com/island-says-bonjour-to-shluchim/',
    "Chabad.org (Shmuel Loebenstein) in COLlive, 5 Oct 2016, 'Island Says Bonjour to Shluchim': 'Rabbi Levi and Mushky "
    "Pinson opened the first permanent Chabad center in Corsica'. CrownHeights.info (Chabad.org), Aug 2026: 'Rabbi Levi "
    "and Mushky Pinson, who've directed Chabad of Corsica from the capital city of Ajaccio since 2016'. A report of "
    "the time: high.")
put('4061396', 2008, 'news', 'high', 'https://crownheights.info/shlichus/9943/serious-learning-in-jerusalem/',
    "CrownHeights.info, 7 Jan 2008, 'Serious Learning in Jerusalem': 'The Mayanot Institute of Jewish Studies ... "
    "celebrated its 11th anniversary this week with the inauguration of its first full-time class of 25 young women "
    "from around the world', in 'Mayanot's new women's campus in the trendy central neighborhood of Katamon', "
    "women's division co-director Rivkah Gestetner (this listing's director). A report of the time: high.")
put('3369127', 2017, 'news', 'medium', 'https://crownheights.info/chabad-news/837050/worshippers-in-north-tel-aviv-not-deterred-by-yom-kippur-protest/',
    "Chabad.org in CrownHeights.info, 27 Sep 2023 (the Yom Kippur prayers at Dizengoff/Kikar Hamedina): 'Esther "
    "Piekarski and her husband, Rabbi Yosef Yitzchak Piekarski, have directed Chabad of North Tel Aviv since 1980. In "
    "2017 they were joined by their son, Rabbi Shneur Piekarski, and his wife, Leah' (Shneur Piekarski is this "
    "listing's director; its chabad.org listing went up Oct 27 2017). A later report, so medium.")
json.dump(out, open('/dev/stdout', 'w'), ensure_ascii=False, indent=1)
