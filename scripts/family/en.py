import json,re,collections,sys
S=__import__('os').environ.get('FAM','/home/user/shluchim/work/family')+'/'; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from names import *
import difflib
W='/home/user/shluchim/'
H=json.load(open(W+'web/data/he.json')); HF,HL=H['first'],H['last']
G=json.load(open(W+'web/data/centers.geojson'))['features']
cF=collections.Counter(); cL=collections.Counter(); neeL={}
FT=re.compile(r"^((Rabbi|Reb|Rav|HaRav|Dr\.|Mr\.|R'|Hamohel|Mohel)\s+)+")
for f in G:
    for c in f['properties']['centers']:
        for p in c.get('personnel') or []:
            for w in (p.get('firstName') or '').replace('.','').split(): cF[w]+=1
            for w in FT.sub('',p.get('father') or '').split()[:-1]: cF[w]+=.5
            cL[(p.get('lastName') or '').strip()]+=1
            if p.get('nee'): cL[p['nee']]+=.5
            if p.get('nee') and p.get('neeHe'): neeL[p['nee']]=p['neeHe']
bF=collections.defaultdict(collections.Counter); xF=collections.defaultdict(collections.Counter)
for e,h in HF.items():
    if len(cl(h))>1: xF[cl(h)][e]+=cF[e]+.01; bF[base(cl(h))][e]+=cF[e]+.01
xL=collections.defaultdict(collections.Counter); sL=collections.defaultdict(list)
for d in(HL,neeL):
    for e,h in d.items(): xL[cl(h)][e]=cL[e]+.01
for h in xL:
    for s in skel(h): sL[s].append(h)
# the full names, spelled as the map mostly spells them
FIX={'אביב':'Aviv','ירון':'Yaron','זרח':'Zerach','עמית':'Amit','דוב':'Dov','יודא':'Yuda','ר':'','דוב בער':'Dovber','שלום דובער':'Sholom Dovber','דובער':'Dovber','שלום':'Sholom','שניאור':'Schneur','מנדל':'Mendel','הלוי':'Halevi','אדמו"ר':'','אייזיק':'Isaac','אברהם':'Avrohom','משה':'Moshe','מרדכי':'Mordechai','ליב':'Leib','לייב':'Leib','ברוך':'Boruch','יעקב':'Yaakov','דוד':'Dovid','שלמה':'Shlomo','שמעון':'Shimon','ראובן':'Reuven','נחום':'Nochum','יצחק':'Yitzchok','יוסף':'Yosef','אהרן':'Aharon','אהרון':'Aharon','חיה':'Chaya','חנה':'Chana','רחל':'Rochel','שרה':'Sarah','יהודה':'Yehuda','ישראל':'Yisroel','צבי':'Tzvi','חיים':'Chaim','אלעזר':'Elazar','אליעזר':'Eliezer','זאב':'Zev','דב':'Dov','זלמן':'Zalman','יקותיאל':'Yekusiel','ישעיה':'Yeshaya','ישעיהו':'Yeshayahu','יחזקאל':'Yechezkel','מאיר':'Meir','אברהם':'Avrohom','אלתר':'Alter','זונדל':'Zundel','גרשום':'Gershom','לוי':'Levi','זיסקינד':'Zisskind','מוניש':'Munish','יששכר':'Yissochor','ישכר':'Yissochor','בנציון':'Bentzion','גדעון':'Gidon','משולם':'Meshulam','העניך':'Henich','הענאך':'Henoch','טודרוס':'Todros','קאפיל':'Kopel','קהת':'Kehos','לעמיל':'Lemel','מאניש':'Monish','זוסיא':'Zusia','לייבוש':'Leibush','שמעלקא':'Shmelke','פתחיה':'Pesachya','שכנא':'Shachna','ישבעם':'Yeshavam','ליבר':'Lieber','ישועה':'Yeshua','העשיל':'Heschel','פייוויש':'Feivish','פייוויל':'Feivel','גרונם':'Grunem','אביגדור':'Avigdor','עוזיהו':'Uziyahu','לימא':'Lima','הרמן':'Herman','מנפרד':'Manfred','זאבי':'Zevi','חנניה':'Chananya','שבתי':'Shabsi','נתן':'Nosson','נטע':'Notte','נפתלי':'Naftoli','בנימין':'Binyomin','רפאל':'Refoel','מתתיהו':'Mattisyahu','יונתן':'Yonasan','ירמיהו':'Yirmiyahu','ירמיה':'Yirmiya','נחמיה':'Nechemia','בנימיני':'Binyamini','אריה':'Aryeh','מיכל':'Michel','יחיאל':'Yechiel','שמריהו':'Shmaryahu','שמחה':'Simcha','אהרון':'Aharon','בצלאל':'Betzalel','עזריאל':'Azriel','איסר':'Isser','זושא':'Zushe','יואל':'Yoel','נח':'Noach','מנחם':'Menachem','מענדל':'Mendel','שאול':'Shaul','אפרים':'Efraim','יהושע':'Yehoshua','יקותיאל':'Yekusiel','חנוך':'Chanoch','פנחס':'Pinchas','פינחס':'Pinchas','גרשון':'Gershon','הלל':'Hillel','הירש':'Hirsh','הערש':'Hersh','וולף':'Volf','קלמן':'Kalman','קלונימוס':'Kalonymus','עקיבא':'Akiva','אשר':'Asher','גד':'Gad','זכריה':'Zecharia','עמרם':'Amram','מיכאל':'Michoel','גבריאל':'Gavriel','יעקבוב':'Yakobov','מאיר':'Meir','ברוך':'Boruch','אליהו':'Eliyahu','אליה':'Eliyahu','חזקיהו':'Chizkiyahu','ניסן':'Nissan','שניאור זלמן':'Schneur Zalman','יחזקאל':'Yechezkel'}
TR={'ב':'b','ג':'g','ד':'d','ה':'h','ז':'z','ח':'ch','ט':'t','י':'i','כ':'ch','ך':'ch','ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ס':'s','ע':'e','פ':'p','ף':'f','צ':'tz','ץ':'tz','ק':'k','ר':'r','ש':'sh','ת':'s','ו':'o','א':'a'}
def translit(w):
    w=cl(w); w=w.replace('יי','Y').replace('וו','V'); o=''
    for i,c in enumerate(w):
        if c=='Y': o+='ei'
        elif c=='V': o+='v'
        elif c=='י' and i==0: o+='y'
        elif c=='י' and w[i-1:i] in('ו',): o+='i'
        elif c=='ה' and i==len(w)-1: o+='a'
        elif c=='א' and i==len(w)-1: o+='a'
        elif c=='כ' and i==0: o+='k'
        else: o+=TR.get(c,'')
    return (o[:1].upper()+o[1:])
