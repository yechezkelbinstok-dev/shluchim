# Compact review sheet from col_search2.py results: only hits with the shliach's surname and a strong cue
# (new shluchim / going out / joining / will open / dedicated / "N years ago" / anniversary).
#   python3 col_sheet.py <s2.json> [skip-ids-file]
import json, re, sys
R = json.load(open(sys.argv[1]))
skip = set(open(sys.argv[2]).read().split()) if len(sys.argv) > 2 else set()
FY = json.load(open('data/founding-years.json'))['centers']; LD = json.load(open('data/chabad-listing-dates.json'))['dates']
INFO = {}
for f in json.load(open('web/data/centers.geojson'))['features']:
    for c in f['properties'].get('centers') or []: INFO[str(c['id'])] = (c, f['properties'].get('country'))
STRONG = re.compile(r'שלוחים חדשים|שליח חדש|שלוחה חדשה|זוג שלוחים|משפחת שלוחים|יוצאים? (?:ל|ב)שליחות|יוצאת (?:ל|ב)שליחות|יצאו (?:ל|ב)שליחות|יצא (?:ל|ב)שליחות|יצאו השבוע|מצטרפ\S* ל(?:צבא|שלוחי|משפחת השלוחים)|הצטרפו ל(?:צבא|שלוחי)|יקימו|יפתחו|ייסדו|נחנך בית|חנוכת בית חב|פתיחת בית חב|נפתח בית חב|הוקם בית חב|בית חב"ד חדש|בית חב"ד ראשון|לפני \d+ שנ|\d+ שנות שליחות|\d+ שנה לשליחות|\d+ שנים לשליחות|\d+ שנה להקמת|שנה ה-?\d+ ל|יובל לבית|יובל לשליחות|עשור לבית|עשור לשליחות|חצי יובל|לראשונה')
WED = re.compile(r'חתונ|ווארט|אירוסי|נפטר|לוויה|ברוך דיין|בר מצו|תספורת|שבע ברכות')
for i, qs in R.items():
    if i in skip: continue
    c, k = INFO[i]; sur = [q.split(' ')[0] for q in qs]
    arts = {}
    for q, a in qs.items():
        for x in a: arts[x['art']] = x
    A = sorted(arts.values(), key=lambda x: x['ym'] or '9999')
    hits = [x for x in A if STRONG.search(x['title'] + ' ' + x['snip']) and not WED.search(x['title'])
            and any(s in x['title'] + ' ' + x['snip'] for s in sur)]
    if not hits: continue
    e = FY.get(i)
    print(f"## {i} {k} {e['confidence'] if e else '-'} L{LD.get(i)} | {c['name']} | {c.get('nativeName')} | {c.get('city')} | {' '.join(sur)} | n={len(A)} first={A[0]['ym'] if A else None}")
    for x in hits[:4]:
        print(f"  {x['ym']} {x['art']} {x['title'][:90]} || {x['snip'][:230]}")
