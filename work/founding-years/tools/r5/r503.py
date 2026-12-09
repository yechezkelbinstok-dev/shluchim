# Batch r5-03 (Dec 9): more years from archived websites (Internet Archive, raw 'id_' copies read through Firecrawl)
# for listings that are not on chabad.org (so no listing date): later copies of Beth Loubavitch's delegate list
# (21 Nov 2019, 10 Aug 2022), the oldest copy of Beit Chabad Brooklin's own site (2008), Chabad Bulgaria's Bansko page
# (2020), and Chabad Italia's report of the Chai Center Milano's opening (2026). Each quote checked on its page.
# python3 -I work/founding-years/tools/r5/r503.py > work/founding-years/batches/r5-03.json
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
OWN = ("Owner, Dec 9: a directory listing is a snapshot in time, so the center was there by then ('change that ... "
       "If anything later on you should research it'). ")
out = {}
def put(i, year, how, confidence, src, lead, first=True):
    e = copy.deepcopy(fy[i])
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    head = (f"First mention: {year}, the earliest dated mention found (the start may be earlier; to research). " + OWN) if first else ''
    e['note'] = (head + lead + " Before: no year (open). " + (e.get('note') or '')).strip()
    out[i] = e
DL = 'https://web.archive.org/web/{}id_/https://www.loubavitch.fr/etude/delegues?start={}'
L19 = "Beth Loubavitch's list of its delegates (loubavitch.fr), the Internet Archive's copy of 21 Nov 2019: "
L22 = "Beth Loubavitch's list of its delegates (loubavitch.fr), the Internet Archive's copy of 10 Aug 2022: "
put('extra-fr-colombes', 2019, 'first-mention', 'medium', DL.format('20191121223449', 80),
    L19 + "'Oiknine Menahem Mendel', 'Délégué du Beth Loubavitch Colombes', '92700 Colombes' (profile 1140). Not in "
    "the list's July-Aug 2018 copies.")
put('extra-fr-paris-19e-nord', 2019, 'first-mention', 'medium', DL.format('20191121223848', 20),
    L19 + "'Israel Ouaki', 'Délégué du Beth Loubavitch 19ème Nord', 'Porte de Pantin, Paris' (profile 1144). Not in "
    "the list's July-Aug 2018 copies.")
put('extra-fr-paris-16e-sud', 2022, 'first-mention', 'medium', DL.format('20220810120034', 20),
    L22 + "'Berel Keselman', 'Délégué du Beth Loubavitch Paris 16ème - sud', 'Rue du Ranelagh, Paris' (profile "
    "1149). Not in the Nov 2019 copy; no copy between them was read yet (2020-21 copies exist; to check).")
put('extra-fr-paris-17e-courcelles', 2022, 'first-mention', 'medium', DL.format('20220810120034', 20),
    L22 + "'Mendi Habib', 'Délégué du Beth Loubavitch Paris 17ème - Courcelles', '39 Rue de Chazelles, Paris' "
    "(profile 1148). Not in the Nov 2019 copy; no copy between them was read yet (2020-21 copies exist; to check).")
put('extra-fr-le-bourget', 2022, 'first-mention', 'medium', DL.format('20220810104826', 100),
    L22 + "'Chalom Zana', 'Délégué du Beth Loubavitch du Bourget', '93350 Le Bourget' (profile 1147). Not in the "
    "Nov 2019 copy; no copy between them was read yet (2020-21 copies exist; to check).")
put('extra-brazil-sao-paulo-brooklin', 2008, 'first-mention', 'medium',
    'https://web.archive.org/web/20080207163029id_/http://chabadbrooklin.com.br/',
    "The center's own website (chabadbrooklin.com.br, title 'Chabad Brooklin'), the Internet Archive's oldest copy, "
    "7 Feb 2008: the page is dated 'São Paulo, 7 de fevereiro de 2008' and gives the synagogue's prayer times "
    "('Shacharit - de segunda à sexta 7:15h', 'Kabalat Shabat 19:00h'), with pages 'Nossa Comunidade', 'Projeto "
    "Tijolo' and 'Vídeos da Sinagoga'.")
put('extra-bulgaria-bansko', 2020, 'first-mention', 'medium',
    'https://web.archive.org/web/20200812161720id_/https://www.chabadbulgaria.org/templates/articlecco_cdo/aid/4622042/jewish/-.htm',
    "Chabad Bulgaria's page 'בית חב\"ד בנסקו' (chabadbulgaria.org, article 4622042, published 20 Jan 2020 per its "
    "metadata), the Internet Archive's copy of 12 Aug 2020 (the oldest): 'בית חב\"ד בנסקו 2020', 'בית חב\"ד פעיל "
    "בחודשי החורף (עונת הסקי)' (active in the winter months, the ski season), at the Platinum Hotel, 'שליח חב\"ד "
    "הרב אפי כהן'. A seasonal house.")
put('extra-italy-milan-chai-center', 2026, 'news', 'high',
    'https://www.chabad.it/news/chai-center-milano-inaugurazione',
    "Chabad Italia (chabad.it), 1 July 2026, from the magazine Echad: 'Inaugurato il Chai Center di Milano, in via "
    "Alunno, il 3 di Tammuz (18 giugno)' (3 Tammuz 5786), 'il cui merito della fondazione va a Mrs. Freida e Rav "
    "Sendy Wilshanski, Rav Tzemach e al signor Federico Musso'. Chabad Italia's 'about' page in the Internet "
    "Archive's copy of 8 Nov 2024 does not mention it.", first=False)
out['extra-italy-milan-chai-center']['hebrewYear'] = 5786
json.dump(out, open('/dev/stdout', 'w'), ensure_ascii=False, indent=1)
