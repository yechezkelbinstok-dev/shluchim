import json,re,collections
d=json.load(open('/home/user/shluchim/web/data/family.json')); P=d['p']
bad=set('נהרג ביחד נפטר נפטרה אשת אשתו בן בת הרב הרבנית לבית של עם שליח שלוחי שלוח מנהל רב גר גרה וועד בנו בתו חתנו שנפטר נספה נספו ילד ילדה ילדים בצעירותו בצעירותה משלוחי תושב מתושבי נולד נולדה זיווג ראשון שני כיום לשעבר ומנהל איש אחיו אחותו אחי גיסו דודו נכד נכדת אלמנת גרושת עוד ועוד הי"ד ע"ה ז"ל שיחי תחי בעל בעלה מחבר סופר עורך מלמד שוחט מרת'.split())
W=collections.Counter()
for p in P:
    for w in (p['n'][0] or '').split(): W[w]+=1
n=0
for i,p in enumerate(P):
    e,h=p['n'][0] or '',p['n'][1] or ''
    hw=[w.strip('.,()') for w in h.split()]
    r=[]
    if set(hw)&bad: r.append('HE '+' '.join(set(hw)&bad))
    for w in e.split():
        if W[w]<=2 and len(w)>2 and not re.search('[aeiouyAEIOUY]',w): r.append('novowel '+w)
        if re.search(r'[bcdfghjklmnpqrstvwxz]{5}',w.lower()) and W[w]<=2 and not re.search('ntz|tsch|chtsh|rnsch|schr|ldsch|htst|chtm|rsch|chst',w.lower()): r.append('cluster '+w)
    if re.search(r'[\d(){}\[\]|=:;/]',e+h): r.append('sign')
    if len(e.split())>5: r.append('long')
    if r and not (len(e.split())>1 and set(r)=={'HE'}):
        n+=1; print('#%d %s / %s | %s | %s'%(i,e,h,';'.join(r),('A' if p.get('a') else '')+(' <'+' & '.join(P[q]['n'][0] for q in p.get('p') or [] if q is not None and q>=0))))
print(n)
