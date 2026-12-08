import json, sys, re
R = {}
for i in range(4):
    for r in json.load(open(f'/home/user/shetachim/.cache/rebbesletters/corpus/shard{i}.json')): R[r['i']] = r; R[(str(r.get('v')), r.get('n'))] = r
NIK = re.compile('[֑-ׇ]')
n = int(sys.argv[1]) if sys.argv[1].isdigit() and len(sys.argv[1]) < 5 else 1500
for a in sys.argv[2:] if n != 1500 else sys.argv[1:]:
    r = R.get(a) or R.get(tuple(a.split(':')))
    if not r: print('?', a); continue
    print('#', r['v'], r['n'], r['y'], r['d'], 'id', r['i']); print(NIK.sub('', r['b'])[:n]); print('FN:', r['f'][:700]); print()
