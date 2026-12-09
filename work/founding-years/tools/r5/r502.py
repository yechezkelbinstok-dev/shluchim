# Batch r5-02 (Dec 9): first mentions for Chabad of France's Paris-region houses that are not on chabad.org (so no
# listing date), from the Internet Archive's copies of Beth Loubavitch's delegate list (loubavitch.fr/etude/delegues,
# 7 pages of 20, July-Aug 2018, the oldest copies; read through the archive's raw 'id_' form) and of two delegate
# profiles (2019, 2022). Each match: the same delegate and house (and the address where the list gives one).
# python3 -I work/founding-years/tools/r5/r502.py > work/founding-years/batches/r5-02.json
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
L = json.load(open('work/founding-years/tools/r5/loubavitch-fr-2018.json', encoding='utf-8'))
OWN = ("Owner, Dec 9: a directory listing is a snapshot in time, so the center was there by then ('change that ... "
       "If anything later on you should research it'). ")
D = {'20180720': '20 July 2018', '20180825': '25 Aug 2018', '20180826': '26 Aug 2018'}
NOTE = {
 'extra-fr-ermont': " The 2018 list names the house after St-Leu-la-Forêt; same delegate and the same address in Ermont.",
 'extra-fr-paris-17e-monceau': " The 2018 list calls it '17ème arrondissement nord'; same delegate and address.",
 'extra-fr-paris-12e-ouest': " Same delegate and address (15-17 rue Beccaria).",
 'extra-fr-alfortville-quai': " The 2018 list gives this address to two delegates, Menache Schoukroun and Haïm Feldstein.",
}
out = {}
def put(i, year, src, lead):
    e = copy.deepcopy(fy[i])
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how='first-mention', confidence='medium', source=src)
    e['note'] = (f"First mention: {year}, the earliest dated mention found (the start may be earlier; to research). "
                 + OWN + lead + " Before: no year (open). " + (e.get('note') or '')).strip()
    out[i] = e
for i, (ts, start, who, title, addr) in L.items():
    u = 'https://web.archive.org/web/' + ts + 'id_/https://www.loubavitch.fr/etude/delegues' + (f'?start={start}' if start else '')
    put(i, 2018, u, f"Beth Loubavitch's list of its delegates (loubavitch.fr), the Internet Archive's copy of {D[ts[:8]]} "
        f"(the oldest; the list has no earlier copy): '{who}', '{title}', '{addr}'." + NOTE.get(i, ''))
put('extra-fr-aubervilliers-karman', 2019,
    'https://web.archive.org/web/20190720115543id_/http://www.loubavitch.fr/delegues/profile/1142',
    "Beth Loubavitch's profile page of Rav Eliezer Nisilevitch (loubavitch.fr/delegues/profile/1142), the Internet "
    "Archive's copy of 20 July 2019 (the oldest): 'Beth Loubavitch Aubervilliers ... Délégué. Rav Eliezer "
    "Nissilevitch. 151 bis Rue André Karman 93300 Aubervilliers'. Not in the list's 2018 copy (Aubervilliers then "
    "had only Meir Simha Kalmenson, 17 rue du Clos Bénard).")
put('extra-fr-chatillon', 2022,
    'https://web.archive.org/web/20221208131025id_/http://www.loubavitch.fr/delegues/profile/1145',
    "Beth Loubavitch's profile page of Rav Tsion Mimoun (loubavitch.fr/delegues/profile/1145), the Internet "
    "Archive's copy of 8 Dec 2022 (the oldest): 'Délégué du Beth Loubavitch de Châtillon ... 44 Avenue Marcelin "
    "Berthelot, Châtillon'. Not in the list's 2018 copy.")
put('extra-il-aminadav', 2016,
    'https://web.archive.org/web/20160829184755id_/https://www.chabad.org.il/IsraeliBranchs/Item.asp?ArticleID=67419&CategoryID=60',
    "Tzeirei Agudat Chabad's directory of Chabad houses in Israel (chabad.org.il, branch page 67419), the Internet "
    "Archive's copy of 29 Aug 2016 (25 Av 5776; the oldest): 'בית חב\"ד - אורה ועמינדב', 'הרב מנחם מנדל וובר, מנהל בית "
    "חב''ד', address 'הגפן, אורה', branch code 1-441.")
out['extra-il-aminadav']['hebrewYear'] = 5776
json.dump(out, open('/dev/stdout', 'w'), ensure_ascii=False, indent=1)
