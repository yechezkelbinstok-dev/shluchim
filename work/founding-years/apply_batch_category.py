# Owner, Dec 8: listings whose only date is a chabad.org listing date that is an upload date (batch upload, re-published,
# late-2004 backlog) go in their own category, so a later "just use what you have" never takes that date as a year.
# Moves 'fallback' entries and LOW years taken from the listing date to confidence 'batch' (no year). Rerun-safe.
import json
P = 'data/founding-years.json'
D = json.load(open(P)); C = D['centers']
U = json.load(open('data/chabad-listing-dates.json'))
bad, dates = U['unusable'], U['dates']
moved = []
for k, v in C.items():
    if k not in bad: continue
    c = v.get('confidence'); src = v.get('source') or ''
    from_listing = c == 'fallback' or (c == 'low' and v.get('how') == 'directory' and 'chabad.org' in src)
    if not from_listing: continue
    old = v.get('note', '')
    was = 'fallback (no year)' if c == 'fallback' else f"LOW {v.get('year')} from the listing date"
    v['note'] = (f"Its chabad.org listing date ({dates[k]}) is an upload date, not an opening: {bad[k]['why']}. So it is never "
                 f"to be used as a year, not even at the end (owner, Dec 8: batch uploads in their own category). Was: {was}."
                 + (f" Before: {old}" if old else ''))
    v['year'] = None; v['confidence'] = 'batch'; v['how'] = 'listing'; v['listed'] = dates[k]
    v.pop('date', None); v.pop('hebrewYear', None)
    moved.append((k, v.get('name'), v.get('city'), was, bad[k]['kind']))
json.dump(D, open(P, 'w'), indent=1, ensure_ascii=False); open(P, 'a').write('\n')
for m in moved: print(*m, sep=' | ')
print(len(moved), 'moved to batch')
