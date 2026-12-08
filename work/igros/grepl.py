# usage: grepl.py REGEX [maxhits] -> earliest letters (by year, volume order) whose text matches, with context
import json, sys, re
NIK = re.compile('[֑-ׇ]')
R = []
for i in range(4): R += json.load(open(f'/home/user/shetachim/.cache/rebbesletters/corpus/shard{i}.json'))
R = [r for r in R if r.get('l') in ('he', 'yi') and str(r.get('y', '')).isdigit()]
pat = re.compile(sys.argv[1]); mx = int(sys.argv[2]) if len(sys.argv) > 2 else 8
hits = []
for r in R:
    b = NIK.sub('', r['b']) + ' FN: ' + NIK.sub('', r.get('f') or '')
    m = pat.search(b)
    if m: hits.append((int(r['y']), r.get('v') or 0, r['n'], r['d'], b[max(0, m.start() - 130): m.end() + 170].replace('\n', ' ')))
hits.sort(key=lambda h: (h[0], h[1]))
print(len(hits), 'hits')
for h in hits[:mx]: print(h[0], h[1], h[2], h[3][:32], '::', h[4]); print()
