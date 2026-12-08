# Pick the Rebbe's letters (Igros Kodesh, rebbesletters.com corpus in .cache/rebbesletters/corpus) that are addressed to an
# institution or speak of an opening / founding / cornerstone / dedication.  -> work/igros/candidates.json
import json, re, collections, os
R = []
for i in range(4): R += json.load(open(f'/home/user/shetachim/.cache/rebbesletters/corpus/shard{i}.json'))
INST = re.compile(r'הנהלת|ישיב[תה]|מוסד|בי(?:ת|ה")\s?ה?ספר|ביה"ס|ת"ת|תלמוד[- ]תורה|בית רבקה|בית חנה|אהלי (?:תורה|יוסף יצחק|יו"י)|צעירי אגו"?ד|צא"ח|אגודת חב"ד|אגו"ח|כולל|רשת|מרכז|כפר חב"ד|כפר-חב"ד|נחלת הר|ועד|מכון|קרן|בית חב"ד|בית ליובאוויטש|גן ישראל|מחנה|ליובאוויטש|Yeshiva|School|Lubavitch')
OPEN = re.compile(r'פתיחת|נפתח[הו]?|יפתח|תפתח|לפתוח|ייסוד|יסוד ה|יסודו|יסודה|נוסד[הו]?|הוסד|הקמת|הנחת אבן|אבן הפינה|חנוכת ה|חנוכת-ה|חגיגת הפתיחה|מוסד חדש|סניף חדש|התיישב|השתקע|קביעת מקום|לקבוע מקום|הדירה החדשה|הבנין החדש|רכישת|קני[ית]ת ה?בנין|עלייתם לגור|עבר(?:ו)? לגור|לשליחות|שליחותו|ל"שליחות"')
out = []
for r in R:
    if r.get('l') not in ('he', 'yi') or not str(r.get('y', '')).isdigit(): continue
    y = int(r['y'])
    if y < 5705: continue
    b = r.get('b') or ''
    i = b.find('שלום וברכה'); head = b[:i] if 0 <= i < 600 else b[:250]
    body = b[i:] if i >= 0 else b
    inst = bool(INST.search(head))
    opn = OPEN.findall(body)
    if inst or opn:
        out.append(dict(i=r['i'], v=r.get('v'), n=r.get('n'), y=y, d=r.get('d'), head=re.sub(r'\s*\n\s*', ' | ', head.strip())[:300],
                        inst=inst, open=sorted(set(opn)), f=(r.get('f') or '')[:600], b=b))
json.dump(out, open('/home/user/shetachim/work/igros/candidates.json', 'w'), ensure_ascii=False)
c = collections.Counter((o['y'] // 1 if o['y'] < 5711 else 5711 + ((o['y'] - 5711) // 5) * 5, o['inst'], bool(o['open'])) for o in out)
print(len(out), 'candidates')
for k in sorted(c): print(k, c[k])