LFIX={'אביב':'Aviv','ירון':'Yaron','זרח':'Zerach','עמית':'Amit','ברוומן':'Bravman','יעקובוב':'Yakobov','מושקוביץ':'Moshkovitz','קדוש':'Kadosh','קוזין':'Kuzin','קנייבסקי':'Kanievsky','שפרינגר':'Springer','תקווה':'Tikva','צירקוס':'Tzirkus','אלורו':'Aloro','תעיזי':'Taizi','אזדבא':'Azdaba','ברכהן':'Barkahn','רוט':'Roth','שניידר':'Schneider','שרון':'Sharon','חסדן':'Chasdan','פינקל':'Finkel','סילברברג':'Silverberg','שקלאר':'Shklar','זיגלבוים':'Zigelboim','מאראזאוו':'Morozov','דבורצן':'Dvortzin','ראנס':'Rance','קוראטין':'Koratin','זיידה':'Zeide','כפיף':'Kafif','יוספין':'Yusevin','שוויכה':'Chouicha','לנצנר':'Lanzner','אסיסקוביץ':'Asiskovitch','גנדל':'Gandel','רייך':'Reich','סטאק':'Stock','ציפל':'Zippel','צימנט':'Tziment','וינקלר':'Winkler','זליגמן':'Seligman','צייגר':'Zeiger','יעיש':'Yaish','שירה':'Shira','הגר':'Hager','שטדלר':'Stadler','קרוגליאק':'Krugliak','מינקאוויטש':'Minkowitz','כהנסון':'Kahanson','קאפעלושניק':'Kapelushnik','זהבי':'Zehavi','מוחרר':'Mocharer','ליכט':'Licht','קונסון':'Kunson','ניסילעוויטש':'Nisilevitz','נחמנסון':'Nachmanson'}
miss=collections.Counter()
def eword(w):
    c=cl(w)
    if c in FIX: return FIX[c]
    if c in xF: return xF[c].most_common(1)[0][0]
    b=base(c)
    if b in bF: return bF[b].most_common(1)[0][0]
    return None
def efirst(h):
    out=[]; ok=True
    for w in cl(h).split():
        if w in('הלוי','הכהן'): continue
        e=eword(w)
        if e is None: miss[('F',w)]+=1; e=translit(w); ok=False
        if e: out.append(e)
    return ' '.join(out),ok
def elast(h,prefer=()):
    c=cl(h)
    for p in prefer:
        if p and (skel(HL.get(p) or neeL.get(p) or '')&skel(c)): return p,True
    if c in LFIX: return LFIX[c],True
    if c in xL: return xL[c].most_common(1)[0][0],True
    best=[]
    for s in skel(c):
        for h2 in sL.get(s,()):
            r=difflib.SequenceMatcher(None,c.replace('וו','ו').replace('יי','י'),h2.replace('וו','ו').replace('יי','י')).ratio()
            if r>=.72: best.append((round(r,1),max(xL[h2].values()),xL[h2].most_common(1)[0][0]))
    if best: return max(best)[2],True
    if len(c.split())>1:
        a=[elast(x) for x in c.split()]; 
        if all(x[1] for x in a): return ' '.join(x[0] for x in a),True
    miss[('L',c)]+=1; return translit(c),False
