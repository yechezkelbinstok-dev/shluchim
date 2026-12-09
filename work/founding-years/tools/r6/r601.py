# Batch r6-01 (Dec 9): start years (opening or arrival reports, the center's own statements, counted-back
# anniversaries) for undated listings outside Israel, the US and Canada. Each quote checked on its page.
# No directory lines or "there by" first mentions.
# python3 -I work/founding-years/tools/r6/r601.py > work/founding-years/batches/r6-01.json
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
put('6518150', 2024, 'news', 'high',
    'https://crownheights.info/chabad-news/888680/with-chabads-arrival-andorra-gets-its-first-rabbi/',
    "CrownHeights.info, 2 Dec 2024, from Chabad.org ('With Chabad's Arrival, Andorra Gets Its First Rabbi'): 'Rabbi "
    "Kuty Kalmenson, his wife Rochel, and their five children arrive to establish the nation's first permanent "
    "rabbinic presence, establishing Chabad-Lubavitch of Andorra'; Rabbi Kalmenson 'moved to Andorra with his family "
    "in November'. Its chabad.org listing went up Oct 1 2024, the same year.")
put('4923271', 2019, 'news', 'high', 'https://collive.com/new-shluchim-to-pai-thailand/',
    "COLlive, 3 Oct 2019 ('New Shluchim to Pai, Thailand'): 'Rabbi Mendy and Chani Zayants are the new Chabad "
    "Shluchim to Pai ... The couple arrived there a few days before Rosh Hashana 5780 to establish a new and permanent "
    "Chabad Center in the city' (chabad.org lists the director as Rabbi Menachem Mendel Zajac, the same name in "
    "Polish spelling). Its chabad.org listing went up Nov 11 2020.")
put('579606', 2007, 'news', 'high',
    'https://crownheights.info/shlichus/13660/stavropol-community-welcomes-first-torah-in-100-years/',
    "CrownHeights.info, 24 Sep 2008: 'Rabbi Zvi and Chayale Hershcovich; Chabad emissaries who arrived in Stavropol "
    "last November' (Nov 2007); CrownHeights.info, 21 Aug 2007 ('New Shluchim to Stavropol, Russia'): they 'will IYH "
    "be going on Shlichus to Stavropol, Russia, after Tishrei, where they will establish a new Chabad House'. Its "
    "chabad.org listing went up Oct 18 2007, the same year. The current director (Freedman) came later.")
put('1324248', 2010, 'anniversary', 'medium', 'https://col.org.il/news/118872',
    "COL, 11 Jun 2019 ('בית חב\"ד סאני-ביץ' בולגריה נפתח בפעם ה-10'): 'זו השנה העשירית שבה נפתח בחודשי הקיץ החמים "
    "שעריו של בית חב\"ד בעיירת הנופש סאני ביץ'' (the tenth summer it opened, so the first was summer 2010). A seasonal "
    "house. Its chabad.org listing went up Oct 27 2010, the same year.")
put('7058361', 2024, 'news', 'medium', 'https://anash.org/new-chabad-yeshiva-building-inaugurated-in-berlin/',
    "Anash.org, 2 Mar 2025 ('New Chabad Yeshiva Building Inaugurated in Berlin', Yeshivas Chabad-Lubavitch Berlin, "
    "Menahel Ruchni Rabbi Yechiel Weber): 'Established last year, the Berlin Yeshiva is accepting enrollment for the "
    "upcoming 5786 academic year'. 'Last year' counted back from 2025; medium because, written in Adar 5785, it could "
    "mean the Hebrew year 5784 (from Sept 2023). Its chabad.org listing went up Oct 27 2025.")
put('358634', 2006, 'stated', 'high', 'https://chabadshenzhen.com/about-chabad-shenzhen/',
    "Its own site, 'About Chabad of Shenzhen' (read Dec 9): 'In 2006, Rabbi Shalom and Henny Chazan were invited by "
    "Rabbi Mordechai Avtzon of Chabad Hong Kong to establish Chabad of Shenzhen'; 'Shluchim of the Lubavitcher Rebbe "
    "in Shenzhen since 2006'. Its chabad.org listing went up Feb 12 2006, the same year.")
put('1684327', 1984, 'stated', 'medium', 'http://www.shamir.info/about.htm',
    "SHAMIR's own site, 'About Us' (read Dec 9): 'In spite of communism, the SHAMIR Jewish Community Center in Moscow "
    "has operated openly since 1984'; 'In Russia, SHAMIR activist, Rabbi Berel Tsisin, has directed our Moscow "
    "community center since 1984'. Medium: 'openly since' (it says SHAMIR also ran secret prayer and study groups "
    "inside Russia before that). Its chabad.org listing went up Nov 20 2011.")
put('extra-hungary-budapest-nagyfuvaros', 2010, 'stated', 'high',
    'https://zsido.com/szaz-esztendos-a-nagy-fuvaros-utcai-zsinagoga/',
    "EMIH (Chabad of Hungary)'s own site zsido.com, 22 Sep 2022 ('Száz esztendős a Nagy Fuvaros utcai zsinagóga!'): "
    "the synagogue was dedicated in 1922; 'Jelentős változást hozott a közösség életében a 2010-es esztendő, amikor a "
    "közel harminc éves Glitzenstein Sámuel, az EMIH-Magyar Zsidó Szövetség rabbija vette át a neológ rabbiktól a "
    "vallási vezetést' (in 2010 EMIH's Rabbi Shmuel Glitzenstein took over its religious leadership from the Neolog "
    "rabbis). So it became Chabad's in 2010.")
put('extra-fr-le-cannet', 2014, 'news', 'medium',
    'https://www.lubavitch.com/despite-emigration-a-jewish-center-opens-in-france/',
    "Lubavitch.com, 2 May 2018 ('Despite Emigration, A Jewish Center Opens in France'): 'In 2014 the Matusofs "
    "appointed Rabbi Levi Gourevitch and his wife Mouchka to begin running activities for Le Cannet's growing Jewish "
    "community'; the Chabad house and synagogue was inaugurated April 22 2018. COL, 29 Apr 2018 (col.org.il/news/110839) "
    "says it was 'three years ago' (about 2015), so medium.")
json.dump(out, open('/dev/stdout', 'w'), ensure_ascii=False, indent=1)
