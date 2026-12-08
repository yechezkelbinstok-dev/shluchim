# The Kinus 5787 roll call's "since" (year established) against our founding years (owner, Dec 8: "if there's only one
# place in that country, logically apply it that's when it started").
# python3 -I work/founding-years/rollcall/apply.py   (run once; it skips what it already did)
# - APPLY: countries whose first center has no year: the country's year is that center's.
# - AGREE: our first year in the country equals the roll call's: a note only.
# - CONFLICT: they differ: a note only, our year kept.
import json
path = 'data/founding-years.json'
data = json.load(open(path, encoding='utf-8'))
C = data['centers']
R = {r['name']: r for r in json.load(open('data/sources/kinus-5787-roll-call.json', encoding='utf-8'))['countries']}
D = json.load(open('data/chabad-listing-dates.json', encoding='utf-8'))
D = D.get('dates', D)
rows = {x[0]: x for x in json.load(open('web/data/research.json', encoding='utf-8'))['rows']}
SRC = 'data/sources/kinus-5787-roll-call.json'
RC = "The Kinus HaShluchim roll call of Nov 2026 (5787), as the AI transcript of the video gives it (data/sources/kinus-5787-roll-call.json; unchecked against the video)"
TAG = 'Kinus 5787 roll call'

def says(country):
    r = R[country]
    n = f", {r['n']} shliach{'' if r['n'] == 1 else 'im'}" if r.get('n') else ''
    return f"{RC}: {country}, established {r['since']}{n}."

# [id, country, why this center is the country's first]
APPLY = [
    ['extra-yerevan', 'Armenia', "Armenia's one listing."],
    ['992232', 'Cambodia', "Cambodia's one listing (on chabad.org since 21 Sept 2009)."],
    ['665144', 'South Korea', "South Korea's one listing (on chabad.org since 15 Apr 2008)."],
    ['extra-istanbul-nisantasi', 'Turkey', "Turkey's one listing."],
    ['5626382', 'Zambia', "Zambia's one listing (on chabad.org since 24 Oct 2022)."],
    ['3829740', 'Bahamas', "The Bahamas' one listing (on chabad.org since 11 Nov 2017)."],
    ['287605', 'Virgin Islands', "The Virgin Islands' one listing (on chabad.org since 2 June 2005)."],
    ['118318', 'Puerto Rico', "Puerto Rico's first listing (on chabad.org since its first online day, 22 July 2004); its other two, Preschool of the Arts and Chabad Dorado, went up in 2023 and 2025."],
    ['331526', 'Poland', "Poland's national center (on chabad.org since 30 Nov 2005); Kraków, its other dated center, began in 2006 and Katowice is newer."],
]
# [id, country, what to say]
CONFLICT = [
    ['extra-slovenia-ljubljana', 'Slovenia', "Ours is 2026, the first resident shluchim in Ljubljana; the roll call's 2003 may count Slovenia's earlier coverage from Trieste (Chabad of Trieste and Slovenjia, 118457, 1991)."],
    ['117862', 'Italy', "Ours is 1959 (Merkos's record)."],
    ['117876', 'Switzerland', "Ours is 1989 (Merkos's record), the earliest Swiss year we have."],
    ['237922', 'Georgia', "Ours is 1987 (Merkos's record)."],
    ['118561', 'Nepal', "Ours is 2000 (Merkos's record); Nepal has one shliach and this is its first center."],
    ['118003', 'Singapore', "Ours is 1995 (Merkos's record); this is Singapore's one listing."],
    ['2850083', 'Taiwan', "Ours is 2011, Rabbi Shlomi Tabib's own answer (3 Tammuz 5771); the roll call's 2007 may count someone before him."],
    ['118405', 'Thailand', "Ours is 1995, Rabbi Nechemya Wilhelm's own answer (18 Elul 5755), the earliest Thai year we have; the roll call's 1993 may count someone before him."],
    ['extra-abu-dhabi', 'United Arab Emirates', "Ours is 2015 (Merkos's record); 2020 may be when the community went public."],
    ['117879', 'Venezuela', "Ours is 1975, from a JTA report of the time."],
    ['extra-panama-beth-el', 'Panama', "Ours is 1986, from COLlive."],
]
AGREE = {  # country -> our first center there, whose year the roll call matches
    'Denmark': '118216', 'Finland': '118639', 'Ireland': '118401', 'Latvia': '117907', 'Lithuania': '117978',
    'Luxembourg': '321552', 'Malta': '2015539', 'Portugal': '1332828', 'Romania': '118397', 'Slovakia': '117972',
    'Sweden': '117875', 'Azerbaijan': '118599', 'China': '117857', 'Cyprus': '118616', 'North Cyprus': '648321',
    'Kazakhstan': '4936718', 'Vietnam': '420832', 'Mauritius': '3460324', 'Morocco': '117865', 'Nigeria': '1667024',
    'Uganda': '3972088', 'Uruguay': '117878', 'Aruba': '2399960', 'Barbados': '3703572', 'Bermuda': '5683685',
    'Dominican Republic': '671098', 'Grenada': '2466586', 'Guatemala': '118392', 'Jamaica': '2581864', 'Nicaragua': '5544455',
}

def add_note(c, s):
    if TAG in c.get('note', ''):
        return False
    c['note'] = (c.get('note', '') + ' ' + s).strip()
    return True

for i, country, why in APPLY:
    r = rows[i]
    if i in C and C[i].get('year'):
        print('SKIP has a year', i, C[i]['year']); continue
    c = C.setdefault(i, {'name': r[1], 'city': r[2], 'shetach': r[3]})
    c.update({'year': R[country]['since'], 'how': 'list', 'source': SRC, 'confidence': 'medium'})
    c['note'] = (f"{TAG}: {says(country)} {why} One secondary source, so medium; the country's year is this center's "
                 "because it is the country's first (owner, Dec 8).")
    c.setdefault('people', [])
    print('APPLY', i, c['name'], c['year'])
for i, country, what in CONFLICT:
    c = C[i]
    if add_note(c, f"{TAG}: {says(country)} {what} Not changed."):
        print('CONFLICT', i, c['name'], c['year'], 'vs', R[country]['since'])
for country, i in AGREE.items():
    c = C[i]
    assert c['year'] == R[country]['since'], (country, c['year'])
    up = ''
    if c.get('confidence') == 'low' and country in ('Mauritius',):  # its one listing; two sources now agree
        c['confidence'] = 'medium'; up = ' With the roll call agreeing, medium.'
    if add_note(c, f"{TAG}: {says(country)} The same year.{up}"):
        print('AGREE', country, i, c['year'], c['confidence'])
open(path, 'w', encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
