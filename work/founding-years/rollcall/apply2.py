# Dec 10: the owner merged the 2024 and 2025 Kinus roll-call videos with the 2026 one and pasted the result: years
# established for the countries the 2026 video left blank, Andorra and Monaco (not called in 2026), and earlier counts
# for the countries called "multiple". This fills data/sources/kinus-5787-roll-call.json and notes each against our
# first center there (as apply.py did on Dec 8). Rule as on Dec 8: a note only, our year kept; a country's one listing
# that agrees goes from low to medium (the Mauritius precedent).
# python3 -I work/founding-years/rollcall/apply2.py   (run once; it skips what it already did)
import json
SP = 'data/sources/kinus-5787-roll-call.json'
S = json.load(open(SP, encoding='utf-8'))
NEW = {  # country: (year established, from which year's video) -- the owner's merged list
 'Austria': 1976, 'Belarus': 1990, 'Belgium': 1977, 'Bulgaria': 2000, 'Crimea': 2018, 'Croatia': 2004, 'Czech Republic': 1996,
 'Estonia': 2001, 'France': 1947, 'Germany': 1988, 'Greece': 2001, 'Hungary': 1989, 'Iceland': 2018, 'Moldova': 2008,
 'Montenegro': 2017, 'Netherlands': 1964, 'Norway': 2004, 'Scotland': 1978, 'Serbia': 2008, 'Spain': 1977, 'Ukraine': 1986,
 'Wales': 2012, 'Japan': 2000, 'Kyrgyzstan': 2000, 'Russia': 1980, 'Uzbekistan': 1990, 'Canary Islands': 2022,
 'Democratic Republic of the Congo': 1991, 'Ghana': 2015, 'Ivory Coast': 2018, 'Kenya': 2017, 'Rwanda': 2019,
 'South Africa': 1970, 'Tanzania': 2018, 'Tunisia': 1951, 'New Caledonia': 2015, 'Argentina': 1957, 'Brazil': 1953,
 'Chile': 1981, 'Colombia': 1980, 'Ecuador': 2018, 'Paraguay': 1987, 'Peru': 1987, 'Cayman Islands': 2013,
 'Costa Rica': 1989, 'Curaçao': 2017, 'Mexico': 1992, 'St. Barts': 2015, 'St. Lucia': 2016, 'St. Maarten / St. Martin': 2009,
 'Turks and Caicos': 2019}
EARLIER = {  # countries called "multiple" (or not at all) in 2026: [count, year of that video]
 'Andorra': [1, 2024], 'Bulgaria': [5, 2024], 'Crimea': [4, 2024], 'Croatia': [1, 2024], 'Czech Republic': [2, 2024],
 'Estonia': [3, 2024], 'Moldova': [2, 2025], 'Monaco': [2, 2025], 'Montenegro': [2, 2025], 'Spain': [6, 2025],
 'Japan': [4, 2025], 'Uzbekistan': [3, 2025], 'Democratic Republic of the Congo': [2, 2025], 'New Zealand': [4, 2024],
 'Chile': [4, 2025], 'Ecuador': [1, 2025], 'Paraguay': [2, 2025], 'Peru': [2, 2025], 'Costa Rica': [4, 2025],
 'Curaçao': [1, 2025], 'St. Barts': [1, 2025]}
by = {r['name']: r for r in S['countries']}
for name, region, since in (('Andorra', 'Europe', 2013), ('Monaco', 'Europe', 2008)):
    if name not in by:
        r = dict(name=name, region=region, since=since, n=None, sinceFrom='2024-2025', notCalled2026=True)
        S['countries'].append(r); by[name] = r
for name, y in NEW.items():
    r = by[name]
    assert r['since'] in (None, y), name
    if r['since'] is None: r['since'] = y; r['sinceFrom'] = '2024-2025'
for name, (n, yr) in EARLIER.items():
    by[name]['nEarlier'] = n; by[name]['nEarlierYear'] = yr
S.setdefault('regional2025', {'regions': ['Australia', 'South America'], 'note': 'Not given in 2026; from the 2025 video.',
 'Chabad Houses': [65, 105], 'Mikvaos': [15, 49], 'Day Schools': [5, 6], 'Food Kitchens': [7, 14], 'CYP Chapters': [4, 3],
 'CTeen Chapters': [7, 33], 'Hebrew Schools': [45, 57], 'CKids Chapters': [41, 52], 'Chabad on Call Programs': [13, 6],
 'Chabad on Campus Shluchim': [5, 58]})
ADD = (" Dec 10: the owner merged the 2024 and 2025 roll-call videos with this one (an AI transcript again, unchecked): "
       "'since' with sinceFrom '2024-2025' is the year established from those videos where 2026 left it blank; Andorra and "
       "Monaco were not called in 2026; nEarlier/nEarlierYear is the count from an earlier video where 2026 said 'multiple' "
       "(not used on the map); regional2025 has Australia's and South America's totals, left out in 2026.")
if 'Dec 10' not in S['about']: S['about'] += ADD
open(SP, 'w', encoding='utf-8').write(json.dumps(S, indent=1, ensure_ascii=False) + '\n')

