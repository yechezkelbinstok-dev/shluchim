"""Builds web/data/roll-call.json from data/sources/kinus-5787-roll-call.json: each roll-call country with a number,
the map pieces (web/data/geo.json) it covers. The map's cards show that number as the country's shluchim wherever a card
covers all of those pieces (owner, Dec 8: "this is the new shluchim count"); elsewhere the count from chabad.org's staff
lists stays. Run: python3 -I scripts/build-rollcall.py"""
import json
R = json.load(open('data/sources/kinus-5787-roll-call.json'))
geo = json.load(open('web/data/geo.json'))['objects']['areas']['geometries']
CODE = {'Albania': 'ALB', 'Austria': 'AUT', 'Belarus': 'BLR', 'Belgium': 'BEL', 'Bulgaria': 'BGR', 'Croatia': 'HRV', 'Czech Republic': 'CZE',
 'Denmark': 'DNK', 'Estonia': 'EST', 'Finland': 'FIN', 'France': 'FRA', 'Germany': 'DEU', 'Greece': 'GRC', 'Hungary': 'HUN', 'Iceland': 'ISL',
 'Ireland': 'IRL', 'Italy': 'ITA', 'Latvia': 'LVA', 'Lithuania': 'LTU', 'Luxembourg': 'LUX', 'Malta': 'MLT', 'Moldova': 'MDA', 'Montenegro': 'MNE',
 'Netherlands': 'NLD', 'Norway': 'NOR', 'Poland': 'POL', 'Portugal': 'PRT', 'Romania': 'ROU', 'Serbia': 'SRB', 'Slovakia': 'SVK', 'Slovenia': 'SVN',
 'Spain': 'ESP', 'Sweden': 'SWE', 'Switzerland': 'CHE', 'Ukraine': 'UKR', 'Armenia': 'ARM', 'Azerbaijan': 'AZE', 'Cambodia': 'KHM', 'China': 'CHN HKG MAC',
 'Cyprus': 'CYP', 'North Cyprus': 'XNC', 'Georgia': 'GEO', 'India': 'IND', 'Israel': 'ISR', 'Japan': 'JPN', 'Kyrgyzstan': 'KGZ', 'Laos': 'LAO',
 'Myanmar': 'MMR', 'Nepal': 'NPL', 'Russia': 'RUS', 'Singapore': 'SGP', 'South Korea': 'KOR', 'Taiwan': 'TWN', 'Thailand': 'THA', 'Turkey': 'TUR',
 'Kazakhstan': 'KAZ', 'United Arab Emirates': 'ARE', 'Uzbekistan': 'UZB', 'Vietnam': 'VNM', 'Angola': 'AGO', 'Democratic Republic of the Congo': 'COD',
 'Ghana': 'GHA', 'Ivory Coast': 'CIV', 'Kenya': 'KEN', 'Mauritius': 'MUS', 'Morocco': 'MAR', 'Nigeria': 'NGA', 'Rwanda': 'RWA', 'South Africa': 'ZAF',
 'Tanzania': 'TZA', 'Tunisia': 'TUN', 'Uganda': 'UGA', 'Zambia': 'ZMB', 'Australia': 'AUS', 'New Caledonia': 'NCL', 'New Zealand': 'NZL',
 'Argentina': 'ARG', 'Brazil': 'BRA', 'Chile': 'CHL', 'Colombia': 'COL', 'Ecuador': 'ECU', 'Paraguay': 'PRY', 'Peru': 'PER', 'Uruguay': 'URY',
 'Venezuela': 'VEN', 'Aruba': 'ABW', 'Bahamas': 'BHS', 'Barbados': 'BRB', 'Bermuda': 'BMU', 'Canada': 'CA', 'Cayman Islands': 'CYM',
 'Costa Rica': 'CRI', 'Curaçao': 'CUW', 'Dominican Republic': 'DOM', 'Grenada': 'GRD', 'Guatemala': 'GTM', 'Jamaica': 'JAM', 'Martinique': 'MTQ',
 'Mexico': 'MEX', 'Nicaragua': 'NIC', 'Panama': 'PAN', 'Puerto Rico': 'PRI', 'St. Barts': 'BLM', 'St. Lucia': 'LCA', 'St. Maarten / St. Martin': 'SXM MAF',
 'Turks and Caicos': 'TCA', 'Virgin Islands': 'VIR', 'United States of America': 'US'}
# called apart but one piece on the map: the United Kingdom is England + Scotland + Wales; Crimea and the Canary Islands
# have no piece of their own (Crimea is in the piece of occupied Ukraine the map gives to Russia's shetach)
UK = ('England', 'Scotland', 'Wales')
EXCLUDE = {'UKR:russia'}  # occupied Ukraine, shown as Russia's: not in Ukraine's number (it keeps its staff-list count)
# and the areas Israel holds (HELD-GAZA, -LBN, -SYR): no centers, and each its own card on the Countries map, so Israel's
# own card (ISR alone) would never cover them all and kept its staff-list count (site check, Dec 8)
by = {r['name']: r for r in R['countries']}
entries, missing = [], []
uk = [by[x]['n'] for x in UK]
if all(uk): entries.append(dict(name='United Kingdom', n=sum(uk), since=by['England']['since'], codes=['GBR'], called='England 144, Scotland 3, Wales 1'))
for r in R['countries']:
    if r['name'] in UK or r['name'] in ('Crimea', 'Canary Islands') or not r['n']: continue
    if r['name'] not in CODE: missing.append(r['name']); continue
    entries.append(dict(name=r['name'], n=r['n'], since=r['since'], codes=CODE[r['name']].split()))
for e in entries:
    e['pieces'] = sorted(g['properties']['id'] for g in geo if g['properties']['country'] in e['codes'] and g['properties']['id'] not in EXCLUDE
                         and not g['properties']['id'].startswith('HELD-'))
    if not e['pieces']: missing.append(e['name'] + ' (no piece on the map)')
entries = [e for e in entries if e['pieces']]
# sub-shetachim drawn as whole countries (data/sub-shetachim.json, "areas": ["LUX"]): that country's number (or the sum,
# where one covers several whole roll-call countries) on its card (owner, Dec 8: Belgium's shetach adds Luxembourg's,
# "but also for the sub-territory separately for Luxembourg")
subs = {}
for sub in json.load(open('data/sub-shetachim.json'))['subShetachim']:
    areas = set(sub.get('areas') or [])
    if not areas or sub.get('outline', 'areas') != 'areas': continue
    hit = [e for e in entries if set(e['codes']) & areas]
    if hit and all(set(e['codes']) <= areas for e in hit) and areas <= set(c for e in hit for c in e['codes']):
        subs[sub['id']] = sum(e['n'] for e in hit)
json.dump({'about': R['about'] + ' Built by scripts/build-rollcall.py.', 'entries': entries, 'subs': subs}, open('web/data/roll-call.json', 'w'), ensure_ascii=False)
print('sub-shetachim with a number:', subs)
print(len(entries), 'countries with a number on the map;', 'missing:', missing)
