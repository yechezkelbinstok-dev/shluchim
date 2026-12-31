# the names the speller only guesses at (keep2.py's children, known by name alone), as the English Chabadpedia spells them:
# in the English of the article the name stands in. Writes english.json: {last: {Hebrew: English}, first: {...}}
import json,re,os,csv,collections,difflib,sys
import keep2 as k2
from keep2 import *
CB='/home/user/chabadpedia/'
rd=lambda f:csv.DictReader(open(CB+f,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE)
EP={r['title']:r['path'] for r in rd('en/index.tsv')} if 'title' in next(rd('en/index.tsv')) else {}
if not EP: print(next(rd('en/index.tsv')),next(rd('en/hebrew.tsv'))); sys.exit()
hp=next(rd('en/hebrew.tsv')); ek,hk=[k for k in hp if 'en' in k.lower() or 'title' in k.lower()][0],[k for k in hp if 'he' in k.lower()][0]
nq=lambda s:s.replace('״','"').replace('׳',"'").replace('_',' ').strip()
H2E={nq(r[hk]):r[ek] for r in rd('en/hebrew.tsv')}
HC=str.maketrans({'ב':'b','ו':'','ג':'g','ד':'t','ט':'t','ת':'t','ק':'k','כ':'k','ך':'k','ח':'k','ס':'s','ש':'s','ז':'s','צ':'s','ץ':'s','פ':'p','ף':'p','ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ר':'r','א':'','ה':'','ע':'','י':'',"'":'','"':'','-':'',' ':''})
hs=lambda w:re.sub(r'(.)\1+',r'\1',w.replace('וו','ב').replace('דזש','ג').replace("ג'",'ג').replace('טש','ס').replace("צ'",'ס').translate(HC))
def es(w):
    w=w.lower(); w=re.sub('tsch|tch|tz|ts|sch|sh|zh','s',w); w=re.sub('ck|kh|ch|q|c|x|k','k',w); w=w.replace('ph','p').replace('f','p').replace('v','b').replace('w','b').replace('j','g').replace('z','s').replace('d','t')
    return re.sub(r'(.)\1+',r'\1',re.sub(r"[^bgtkslmnprx]",'',w))
T={}
def text(i):
    a=X[i].get('art')
    if a not in T:
        e=H2E.get(nq(a or '')); p=EP.get(e) if e else None
        t=open(CB+(p if p.startswith('en/') else 'en/'+p),encoding='utf8').read() if p else ''
        T[a]=set(re.findall(r"\b[A-Z][a-z]+(?:['’][a-z]+)?(?:-[A-Z][a-z]+)?\b",re.sub(r'\[\[(?:Category|File):.*?\]\]','',t)))
    return T[a]
def near(i):
    # the articles round him: his own family's, else his grandfather's, and on up
    q,seen=[i],{i}
    for _ in range(5):
        n=[]
        for a in q:
            for z in SP[a]|{tp(X[a][k]) for k in('pf','pm') if X[a][k] is not None}:
                if z not in seen: seen.add(z); n.append(z)
        for z in q+n:
            if X[z].get('art'): yield z
        q=n
L=collections.defaultdict(collections.Counter); F=collections.defaultdict(collections.Counter); need=[collections.Counter(),collections.Counter()]
for i in K:
    if X[i]['mp'] or not X[i].get('he') or i in SPEC or X[i].get('own'): continue
    f,l=split(X[i]['he'],X[i]['f']); W=set()
    for q in near(i): W|=text(q)
    for w,D,n,g in [(l,L,0,elname(l) if l else ('',True))]+[(w,F,1,ename(w,X[i]['f'])) for w in f.split()]:
        if not w or g[1]: continue
        need[n][w]+=1; s=hs(w)
        if len(s)<2: continue
        c=[z for z in W if es(z)==s]
        if c: D[w][max(c,key=lambda z:difflib.SequenceMatcher(None,z.lower(),g[0].lower()).ratio())]+=1
# (words of that sentence that aren't the name)
for w in 'אוקינאו איזאק אןאקי אפיון גקס הירשס הרוסי ווהלהל וינד ויסוצקי וישנייה זייצעף זכאי טוביא יוזוק יוליוס ליבערזאהן מארשא מהאמיל ממהליב ממוצע מריאין מריגא ניטקי סטארפער סייבאל פילדלפיה פני קנווסר קרקוב שטראה שלמן תאילנד אוסטרליה חברון מאס ביתר'.split(): L.pop(w,None)
for w in 'בית ויטלי הענטשא הפרופסור התמים טבע ילתא רבי נישאה עמישר שירת ששרד המגיד לוד מחי נתאי נעקא אייזיל ריסל מייקל ידון'.split(): F.pop(w,None)
HL_='''אןאקי Anaki|אבינו Avinu|גקס Jacks|הירשס Hirsch|וינד Wind|ויסוצקי Vysotzky|זכאי Zakai|ליבערזאהן Lieberson|מארשא of Marsha|מהאמיל of Homel|מאס Moss|ממוצע Memutza|פני Penny|שלמן Shulman|אוקינאו Okunov|ווהלהל Wahlhaus|יוליוס Julius|סייבאל Seibel|סטארפער Storfer|עזאגווי Azagui|עיזאגווי Azagui|איזאגווי Azagui|מפאלעצק of Polotzk|פולאצק Polotzk|בארט Bart|מלובאטש of Lubavitch|מטשימישליע of Chmishli|מבאברויסק of Bobruisk|דבראשוילי Davrashvili|ורדיגר Verdiger|ריטשלער Ritshler|פרויכטוואנגר Feuchtwanger|שנברון Schonbrun|שטיסקינד Shtiskind|האלן Hallen|שעיו Shayo|חוטר Choter|לנדמן Landman|זוכרמן Zuckerman|רוכורגר Rochwarger|קלצקו Klatzko|מאשלג of Ashlag|ווצרשנסקי Vecherashansky|שיקלר Shikler|מראשון of Rishon|מזוואניץ of Zvanitz|מאדזור Madzor|לבילב Levilev|בעקהאפער Beckhofer|קראזניאנסקי Krasnjansky|מורגנשטיין Morgenstern|עוז Oz|קראסנאלוקער Krasnolucker|טיקוצקי Tikotzky|דעלעקוביץ Delekovitz|מויטעבסק of Vitebsk|מויטבסק of Vitebsk|בוקסבוים Buxbaum|בקנינגסבורג of Koenigsberg|בריכטר Brichter|מלעפלע of Lepel|רודקינסון Rodkinson|גנסבורג Gansburg|הייז Hayes|גוזף Joseph|ואלינרוד Wallinrod|מויזניץ of Vizhnitz|מסאסוב of Sasov|מנקולייב of Nikolayev|חסקל Haskel|מווילקאמיר of Vilkomir|מהורודוק of Horodok|בירידג Beridge|סאסיע Sassie|בוקשפן Bookspan|לינדר Linder|מבאריסאוו of Borisov|פלצינסקי Paltzinsky|מקס Max|מצרקס of Cherkas|מגורליץ of Gorlitz|מקלינקוביץ of Klinkovitz|פודרבינק Poderbinik|מזוועהיל of Zvhil|איטצינגר Itzinger|טויטו Touitou|שורקין Shurkin|מילצן Miltzin|קומיסארוף Komisaroff|קליבאנוף Klibanoff|לוענביין Loewenbein|נודל Nudel|אורבש Orbach|מרילשוילי Mirilashvili|בקר Becker|עוזאי Uzai|וסנר Wosner|ויסנשטרן Wissenstern|ריבאלצנקו Rybalchenko|בלאושטיין Blaustein|מדיסנה of Disna|מצשקניב of Chashnik|אללי Allali|ולדימיר Vladimir|אייזיקס Isaacs|וורצוב Vorotzov|בריזמאן Brizman|עדלשטיין Edelstein|מקאריץ of Koretz|מקריסלוויץ of Krislavitz|ראגוצקי Rogotsky|לויאשוילי Loyashvili|אלטשולער Altschuler|סיסרו Cicero|קרוגליאקוב Krugliakov|זיסו Zissu|מצורטקוב of Chortkov|מהוסיאטין of Husiatyn|חגבי Chagvi|ינובר Yanover|מושיוף Moshiyov|פוטליק Potlik|משקלאוו of Shklov|קוסובסקי Kosovsky|וקסמן Waxman|לאמזער Lamzer|צרנאוחוב Chernauchov|מקרעמנטשוג of Kremenchug|מקורניץ of Kurenitz|ווייסלער Weisler|ונסובר Vansover|פלונצק Plontchek|וינלנד Vineland|גודלשטיין Goldstein|זיס Zis|ליפקינד Lipkind|פורגס Porges|קלעצי Kletzy|פרוביין Prubin|קרפנשיף Karpenshif|גולשמידט Goldschmidt|גולשמיד Goldshmid|בודנשטיין Bodenstein|אדולף Adolf|אובצקיס Ovtzkis|מהורודנא of Horodna|ברנזון Berenson|קלאפמן Klapman|סולוביוב Soloviov|וינבלט Weinblatt|האס Haas|מנעוול of Nevel|בוטויניקוב Botvinikov|דוידזון Davidson|קטשוילי Katashvili|גולובנציץ Golovenchitz|מקשאנוב of Kashanov|לפבקיבקר Levkivker|מעלער Meller|מברדיטשוב of Berditchev|יעקובזון Yaakobzon|מרודניק of Rudnik|מקראקא of Cracow|מצאנז of Sanz|וקסלמן Wechselman|טילמן Tillman|מראצפרט of Ratzfert|מרוביזעוויץ of Rubezhevitch|מאלין Malin|דזייקאבס Jacobs|שלו Shalev|הנאו Hanau|ירט Yerett|זוכטר Zuchter|בנהר Banhar|חנוכה Hanoka|מוליז Molies|דוח Doch|מרינברג Marinberg|לנדוברג Landoberg|מווארנאוויצא of Voronovitza|מקרוילע of Krula|מלאובה of Loyev|משטפנשט of Shtefanesht|מיאנוביץ Mianovitz|מחאלאפעניץ of Cholopenitch|בפאנדעלי of Pandelys|פלרשטיין Perlstein|מפומונה of Pomona|מטשכויב of Chechov|מווילמינגטון of Wilmington|מריגא of Riga|ממהליב of Mohilev|מראצפרט of Ratzfert|האילם Haileim|טבציניץ Tovtzinitz|זייצעף Zaitzev|נינא Nina|כסלו Kislev|יהודא Yehuda|ניטקי Nitke|קנווסר Kanvaser|אפיון Apion|נוניה Nonia|וסרצוג Wasserzug|הזכרונות |איזאק Isaac|מקאמפלינג of Kampling'''
FL_='''זאנוויל Zanvil|זאנויל Zanvil|בראנא Brana|אחיה Achiya|יהלי Yahali|העשי Heshy|עמיאל Amiel|צרנא Cherna|עמינא Amina|מקס Max|גו Joe|אפי Effi|שורלה Shurla|ביתיה Bitya|אידיט Idit|גרינייע Grinye|מתיתיהו Matisyahu|עלא Ella|דבעשה Dvasha|יהושוע Yehoshua|אברעשה Avreshe|אדוארד Edward|ווארקה Varka|הושע Hoshea|שמעלקה Shmelke|ורה Vera|הניך Henoch|נלה Nella|עינן Einan|עתניאל Asniel|זוסי Zusi|ידדיה Yedidya|ישעהו Yeshayahu|ליאו Leo|בבא Baba|איזה Iza|ירמיאל Yermiel|סטרענא Sterna|מדרכי Mordechai|שלמן Shulman|רייצל Rachel|נחמת Nechamas|ילתא Yalta|עמישר Amishar|שירת Shiras|נתאי Netai|נעקא Neka|אייזיל Eizel|ריסל Reisel|מייקל Michael|ידון Yadon|מחי Mechi|פילל Pillel|הנקין Henkin|נישאה |התאום |קוסובסקי Kosovsky|אנשל Anshel|שולם Sholom|יקר Yakar|נתי Nati|סראווי Sravi|שוסטר Schuster|בתואל Besuel|קרנסטי Krensti|ייצ Yitz|שדב Sholom Dovber|מנדה Mende|דאבה Doba|צארלס Charles|טעשסנא Tesna|חייצה Chaitza|שארינוב Sharinov'''
for w in HL_.split('|'): a,b=w.split(' ',1); L[a]=collections.Counter({b:9})
for w in FL_.split('|'): a,b=w.split(' ',1); F[a]=collections.Counter({b:9})
out={'last':{w:c.most_common(1)[0][0] for w,c in sorted(L.items())},'first':{w:c.most_common(1)[0][0] for w,c in sorted(F.items())}}
print('last',len(need[0]),'found',len(L),'first',len(need[1]),'found',len(F))
print('LEFT',' '.join(f'{w}={elname(w)[0]}' for w,_ in need[0].most_common() if w not in L)); print('LEFT F',' '.join(f'{w}={ename(w)[0]}' for w,_ in need[1].most_common() if w not in F))
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'english.json'),'w'),ensure_ascii=False,indent=0)