path = 'data/founding-years.json'
data = json.load(open(path, encoding='utf-8')); C = data['centers']
TAG = 'Kinus roll calls 2024-2026'
def says(country):
    r = by[country]
    return (f"{TAG}: the Kinus HaShluchim roll calls of 2024-2026, as the owner's merged AI transcript of the videos gives them "
            f"({SP}; unchecked against the videos): {country}, established {r['since']}.")
# [id, country, what]: our first center in the country (or the one the roll call's country is)
AGREE = [
 ['117882', 'Belarus', ''], ['117756', 'Belgium', ''], ['118478', 'Bulgaria', ''], ['279285', 'Croatia', 'one'],
 ['118213', 'Czech Republic', ''], ['118477', 'Greece', ''], ['117858', 'Hungary', ''], ['3849544', 'Iceland', 'one'],
 ['1949364', 'Monaco', 'one'], ['3829725', 'Montenegro', ''], ['117855', 'Netherlands', ''], ['118650', 'Norway', 'one'],
 ['660981', 'Serbia', 'one'], ['117874', 'Spain', ''], ['118403', 'Japan', ''], ['117887', 'Uzbekistan', ''],
 ['5599244', 'Canary Islands', ''], ['117894', 'Democratic Republic of the Congo', ''], ['3059640', 'Ghana', 'one'],
 ['4088988', 'Ivory Coast', ''], ['4462618', 'Rwanda', 'one'], ['117745', 'Argentina', ''], ['117811', 'Chile', ''],
 ['117867', 'Peru', ''], ['2043131', 'Cayman Islands', ''], ['3764597', 'Curaçao', ''], ['3101617', 'St. Barts', 'one'],
 ['4235761', 'St. Lucia', 'one'], ['942512', 'St. Maarten / St. Martin', ''], ['4564058', 'Turks and Caicos', ''],
]
CONFLICT = [
 ['6518150', 'Andorra', "Ours is 2024, from the center itself; Andorra's one listing. The roll call's 2013 may count earlier visits."],
 ['117785', 'Austria', "Ours is 1980, the earliest Austrian year we have."],
 ['118417', 'Estonia', "Ours is 2000 (The Rebbe's Impact, low), a year earlier."],
 ['5680747', 'France', "Ours is earlier: Mahané Israel 1884 is a shul that later joined Chabad; the first shliach's year is the roll call's."],
 ['117853', 'Germany', "Ours is 1989 (Munich, its own account), the earliest German year we have."],
 ['117940', 'Moldova', "Ours is 1989; the roll call's 2008 may be the present shliach's."],
 ['117868', 'Scotland', "Ours is 1969 (The Rebbe's Impact, low) for Lubavitch of Scotland."],
 ['6562876', 'Wales', "Ours is 2024 for Chabad of South Wales, Cardiff, Wales's one listing; the roll call's 2012 may be an earlier shliach."],
 ['249594', 'Ukraine', "Ours is 1989, the earliest Ukrainian year we have."],
 ['249283', 'Kyrgyzstan', "Ours is 1993."],
 ['1684327', 'Russia', "Ours is 1984, the earliest Russian year we have."],
 ['249686', 'Crimea', "Ours is 2004 for Sevastopol, the earliest Crimean year we have."],
 ['6651789', 'Kenya', "Ours is 2023, from the center itself; Kenya's one listing."],
 ['117872', 'South Africa', "Ours is 1972 (The Rebbe's Impact, low)."],
 ['extra-tanzania-zanzibar', 'Tanzania', "Ours is 2023 for Zanzibar."],
 ['117877', 'Tunisia', "Ours is 1959 (The Rebbe's Impact, low); Tunisia's one listing."],
 ['3252539', 'New Caledonia', "Ours is 2016 (The Rebbe's Impact, low); New Caledonia's one listing."],
 ['117769', 'Brazil', "Ours is 1960, the earliest Brazilian year we have."],
 ['117813', 'Colombia', "Ours is 1981, Bogotá, the earliest Colombian year we have."],
 ['4211957', 'Ecuador', "Ours is 2012 for Guayaquil, earlier."],
 ['117866', 'Paraguay', "Ours is 1988, from the center itself; Paraguay's one listing."],
 ['117814', 'Costa Rica', "Ours is 1987, earlier."],
 ['6260059', 'Mexico', "Ours is 1984, earlier."],
]
def add_note(c, s):
    if TAG in c.get('note', ''): return False
    c['note'] = (c.get('note', '') + ' ' + s).strip(); return True
n = {'agree': 0, 'up': 0, 'conflict': 0}
for i, country, one in AGREE:
    c = C[i]; assert c['year'] == by[country]['since'], (country, c['year'])
    up = ''
    if one and c.get('confidence') == 'low':
        c['confidence'] = 'medium'; up = " The country's one listing; with the roll call agreeing, medium."; n['up'] += 1
    if add_note(c, f"{says(country)} The same year.{up}"): n['agree'] += 1
for i, country, what in CONFLICT:
    if add_note(C[i], f"{says(country)} {what} Not changed."): n['conflict'] += 1
open(path, 'w', encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
print(n)
