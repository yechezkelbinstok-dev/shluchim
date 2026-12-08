# python3 work/founding-years/tools/bulk/apply_site.py decisions.json batches/own-site-NN.json
# decisions: [{id, year, conf, quote, page_url, site, why, date?, hebrewYear?}] — a year stated on the listing's own website
# (read through Firecrawl, quote checked on the page), entered over the old entry, whose note is kept after it.
import json, sys
src, out = sys.argv[1], sys.argv[2]
path = 'data/founding-years.json'
data = json.load(open(path, encoding='utf-8'))
new = {}
for x in json.load(open(src, encoding='utf-8')):
    e = dict(data['centers'][x['id']])
    old = (e.get('year'), e.get('confidence'))
    for k in ('by', 'after'):
        e.pop(k, None)
    e.update(year=x['year'], how='stated', confidence=x['conf'], source=x['page_url'])
    for k in ('date', 'hebrewYear', 'season'):
        if x.get(k): e[k] = x[k]
    was = f"Was {old[0]} {old[1]}." if old[0] else f"Was {old[1]} (no year)."
    e['note'] = (f"Its own site ({x['site']}, read through Firecrawl Dec 8, the quote checked on the page): '{x['quote']}'. "
                 f"{x['conf'].upper()} ({x['why']}). {was} Earlier note: " + (e.get('note') or ''))
    new[x['id']] = e
    data['centers'][x['id']] = e
open(path, 'w', encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
json.dump(new, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(new), 'entered')
