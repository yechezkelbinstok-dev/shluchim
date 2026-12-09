# From col_search.py's results, per listing: the results naming its place (the phrase, or its longest word) with a
# founding cue (new shluchim, set out, opened, founded, dedicated), earliest first; and the earliest result naming the
# place at all (an "existed by" bound). Printed for reading by hand.
import json, re, sys
D = json.load(open(sys.argv[1]))
CUE = re.compile(r'שלוחים חדשים|שלוחה חדשה|שליחים חדשים|זוג שלוחים|יוצאים לשליחות|יצאו לשליחות|יצא לשליחות|נכנסו לשליחות|'
                 r'מצטרפים|הצטרפו|הצטרף|מתמנים|מונו|הגיעו לשליחות|בית חב["\'״]{0,2}ד חדש|בית חב"ד הראשון|לראשונה|נחנך|נחנכה|'
                 r'חנוכת|חנכו|נפתח|נפתחה|פתיחת|הוקם|הוקמה|הקמת|ייסד|ייסדו|יסדו|מקימים|הקימו|שליחות חדשה|נשלחו|נשלח')
out = {}
for i, x in D.items():
    words = [w for w in x['q'].split() if len(w) >= 3]
    key = max(words, key=len) if words else x['q']
    hits, anyhit = [], []
    for r in x['res']:
        t = r['title'] + ' ' + r['snippet']
        if x['q'] in t or (key and key in t):
            anyhit.append(r)
            if CUE.search(t): hits.append(r)
    hits.sort(key=lambda r: r['ym'] or '9'); anyhit.sort(key=lambda r: r['ym'] or '9')
    out[i] = {'name': x['name'], 'he': x['he'], 'q': x['q'], 'listed': x['listed'], 'hits': hits[:3], 'first': anyhit[:1]}
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
n = sum(1 for v in out.values() if v['hits'])
print(len(out), 'listings;', n, 'with a founding-type article;', sum(1 for v in out.values() if v['first']), 'with any article naming the place')
