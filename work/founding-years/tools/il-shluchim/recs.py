# flatten The Rebbe's Impact bulk arrays into records: python3 -I recs.py TRI_DIR OUT
import json, sys
T, OUT = sys.argv[1], sys.argv[2]
def ld(fn):
    raw = json.load(open(T + '/' + fn)); s = raw['p']['v'][0]['p']['v'][0]['s']; return json.loads(json.loads('"' + s + '"'))
A = ld('fn_d88d30b9.json'); B = ld('fn_9d548caf.json')
CAT = ['Shliach', 'Merkos Shlichus', 'Tanya Printing', 'Letters', 'Chabad Center', '?', 'Where the Rebbe was']
st = A['strings']; S_ = lambda i: st[i] if i >= 0 else None
out = []
for k in range(len(A['rplace'])):
    p = A['rplace'][k]
    out.append(dict(id=B['ids'][k], title=B['titles'][B['rtitle'][k]], cat=CAT[A['rcat'][k]], year=A['ryear'][k],
                    loc=S_(A['ploc'][p]), city=S_(A['pcity'][p]), country=S_(A['pcountry'][p]), lat=A['plat'][p], lon=A['plng'][p]))
json.dump(out, open(OUT, 'w'), ensure_ascii=False)
import collections
il = [r for r in out if r['country'] == 'Israel']
print(len(out), 'records;', len(il), 'in Israel', collections.Counter(r['cat'] for r in il).most_common())
