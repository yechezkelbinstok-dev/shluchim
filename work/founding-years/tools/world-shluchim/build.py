# Batch world-01 (Dec 23): weakly dated houses outside Eretz Yisroel dated from The Rebbe's Impact, matched more carefully than on Dec 7.
# python3 -I build.py SCRATCH REPO > batch   (SCRATCH holds cands.json and decide.json from match.py and decide.py)
import json, sys
D, R = sys.argv[1], sys.argv[2]
fy = json.load(open(R + '/data/founding-years.json'))['centers']
dec = {r['id']: r for r in json.load(open(D + '/decide.json'))}
cands = {o['id']: o for o in json.load(open(D + '/cands.json'))}
# decided by hand after reading decide.py's list
SKIP = {
 '117533': "the couple record (1969) is 18 years before its 1987 listing and the center's own record says 1991, after that listing",
 '118665': "the same house as extra-fr-paris-5e (both Rabbi Marasow's); its center record says 2004 and his couple record 1996",
 'extra-fr-paris-5e': "the same house as 118665; its center record says 2004 and the couple record 1996",
 '119818': "its center record says 1962, but Rabbi Shmuel Azimov, first on its staff, only came to Paris in 1968 (Chabadpedia), so the record is probably another, older minyan's",
 'extra-brazil-rio-botafogo': "its Facebook page (2022: 'now the Beit Lubavitch is in Botafogo') says it moved there in 2022; the couple's 2008 is Rio",
}
USE = {  # a couple record the rules held back, used because the rival listing has its own, different year
 'extra-fr-ivry': "He is also listed at Beth Loubavitch Paris 13, which this pass dates 1981 from Elie Assouline's own record; this record names Ivry. ",
}
EXTRA = {
 '119262': "Paris has two listings named Beth Loubavitch Paris 13 (119262, Assouline; 118361, Lachkar); a center record 'Beth Loubavitch Paris 13' (2000) can't be placed, so each gets its own couple's record. ",
 '118361': "Paris has two listings named Beth Loubavitch Paris 13 (119262, Assouline; 118361, Lachkar); a center record 'Beth Loubavitch Paris 13' (2000) can't be placed, so each gets its own couple's record. ",
 '431265': "Ste-Geneviève-des-Bois has two listings; the record's title, spelled with hyphens, is this one's (the other, 1455634, has a 2011 record spelled without them), and David Benelbaz's own couple record also says 2000. ",
 '1455634': "Ste-Geneviève-des-Bois has two listings; the record's title, spelled without hyphens, is this one's (the other, 431265, has a 2000 record spelled with them). ",
 '449759': "Tamarac's other house (Chabad Jewish Center of Tamarac, 2018, the Silberbergs) is a different one; the Engels' own couple record says 1994. ",
 'extra-fr-sarcelles-flanades': "Rabbi David Habib also leads Beth Habad Arnouville and Beth Habad Goussainville (undated); the record names Sarcelles, which picks this one. ",
}
HEAD_C = ("The Rebbe's Impact (therebbesimpact.com; its Chabad Center and Shliach records come from Merkos's lists; owner, Dec 7: 'use that "
          "when there isn't currently a better source'), matched Dec 23 (the owner's idea: match the site to listings more carefully, France, "
          "the Americas and the FSU first): its own center record '{t}' ({loc}) gives {y}: the same name, at the same place, and no other "
          "listing there has that name. ")
HEAD_P = ("The Rebbe's Impact (therebbesimpact.com; its Chabad Center and Shliach records come from Merkos's lists; owner, Dec 7: 'use that "
          "when there isn't currently a better source'), matched Dec 23 (the owner's idea: match the site to listings more carefully, France, "
          "the Americas and the FSU first): the couple record '{t}' ({loc}) gives {y}. The director's own couple record, matched by his "
          "first name and surname across spellings, at the listing's town; the record dates no other listing of theirs, and no other "
          "house of theirs nearby is undated or within three years of it. ")
TAIL_C = "Low: from that website alone (owner, Dec 10; its center records match our well-sourced years exactly 74% of the time, within a year 90%, Dec 23). Before: "
TAIL_P = ("Low: from that website alone (owner, Dec 10), and a couple record's year can be when the couple began as shluchim rather than "
          "when this house opened (its couple records match our well-sourced years exactly 61% of the time, within a year 73%, Dec 23). Before: ")
out = {}
for i, r in dec.items():
    if i in SKIP or (r['decision'] != 'use' and i not in USE): continue
    p = r['pick']
    if p is None:  # a hand USE: the couple record the rules held back
        p = dict(kind='couple', **next(c for c in cands[i]['cpl'] if c['town'] or c['km'] < 2), mains=[])
    e = dict(fy[i]); old = e.get('note') or ''
    t, y, loc = p['title'], p['year'], p.get('loc') or r['city']
    note = (HEAD_C if p['kind'] == 'center' else HEAD_P).format(t=t, loc=loc, y=y)
    note += EXTRA.get(i, '') + USE.get(i, '')
    if p['kind'] == 'center' and cands[i]['town_listings'] == 1 and len([c for c in cands[i]['cen'] if c['town'] and c['km'] < 10]) == 1:
        note += "It is the town's only listing and the site's only center there (the owner's one-to-one rule, Dec 23). " 
    for f in r['flags']:
        if f.startswith('couple record says'): note += f"The couple's own record says {f.split()[-1]}. "
        if f.startswith('center record') and 'after' in f: note += f"A center record of the same name says {f.split()[2]}, after it was already listed ({r['limwhy']}), so that one isn't used. "
    if p['kind'] == 'couple' and p.get('mains'):
        ms = '; '.join(f"{n} ({yy})" for n, yy in p['mains'])
        note += f"The couple is also listed at {ms}, a house with its own year; the record may be when they joined the shluchim there, before this house. "
    if p['kind'] == 'couple' and r['lim'] and r['lim'] - y >= 5:
        note += f"The record is {r['lim'] - y} years before the bound we had ({r['limwhy']}), so the house itself may be later. "
    e.update(year=y, how='list', source='https://therebbesimpact.com/', confidence='low', note=note + (TAIL_C if p['kind'] == 'center' else TAIL_P) + old)
    out[i] = e
json.dump(out, open('/dev/stdout', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'entries', file=sys.stderr)
