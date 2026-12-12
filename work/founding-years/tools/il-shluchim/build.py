# Batch il-03 (Dec 12): undated Eretz Yisroel houses dated from their own shliach couple's record in The Rebbe's Impact.
# python3 -I build.py SCRATCH REPO > batch   (SCRATCH holds recs.json and match2.json from recs.py and match3.py)
import json, sys
D, R = sys.argv[1], sys.argv[2]
fy = json.load(open(R + '/data/founding-years.json'))['centers']
recs = {r['id']: r for r in json.load(open(D + '/recs.json'))}
m = {r['id']: r for r in json.load(open(D + '/match2.json'))}
# decided by hand from match3.py's list: the listing's own director's couple record, named at the listing's town
USE = ['118723', '7059741', '7083097', '5678482', 'extra-il-netanya-youth', '2015517', '992257', '1706679', '118117', '118134', '118138',
       '118160', '118255', '118262', '347067', '696873', '1187070', '2013293', '2679376', '2745138', '2774530', '3400035', '3818845', '3905610',
       '4223831', '4238198', '4547983', '4576537', '5276964', '5584690', '5715869', '5754205', '5763896', '6063182', '6256137', '6326171',
       '6435791', '6655643', '6655692', '6658677', '6660250', '6675653', '6755492', '6788182', '6790727', '7007140', '7069549', '7105387',
       '7106934', '7159103', '7165494', 'extra-il-beer-sheva-ramot', 'extra-il-beit-shemesh-shaar-hair', 'extra-il-hadera-haotzar',
       'extra-il-holon-wolfson', 'extra-il-holon-mifdeh', 'extra-il-holon-rasco-a', 'extra-il-holon-rasco-b', 'extra-il-mazkeret-batya-bar-lev',
       'extra-il-netivot-netaim', 'extra-il-netanya-agamim', 'extra-il-netanya-givat-hairusim', 'extra-il-netanya-kiryat-hasharon',
       'extra-il-poriya', 'extra-il-kiryat-ata-givat-alonim', 'extra-il-kiryat-yam-b', 'extra-il-rechovot-science', 'extra-il-rechovot-givati',
       'extra-il-shiloh']
# the same rule, matched by hand where the spelling of the place differs (Acisamach) or the record names the regional council
# (Megiddo Regional for Beit Chabad Megiddo, at Ein HaEmek) or the record's wife is not on the listing (Mevo'ot Hachermon)
BYHAND = {'5602737': ('Yosef Yitzchak & Chaya Mushka Chemo', 2021), '6293045': ('Yechezkel & Racheli Gvirtz', 2006),
          '118102': ('Shneor Z. & Milka Halperin', 1993)}
EXTRA = {
 '118723': "It fits what was known: the house existed by 1978 (Chabadpedia: in 5738 he already worked at the Chabad house in Kiryat Yam). He also directs Chabad of the Krayot; the record names Kiryat Yam.",
 '7059741': "The same house is listed twice on chabad.org (7059741 and 7083097); both get the year.",
 '7083097': "The same house is listed twice on chabad.org (7059741 and 7083097); both get the year.",
 '118117': "The house is named for Chevel Azza (Gush Katif), whose families were moved to Nitsan in 2005; the record's 1983 is from before that move.",
}
MAIN = {  # the city's main house where the couple is also listed, dated from its own director
 'extra-il-netanya-youth': 'Chabad of Netanya - Kiryat Nordao', '6660250': 'Chabad of Netanya - Kiryat Nordao', 'extra-il-netanya-agamim': 'Chabad of Netanya - Kiryat Nordao',
 'extra-il-netanya-givat-hairusim': 'Chabad of Netanya - Kiryat Nordao', 'extra-il-netanya-kiryat-hasharon': 'Chabad of Netanya - Kiryat Nordao',
 '1706679': 'Chabad Lubavitch of Ashkelon', 'extra-il-beer-sheva-ramot': 'Chabad Center of Be\'er Sheva', 'extra-il-beit-shemesh-shaar-hair': 'Chabad of Beit Shemesh',
 'extra-il-hadera-haotzar': 'Chabad of Hadera', 'extra-il-holon-wolfson': 'Chabad of Holon', 'extra-il-holon-mifdeh': 'Chabad of Holon', 'extra-il-holon-rasco-a': 'Chabad of Holon',
 'extra-il-holon-rasco-b': 'Chabad of Holon', 'extra-il-mazkeret-batya-bar-lev': 'Chabad of Mazkeret Batya', 'extra-il-netivot-netaim': 'Chabad of Netivot',
 'extra-il-poriya': 'Chabad of Tiberias', 'extra-il-kiryat-ata-givat-alonim': 'Chabad of Kiryat Ata', 'extra-il-rechovot-science': 'Chabad of Rechovot',
 'extra-il-rechovot-givati': 'Chabad of Rechovot', '3400035': 'Beit Chabad Ramot Technion', '6655643': 'Chabad of Hadera for the French Community',
 '7106934': 'Chabad of Pardes Katz', '6675653': 'Chabad House Tel Aviv University', '6658677': 'Chabad of Yerucham', '6063182': 'Chabad Nove Khof'}
HEAD = ("The Rebbe's Impact (therebbesimpact.com; its Chabad Center and Shliach records come from Merkos's lists; owner, Dec 7: 'use that "
        "when there isn't currently a better source'), matched Dec 12 (the owner's idea: houses left undated because their shliach's own "
        "record was never matched to them): the couple record '{t}' ({loc}) gives {y}. The director's own couple record, matched by his "
        "first name and surname across spellings, at the listing's town{sp}. ")
TAIL = ("Low: from that website alone (owner, Dec 10), and a couple record's year can be when the couple began as shluchim rather than "
        "when this house opened (Akko: the Oirechmans' record says 1973, while Chabadpedia has him moving to Akko and opening its house in "
        "5740). Before: ")
out = {}
for i in USE + list(BYHAND):
    e = dict(fy[i]); old = e['note']
    if i in BYHAND:
        t, y = BYHAND[i]; r = next(x for x in recs.values() if x['title'] == t and x['year'] == y and x['country'] == 'Israel'); loc = r['loc']
    else:
        p = m[i]['pick']; t, y, loc = p['title'], p['year'], p['loc']
    sp = ''
    if i == '5602737': sp = " (the site spells it 'Acisamach')"
    if i == '6293045': sp = " (the record names the Megiddo Regional Council, where Ein HaEmek is)"
    if i == '118102': sp = " (his wife on the record, Milka, is not on the listing; the other Halperins listed are another couple)"
    note = HEAD.format(t=t, loc=loc, y=y, sp=sp)
    if i in EXTRA: note += EXTRA[i] + ' '
    if i in MAIN: note += f"The couple is also listed at {MAIN[i]}, which has its own, earlier year from its own director; the record is theirs in {loc}, so it may be when they joined the shluchim there, before their own house. "
    lim = int(e['listed'][:4]) if e.get('listed') else None
    if lim and e['confidence'] in ('fallback', 'batch') and y <= lim - 5:
        note += f"The record is {lim - y} years before the chabad.org listing ({e['listed']}; Israel's listings since 2010 are mostly within a year of a house's start, Dec 9), so the house itself may be later. "
    e.update(year=y, how='list', source='https://therebbesimpact.com/', confidence='low', note=note + TAIL + old)
    out[i] = e
json.dump(out, open('/dev/stdout', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'entries', file=sys.stderr)
