import json, re, sys, collections
sys.path.insert(0, '/home/user/shetachim/work/igros'); from places import P
R = []
for i in range(4): R += json.load(open(f'/home/user/shetachim/.cache/rebbesletters/corpus/shard{i}.json'))
R = [r for r in R if r.get('l') in ('he', 'yi') and str(r.get('y', '')).isdigit()]
NIK = re.compile('[\u0591-\u05C7]')
for r in R: r['b'] = NIK.sub('', r['b'])
OPEN = re.compile(r'פתיחת|נפתח[הו]?|יפתח|תפתח|לפתוח|ייסוד|יסוד ה|יסודו|יסודה|נוסד[הו]?|הוסד|הקמת|להקים|הוקמ|הנחת[ -]אבן|אבן[ -]הפינה|חנוכת[ -]ה|מוסד חדש|סניף חדש|קביעת מקום|הבנין החדש|רכישת|קני[ית]ת ה?בנין|יסודתה|נתייסד|שנתייסד|נתיסד|עפענונג|געגרינדעט|גרינדונג|אייגענעם געביידע|ערעפענט|עפענען')
out = collections.defaultdict(list)
CP = {k: re.compile(v) for k, v in P.items()}
for r in R:
    b = r['b']; i = b.find('שלום וברכה'); 
    if i < 0 or i > 700: i = b.find('ברכה ושלום')
    head = b[:i] if 0 <= i < 700 else b[:200]
    body = b[i:] if i >= 0 else b
    for k, c in CP.items():
        inh = bool(c.search(head))
        near = []
        for m in c.finditer(body):
            s = body[max(0, m.start() - 160): m.end() + 160]
            if OPEN.search(s): near.append(s.replace('\n', ' '))
        if inh or near:
            out[k].append(dict(i=r['i'], y=int(r['y']), v=r['v'], n=r['n'], d=r['d'], head=re.sub(r'\s*\n\s*', ' | ', head.strip())[:260], inh=inh, near=near[:3], f=r.get('f', '')[:400]))
json.dump(out, open('/home/user/shetachim/work/igros/byplace.json', 'w'), ensure_ascii=False)
for k in P: print(k, len(out.get(k, [])), sum(1 for x in out.get(k, []) if x['inh']), sum(1 for x in out.get(k, []) if x['near']))
