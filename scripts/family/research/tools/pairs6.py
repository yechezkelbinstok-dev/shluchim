# pairs6.py FILE : of pairs4's rank-9 list, those that complete each other (one with parents, one with a wife/children) and whose notes name the same place or post
import re,sys,json
S=set('הרב של עם רבי ורב בן בת חתן נשוי אשתו רעייתו רעיית שליח הרבי משלוחי שלוחי מנהל בית חבד הר ישיבת בישיבת ישיבה בישיבה תומכי תמימים ומנהל ראש ומשפיע משפיע קהילת מגיד שיעור שלוחים שליחת ורעייתו בעיר לשעבר כיום היום ניו יורק מוסדות אנש לבית מרת בנו בתו זל עה נפטר נפטרה נולד נולדה שליט״א ארצות הברית ישראל שניאור זלמן מנחם מענדל יוסף יצחק שלום דובער לוי תמימים חסידי ליובאוויטש ברחבי הארץ במרכז בצפון ממייסדי חבר אדמור כק המשיח מלך בשכונת שכונת לשכונת'.split())
t=open(sys.argv[1]).read().split('\n')
bl=[];cur=None
for l in t:
    m=re.match(r'^(-?-?\d+)/(\d+) (#\S+|=\S+) (.*)',l)
    if m: cur=[m.group(1),m.group(2),m.group(3),m.group(4)]; continue
    m=re.match(r'^   (#\S+|=\S+) (.*)',l)
    if m and cur: bl.append((*cur,m.group(1),m.group(2)));cur=None
def notes(x):
    n=re.findall(r'(?:son|dau|sil|bro|sis|dil)·([^|‖/]*)',x)
    w=set()
    for s in n:
        s=re.sub(r'["״\'׳]','',s)
        for y in re.findall(r'[א-ת]{2,}',s):
            for z in (y,y[1:] if y[0] in 'בלומהש' and len(y)>3 else y): 
                if z not in S and len(z)>2: w.add(z)
    return w
def nm(x): return set(re.findall(r'[א-ת]{2,}',re.sub(r'["״\'׳]','',(re.search(r'\[(.*?)\]',x) or [0,''])[1])))
out=[]
for sc,k,a,ta,b,tb in bl:
    A,B=notes(ta)-nm(ta)-nm(tb),notes(tb)-nm(ta)-nm(tb)
    o=A&B
    if o: out.append((int(sc.replace('--','')) if not sc.startswith('--') else 9,sc,k,a,ta,b,tb,o))
print(len(bl),len(out))
for sc,s0,k,a,ta,b,tb,o in out:
    f=lambda x:re.sub(r'\s+',' ',x)[:int(sys.argv[2]) if len(sys.argv)>2 else 200]
    print(s0+'/'+k,a[1:],b[1:],' '.join(o));print('  ',f(ta));print('  ',f(tb))
