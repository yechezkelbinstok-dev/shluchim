# Listings whose own website names the place (a Chabad-ish word and a token of its city or name in the domain, the
# domain used by no other listing checked): its earliest Internet Archive capture vs our year.
import json, re, unicodedata, collections
rows = json.load(open('rows.json'))
fy = json.load(open('/home/user/shetachim/data/founding-years.json'))['centers']
STOP = {'chabad', 'lubavitch', 'of', 'the', 'and', 'jewish', 'center', 'centre', 'community', 'house', 'beth', 'beit', 'bais', 'beis', 'school', 'synagogue', 'congregation', 'for', 'at', 'de', 'la', 'le', 'du', 'des', 'in', 'on', 'new', 'north', 'south', 'east', 'west', 'saint', 'st', 'city', 'chabadorg', 'hebrew', 'jcc', 'young', 'professionals', 'program', 'camp', 'gan', 'israel', 'learning', 'torah'}
def norm(s): return unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
def toks(s): return [t for t in re.split(r'[^a-z]+', norm(s)) if len(t) >= 4 and t not in STOP]
out = collections.defaultdict(list)
for r in rows:
    if not r['wb']: continue
    dom = r['domain'].split('.')[0].replace('-', '')
    tk = set(toks(r['city'].split(',')[0]) + toks(r['name']))
    if not any(t in dom for t in tk): continue
    out[r['kind']].append(r)
for k, v in out.items(): print(k, len(v), collections.Counter(x['conf'] for x in v))
json.dump(out, open('picked.json', 'w'), ensure_ascii=False, indent=0)
