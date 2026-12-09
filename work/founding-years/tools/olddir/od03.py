# Batch od-03 (Dec 9): the old directories' lines used as years (first mention).
# Owner, Dec 9, on the 1984 almanac: "if those things are in the fucking almanac at that point, that's not possible that
# the almanac is wrong because it's a snapshot in time. So absolutely change that ... If anything later on you should
# research it." The file's rule: first-mention = "the year of the earliest mention found, used as the year", medium.
# python3 -I work/founding-years/tools/olddir/od03.py > work/founding-years/batches/od-03.json  (before applying)
import copy, json, sys

fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
B84 = 'https://archive.org/details/jewishdirectorya0000unse'
OWN = ("Owner, Dec 9: a directory listing is a snapshot in time, so the center was there by then ('change that ... If "
       "anything later on you should research it'). ")
out = {}


def put(i, year, how='first-mention', confidence='medium', source=B84, lead=''):
    e = copy.deepcopy(fy[i])
    was = e.get('confidence')
    was = f"{(was or '').upper()} {e.get('year')}" if e.get('year') else (was or 'none')
    if how == 'first-mention':
        lead = (f"First mention: {year}, the earliest dated mention found (the start may be earlier; to research). " +
                OWN + lead)
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'):
        e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=source)
    e['note'] = (lead.strip() + f" Before: {was}. " + (e.get('note') or '')).strip()
    out[i] = e


# The 1984 Jewish Directory and Almanac ('Lubavitch Centers / Chabad'; its lines are already quoted in each note).
for i in ['808607',   # Lyon 6: 'Chabad 3impasse Cazenove...... Lyon'
          '117764',   # Recife
          '118615',   # Tempe, ASU
          '117762', '1851659', '117792', '6260059', '117760',   # Belo Horizonte, Windsor, London ON, Mexico City, Rio
          '117962', '117609', '349392', '117720', '117571', '117733', '1008423', '117632', '118000',
          '536472',   # UT Austin's campus house (2101 Nueces in 1984)
          '6776293',  # Wellington (was fallback)
          '117791']:  # Hamilton ON (was range by 1984)
    put(i, 1984)

put('117840', 1996, source='https://archive.org/details/travelguidetojew00fran_0')     # Montpellier (was by 1996)
put('118244', 2000, source='https://archive.org/details/jewishtravelguide2000_0000')   # Bryansk (was by 2000)
put('263782', 1996, source='https://archive.org/details/jewishtravelguid0000unse_m1a3',
    lead="Probably there by 1992 (the Rebbe's dollar 'for the new Chabad house', below).")  # La Plata
put('118666', 1994, source='https://archive.org/details/the-jewish-travel-guide--1994-_1994')  # West Palm Beach

# Better years than the first mention:
put('117834', 1975, how='list', confidence='low', source='https://therebbesimpact.com/',
    lead="therebbesimpact.com (Merkos's records): 'Chaim & Yache Breina Mellul' (1975), and Rabbi Chaim Mellul still "
         "directs this house; its 1990 'Chabad Center' record is later than the 1984 almanac's Lubavitch at 727 rue "
         "Juliette Savar, so 1990 cannot be the start. " + OWN + "LOW: the couple's record only.")
put('118534', 1973, how='stated', confidence='medium', source='https://en.wikipedia.org/wiki/David_(Dovid)_Eliezrie',
    lead="Wikipedia (David Eliezrie): 'In 1973, Eliezrie established the Chabad House at the University of Miami'; "
         "the 1984 almanac still lists the Chabad House at 1540 Albenga Avenue, so 2001 (the Felligs) is a later "
         "couple's year. " + OWN + "Medium: one secondary source.")

json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
