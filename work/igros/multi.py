# usage: multi.py  -- runs the TARGETS below over the corpus and prints the earliest hits per target
import json, re, sys
NIK = re.compile('[֑-ׇ]')
R = []
for i in range(4): R += json.load(open(f'/home/user/shetachim/.cache/rebbesletters/corpus/shard{i}.json'))
R = [r for r in R if r.get('l') in ('he', 'yi') and str(r.get('y', '')).isdigit()]
for r in R: r['T'] = NIK.sub('', r['b']) + ' FN: ' + NIK.sub('', r.get('f') or '')
T = json.load(open(sys.argv[1]))
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 4
for name, pat in T.items():
    p = re.compile(pat); hits = []
    for r in R:
        m = p.search(r['T'])
        if m: hits.append((int(r['y']), r.get('v') or 0, r['n'], r['d'][:28], r['T'][max(0, m.start() - 150): m.end() + 150].replace('\n', ' ')))
    hits.sort(key=lambda h: (h[0], h[1]))
    print('#####', name, len(hits))
    for h in hits[:mx]: print(' ', h[0], h[1], h[2], h[3], '::', h[4])
