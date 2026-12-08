# Add former locations ('earlier') to entries in data/founding-years.json, with a sentence in the note.
# python3 -I work/founding-years/moves/apply.py work/founding-years/moves/<batch>.json
# batch: {"<id>": {"earlier": [{where, from, until, source[, note]}], "note": "sentence to append", **other fields to set}}
import json, sys
path = 'data/founding-years.json'
data = json.load(open(path, encoding='utf-8'))
batch = json.load(open(sys.argv[1], encoding='utf-8'))
for i, b in batch.items():
    c = data['centers'][i]
    have = {e['where'] for e in c.get('earlier') or []}
    new = [e for e in b.pop('earlier', []) if e['where'] not in have]
    if new:
        c['earlier'] = (c.get('earlier') or []) + new
    s = b.pop('note', '')
    if s and s not in c.get('note', ''):
        c['note'] = (c.get('note', '') + ' ' + s).strip()
    c.update(b)
    print(i, c['name'], '+', len(new), 'earlier')
open(path, 'w', encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
