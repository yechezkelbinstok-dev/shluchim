# Batch r6-03 (Dec 9): start years for undated listings outside Israel, the US and Canada (France first), from
# opening reports, the center's own statements and counted-back anniversaries. Each quote checked on its page.
# No directory lines, "there by" first mentions or listing dates.
# python3 -I work/founding-years/tools/r6/r603.py > work/founding-years/batches/r6-03.json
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
put('430323', 2002, 'stated', 'high', 'https://www.charidy.com/bl7',
    "Its own Charidy campaign (Beth Loubavitch 7ème, signed 'Yossi et Sarah MERGUI', part of Beth Loubavitch's Giving "
    "Day, ended 28 Sep 2017): 'BETH LOUBAVITCH 7EME Envoyés par le Rav AZIMOV dans le 7ème arrondissement en mai 2002, "
    "nous œuvrons d'années en années en faveur de la communauté. Depuis un an, nous avons enfin un endroit...' Its "
    "chabad.org listing date (2006-09-26) is a batch upload, later.")
put('1017875', 2004, 'anniversary', 'medium', 'https://www.charidy.com/bh8',
    "Its own Charidy campaign ('BETH HABAD MARSEILLE 8EME - Building Marseille's Future !', signed 'Rav Eliahou and "
    "Vivi ALTABE', ended 24 May 2023): 'After 19 years of service to the Jewish community of Marseille, the Beth Habad "
    "du 8ème is building a new home !' (19 years back from 2023: 2004). Medium (counted back). Its chabad.org listing "
    "date (2009-10-26) is a batch upload, later.")
put('1848628', 2011, 'anniversary', 'medium', 'https://www.charidy.com/bh9',
    "Its own Charidy campaign ('Ensemble pour le Beth Habad & la jeunesse Marseille 9eme'): 'Le Rav Mendel Assouline "
    "et son épouse la Rabbanite 'Haya, installés depuis onze ans à Marseille 9ème arrondissement, ont emménagé depuis "
    "deux ans dans leur nouveaux locaux'. The page shows no end date, but it speaks of 'le projet pour Janvier 2023 "
    "d'ouvrir une crèche' and its picture was uploaded 12 Dec 2022, so it ran in late 2022 (eleven years back: 2011). "
    "Medium (counted back, campaign date inferred). Its chabad.org listing went up May 4 2012, later.")
print(json.dumps(out, ensure_ascii=False, indent=1))
