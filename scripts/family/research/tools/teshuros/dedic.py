# The dedication page of a teshura: the family writing out their own departed.
#
# "לעילוי נשמת ר' שמואל ע"ה בהרה"ח ר' חיים הלל ע"ה נפטר י"ב מרחשון ה'תשע"ה, זוגתו מרת בתי' ע"ה בת
# הרה"ח ר' בן ציון ע"ה" - in one line: a man, his father, the day he passed, his wife and her father.
# That is the whole shape the tree wants, and the family name comes free from the booklet itself.
#
# Of 607 such lines, 67 carry both a father and a passing, 147 one of the two, and the rest are the
# phrase standing alone in a sentence, which is nothing. The yahrtzeit lines were looked at the same
# way and left alone: 687 of 1,862 are a Rebbe or a famous tzaddik whose day the tree knows already.
#
#   python3 -I dedic.py DIR_OF_TEXT > dedic.json
import re,os,sys,json,collections
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'body.py'),encoding='utf8').read(); src=src[:src.index("D=sys.argv[1]")]
g={'__name__':'body'}; exec(compile(src,'body','exec'),g)
clean,fwd,ok=g['clean'],g['fwd'],g['ok']
H='\u05d0-\u05ea'
LE=re.compile(r'\u05dc\u05e2\u05d9\u05dc\u05d5\u05d9 \u05e0\u05e9\u05de[\u05ea\u05d4\u05dd]\S*|\u05dc\u05e2["\u05f4]\u05e0|\u05dc\u05d6\u05db\u05e8\u05d5\u05df \u05e2\u05d5\u05dc\u05dd')
OF=re.compile(r'\s(?:\u05d1\u05df|\u05d1\u05ea|\u05d1\u05d4\u05e8\u05d4["\u05f4]\u05d7|\u05d1\u05d4\u05e8\u05d4["\u05f4]\u05ea|\u05d1\u05d4\u05e8\u05d1|\u05d1\u05e8\u05e8?\')\s')
NIF=re.compile(r'\u05e0\u05e4\u05d8\u05e8\u05d4?|\u05e0\u05dc\u05d1["\u05f4]\u05e2|\u05d4\u05e1\u05ea\u05dc\u05e7\u05d4?')
WIFE=re.compile(r'\u05d6\u05d5\u05d2\u05ea\u05d5|\u05d0\u05e9\u05ea\u05d5|\u05d5\u05d6\u05d5\u05d2\u05ea\u05d5')
MONTH=r'(?:\u05ea\u05e9\u05e8\u05d9|\u05de\u05e8\u05d7\u05e9\u05d5\u05df|\u05d7\u05e9\u05d5\u05df|\u05db\u05e1\u05dc\u05d5|\u05d8\u05d1\u05ea|\u05e9\u05d1\u05d8|\u05d0\u05d3\u05e8(?:\s*[\u05d0\u05d1])?|\u05e0\u05d9\u05e1\u05df|\u05d0\u05d9\u05d9\u05e8|\u05e1\u05d9\u05d5\u05d5?\u05df|\u05ea\u05de\u05d5\u05d6|\u05de\u05e0\u05d7\u05dd[- ]?\u05d0\u05d1|\u05d0\u05d1|\u05d0\u05dc\u05d5\u05dc)'
DAY=re.compile(r'([' + H + r']{1,2}["\u05f4\']?)\s+'+MONTH)
YEAR=re.compile(r"(?:\u05d4['\u05f3]?)?\u05ea[\u05e7\u05e8\u05e9\u05ea][\"'\u05f4\u05f3]?["+H+r"][\"'\u05f4\u05f3]?["+H+r"]?")
WHO=re.compile(r"(?:\u05d4?\u05e8\u05d4[\"\u05f4][\u05d7\u05ea\u05d2]|\u05d4\u05e8\u05d1|\u05e8['\u05f3]|\u05de\u05e8\u05ea|\u05d4\u05ea\u05de\u05d9\u05dd|\u05e8\u05d1\u05d9)\s+")
def name(seg):
    m=WHO.search(seg[:70])
    n=fwd(seg[m.end():m.end()+70] if m else seg[:70])
    return n if (ok(n) and len(n.split())>=1) else ''
D=sys.argv[1]; out=[]; c=collections.Counter()
for f in sorted(os.listdir(D)):
    if not f.endswith('.txt'): continue
    t=clean(open(os.path.join(D,f),encoding='utf8',errors='replace').read())
    for m in LE.finditer(t):
        seg=re.sub(r'\s+',' ',t[m.end():m.end()+250])
        who=name(seg)
        if not who: c['no name']+=1; continue
        r={'f':f[:-4],'who':who}
        o=OF.search(seg)
        if o and o.start()>=len(who)-2:     # (the word must come after his name, not inside it)
            fa=name(seg[o.end():o.end()+90])
            if fa and fa!=who: r['father']=fa
        d=NIF.search(seg)
        if d:
            day=DAY.search(seg[d.end():d.end()+60]); yr=YEAR.search(seg[d.end():d.end()+80])
            if day: r['day']=re.sub(r'\s+',' ',day.group(0)).strip()
            # תשרי reads as a year by its letters and is a month: the months are not years
            if yr and re.sub(r"[\"'\u05f4\u05f3]",'',yr.group(0)).lstrip('\u05d4') not in ('\u05ea\u05e9\u05e8\u05d9','\u05ea\u05de\u05d5\u05d6','\u05ea\u05e9\u05e2','\u05ea\u05e8\u05d5\u05e4'):
                r['year']=yr.group(0)
        w=WIFE.search(seg)
        if w:
            wn=name(seg[w.end():w.end()+90])
            if wn: r['wife']=wn
        if len(r)>2: out.append(r); c['taken']+=1
        else: c['name only']+=1
print('dedications read:',sum(c.values()),file=sys.stderr)
for k,v in c.most_common(): print('  %-12s %5d'%(k,v),file=sys.stderr)
print('  with a father :',sum(1 for r in out if 'father' in r),file=sys.stderr)
print('  with a day    :',sum(1 for r in out if 'day' in r),file=sys.stderr)
print('  with a wife   :',sum(1 for r in out if 'wife' in r),file=sys.stderr)
json.dump(out,sys.stdout,ensure_ascii=False)
