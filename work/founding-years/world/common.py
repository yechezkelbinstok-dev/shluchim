# Helpers for the world batches (Dec 9; owner: "WHY IS YOUR PROGRESS SO SHIT ... FIND ANYTHING"): an entry for any
# listing on the map, by its id (chabad.org or extra-*), in the same shape as the Ukraine batches (ukraine/ua02.py).
import json

FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))
BAD = LD['unusable']
INFO = {}
for f in json.load(open('web/data/centers.geojson'))['features']:
    p = f['properties']
    for c in p.get('centers') or []:
        sh = (p.get('piece') or ':none').split(':')[-1]
        INFO.setdefault(str(c['id']), {'name': c['name'], 'city': c.get('city') or p.get('city'),
                                       'shetach': None if sh in ('none', '') else sh, 'country': p.get('country')})
F = "(read Dec 9 through Firecrawl, the quote checked on the page)"


def listed(i):
    d = LD['dates'].get(i)
    if not d:
        return ''
    y, m, dd = d.split('-')
    mon = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m) - 1]
    if d == '2004-07-22':
        return "Its chabad.org listing is in the first online directory (July 22 2004)."
    if i in BAD:
        return f"Its chabad.org listing went up {mon} {int(dd)} {y}, in a batch (not used)."
    return f"Its chabad.org listing went up {mon} {int(dd)} {y}."


def e(i, year, how, source, conf, note, people=None, **kw):
    r = INFO[i]
    old = FY.get(i)
    if old and old.get('note'):
        note = note + f" Was {old.get('year') or 'no year'} {old.get('confidence')}. Earlier note: " + old['note']
    d = {'name': r['name'], 'city': r['city'], 'shetach': r['shetach'], 'year': year, 'how': how, 'source': source,
         'confidence': conf, 'note': note}
    d.update(kw)
    d['people'] = people or (old or {}).get('people') or []
    return i, d


def rng(i, source, note, people=None, **kw):
    return e(i, None, 'range', source, 'range', 'No start year found. ' + note, people, **kw)


def keep(i, add, **kw):
    d = dict(FY[i])
    d['note'] = d['note'] + ' ' + add
    d.update(kw)
    return i, d


def who(name, role='founder', frm=None):
    d = {'name': name, 'role': role}
    if frm:
        d['from'] = str(frm)
    return d


def dump(B, path):
    from collections import Counter
    for v in B.values():
        v['note'] = v['note'][:1].upper() + v['note'][1:]
    print(len(B), 'entries'); print(Counter(v['confidence'] for v in B.values()))
    json.dump(B, open(path, 'w'), ensure_ascii=False, indent=1)
