# Review sheet from col_search2.py results: per listing, the announcement-like hits (surname + a "new shluchim /
# going out / opened" cue), the look-back hits ("לפני 12 שנה", "20 שנות שליחות") and the earliest mention.
#   python3 col_pick2.py <s2.json> <sheet.txt>
import json, re, sys
R = json.load(open(sys.argv[1]))
FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))['dates']
LN = json.load(open('data/hebrew/last-names.json'))
INFO = {}
for f in json.load(open('web/data/centers.geojson'))['features']:
    for c in f['properties'].get('centers') or []:
        INFO[str(c['id'])] = (c, f['properties'].get('country'))
CUE = re.compile(r'שלוחים חדשים|שליח חדש|שלוחה חדשה|זוג שלוחים|יוצאים? לשליחות|יוצאת לשליחות|יצאו לשליחות|יצא לשליחות|יצאו השבוע|מצטרפ|הצטרפו|יקימו|יפתחו|ייסדו|נחנך|חנוכת|פתיחת|נפתח|הוקם|הוקמה|לראשונה|מינוי|מונו|מונה')
BACK = re.compile(r'לפני\s+(\d+|שנה|שנתיים|עשור|כעשור|חצי יובל|יובל)\s*(שנים|שנה)?|(\d+)\s+שנ(?:ות|ים) (?:של )?(?:שליחות|פעילות)|שנת ה-?(\d+)|(\d+) שנה ל|ה-?(\d+) ל(?:הקמת|שליחות|ייסוד)|יובל|עשור ל')
out = []
for i, qs in R.items():
    c, ctry = INFO[i]
    sur = [q.split(' ')[0] for q in qs]
    arts = {}
    for q, a in qs.items():
        for x in a: arts[x['art']] = x
    A = sorted(arts.values(), key=lambda x: x['ym'] or '9999')
    if not A: continue
    ann = [x for x in A if CUE.search(x['title'] + ' ' + x['snip'])]
    back = [x for x in A if BACK.search(x['title'] + ' ' + x['snip'])]
    e = FY.get(i)
    out.append(f"## {i} {ctry} {e['confidence'] if e else '-'} L{LD.get(i)} | {c['name']} | {c.get('nativeName')} | {c.get('city')} | {' '.join(sur)} | n={len(A)} first={A[0]['ym']}")
    for x in ann[:4]:
        out.append(f"  A {x['ym']} {x['art']} {x['title'][:100]} || {x['snip'][:260]}")
    for x in back[:3]:
        if x in ann[:4]: continue
        out.append(f"  B {x['ym']} {x['art']} {x['title'][:100]} || {x['snip'][:260]}")
    if A[0] not in ann[:4] and A[0] not in back[:3]:
        out.append(f"  F {A[0]['ym']} {A[0]['art']} {A[0]['title'][:100]} || {A[0]['snip'][:200]}")
open(sys.argv[2], 'w').write('\n'.join(out))
print(len([l for l in out if l.startswith('##')]))
