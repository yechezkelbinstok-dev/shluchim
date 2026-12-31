# The profiles' own wording (owner, Dec 31, of lines like "Kollel" with no name, "Tomchei Temimim in the Rebbe's court at 770", “bochurim shluchim” in
# quotation marks: "Can't you just for once not sloppily everything"). No sentence of Chabadpedia's is used: what he was is read out of the articles as
# [role, of or in, whose or where], and both languages are written from the tables here. What isn't in the tables isn't told.
#   parse_en(text), parse_he(text)  -> [Role, ...]      say(role, woman) -> [English, Hebrew]
#   town(name)  inst(article or name)  -> [English, Hebrew]
import sys,re,json,os,csv,collections
HERE=os.path.dirname(os.path.abspath(__file__)); S=os.environ.get('FAM','/home/user/shluchim/work/family')+'/'; R='/home/user/shluchim/'; CB='/home/user/chabadpedia/en/'
_a=sys.argv; sys.argv=['x']
from cross import H2E,E2H,ER,eres,nq
sys.argv=_a
hq=lambda s:re.sub(r"[\"'׳״’]",'',s).replace('־',' ').replace('-',' ').strip()
bare=lambda t:re.sub(r'\s*\([^()]*\)$','',t.split('#')[0].replace('_',' ')).strip()
def heb(t):
    """a Hebrew name as the page prints it"""
    t=re.sub(r'(?<=[א-ת])"(?=[א-ת])','״',nq(t)); return re.sub(r"(?<=[א-ת])'",'׳',t).strip()
# ---------- towns and lands: every spelling -> [English, Hebrew]; the English as Lubavitchers say it
TOWN={}; TOWNH={}
_src=open(HERE+'/info.py',encoding='utf8').read()
def _lit(name):   # (the tables info.py has already)
    m=re.search(r"^"+name+r"='''(.*?)'''",_src,re.S|re.M); return m[1] if m else ''
SAYS=dict(z.split('>') for z in '''H̱olon>Cholon|Holon H̱olon>Cholon|Jerusalem>Yerushalayim|Safed>Tzfas|Tzfat>Tzfas|Safed Tzfas>Tzfas|Tsfat>Tzfas|Tzefat>Tzfas|Tiberias>Teveria|Tveria>Teveria|Tverya>Teveria|Hebron>Chevron|Beersheba>Be’er Sheva|Be'er Sheva>Be’er Sheva|Beer Sheva>Be’er Sheva|Rehovot>Rechovot|Migdal ha-Emek>Migdal HaEmek|Rishon Lezion>Rishon LeZion|Holon H̱olon>Cholon|Holon>Cholon|Hadera>Chadera|Haifa>Haifa|El’ad>Elad|El'ad>Elad|Emanuel>Emmanuel|Kyiv>Kiev|Nikolaev>Nikolayev|Mykolaiv>Nikolayev|Saint Petersburg>Petersburg|St. Petersburg>Petersburg|Zürich>Zurich|Harish>Charish|Modiin Ilit>Modiin Illit|Kiryat Sefer (Modiin Illit)>Modiin Illit|Yits'har>Yitzhar|Karmi'el>Karmiel|Ness Ziona>Nes Ziyona|Rosh Pinna>Rosh Pina|The Bronx>Bronx|Vilnius>Vilna|Rosh Ha'Ayin>Rosh HaAyin|Marseille 05>Marseille|Giv'at Shmuel>Givat Shmuel|New York City>New York|New York (State)>New York|Kohav Ya'ir>Kochav Yair|Alma Ata>Almaty|Beitar>Beitar Illit|Be'er Yaakov>Be’er Yaakov|Be'er Ya'akov>Be’er Yaakov|Be’er Ya’akov>Be’er Yaakov|Beer Yaakov>Be’er Yaakov|Ma'ale Efrayim>Maale Efraim|Tsur Hadassa>Tzur Hadassah|Yokne'am Illit>Yokneam|Yokneam Illit>Yokneam|Rostov-on-Don>Rostov|Rostov on Don>Rostov|Polotsk>Polotzk|Łódź>Lodz|Mikhmoret>Michmoret|Borough Park>Boro Park|Ramat Hasharon>Ramat HaSharon|Teveria>Teveria|Jaffa>Yafo|Tel Aviv-Yafo>Tel Aviv|Czernowitz>Chernovitz|Chernivtsi>Chernovitz|Chernowitz>Chernovitz|Nezhin>Niezhin|Kutaisi>Kutaisi|Kutais>Kutaisi|Ra'anana>Raanana|Ra’anana>Raanana|Kfar Chabad Bet>Kfar Chabad B|Kfar Chabad Beis>Kfar Chabad B|São Paulo>S. Paulo|Sao Paulo>S. Paulo|San Diego>S. Diego|San Francisco>S. Francisco|San Antonio>S. Antonio|San Jose>S. Jose|San Juan>S. Juan|Santa Barbara>S. Barbara|Santa Monica>S. Monica|Santa Cruz>S. Cruz|Santa Clarita>S. Clarita|Santa Clara>S. Clara|Santa Rosa>S. Rosa|Santa Fe>S. Fe|Saint Paul>S. Paul|St. Paul>S. Paul|St. Louis>S. Louis|Saint Louis>S. Louis|Saint-Denis>S. Denis|St. Augustine>S. Augustine|Israel>Eretz Yisroel|the Holy Land>Eretz Yisroel|The Holy Land>Eretz Yisroel|Holy Land>Eretz Yisroel|the Land of Israel>Eretz Yisroel|Land of Israel>Eretz Yisroel|Eretz HaKodesh>Eretz Yisroel|Eretz Israel>Eretz Yisroel|U.S.>United States|USA>United States|the United States>United States|America>America|USSR>Soviet Union|the Soviet Union>Soviet Union|the USSR>Soviet Union|Nachalas Har Chabad>Nachlas Har Chabad|Nachlat Har Chabad>Nachlas Har Chabad|Kfar Habad>Kfar Chabad|Bnei-Brak>Bnei Brak|Petah Tikva>Petach Tikva|Petach Tikvah>Petach Tikva|Ashkelon>Ashkelon|Nazareth Illit>Nof HaGalil|Upper Nazareth>Nof HaGalil|Homil>Homel|Gomel>Homel|Kherson>Kherson|Nevel>Nevel|Bobruisk>Bobruisk|Babruysk>Bobruisk|Kopust>Kapust|Kopys>Kapust|Lubavitch>Lubavitch|Kremenchuk>Kremenchug|Dnipro>Dnepr|Dnieper>Dnepr|Dnipropetrovsk>Dnepr|Dnepropetrovsk>Dnepr|Kharkiv>Kharkov|Zhytomyr>Zhitomir|Samarqand>Samarkand|Lviv>Lvov|Warszawa>Warsaw|Otwock>Otvotzk|Chişinău>Kishinev|Chisinau>Kishinev|Riga>Riga|Melbourne>Melbourne|Meah Shearim>Meah Shearim|Mea Shearim>Meah Shearim|Kazrin>Katzrin|Katsrin>Katzrin|Pisgat Ze’ev>Pisgat Zeev|Pisgat Ze'ev>Pisgat Zeev|Givat Ze'ev>Givat Zeev|Givat Ze’ev>Givat Zeev|Beit She'an>Beit Shean|Beit She’an>Beit Shean|Ma'ale Adumim>Maale Adumim|Zichron Ya'akov>Zichron Yaakov|Kiryat Ye'arim>Kiryat Yearim|Kiryat Ye’arim>Kiryat Yearim|Yavne'el>Yavniel|Yavne>Yavneh|Modi'in>Modiin|Modi’in>Modiin|Khatsor ha-Glilit>Hatzor HaGlilit|Petrópolis>Petropolis|Belém>Belem|Bogotá>Bogota|Asunción>Asuncion|Chaslavich>Chaslavitch|Chaslovitch>Chaslavitch|Yanovichi>Yanovitch|Beshenkovichi>Beshenkovitch|Klimovich>Klimovitch|Klimovichi>Klimovitch|Krakow>Krakow|Kraków>Krakow|Brest-Litovsk>Brisk|Babruisk>Bobruisk|Malahovka>Malakhovka|Pokrovskoye>Pokrovskoye|Fontainebleau>Fontainebleau'''.split('|') if '>' in z)
HFIX={'Eretz Yisroel':'ארץ הקודש','Tzfas':'צפת','Yerushalayim':'ירושלים','Teveria':'טבריה','Petersburg':'פטרבורג','S. Paulo':'סאו פאולו','Kfar Chabad B':'כפר חב״ד ב׳','Nachlas Har Chabad':'נחלת הר חב״ד','Cholon':'חולון','Chadera':'חדרה','Otvotzk':'אוטבוצק','Lubavitch':'ליובאוויטש','America':'אמריקה','United States':'ארצות הברית','Soviet Union':'ברית המועצות','Riga':'ריגא','Tel Aviv':'תל אביב','Shikun Chabad':'שיכון חב״ד לוד','Lod':'לוד','Kapust':'קאפוסט','Kutaisi':'קוטאיסי','Chernovitz':'צ׳רנוביץ','Vilna':'וילנה','Homel':'הומיל','Dnepr':'דניפרו','Krakow':'קרקוב','Warsaw':'ורשה','Mexico':'מקסיקו','Rostov':'רוסטוב','Kremenchug':'קרמנצ׳וג','Chaslavitch':'חאסלאוויטש','Belgium':'בלגיה','Yekaterinoslav':'יקטרינוסלב'}
HNOT=set('שלוח חיים שלום משה אור דן בר גן יעקב רחל מגדל יורק נווה שילה עלי אריאל בנימין מנחם דוד יוסף הרב כהן לוי מרכז העיר ישיבה בית לב אלי נריה מיר אזור אורה גבעה תקוע ניר נחלה נוף רמה רמת קדומים כפר עיר מולדת שחר תל שלומי שדה מצפה חן לונג סיני תפוח עדי שמש גילה זית אלון ענב נחל אביב צור מוסד מכון תורה חדשה משפיע יהודה קומו קובל נים אולם וסטון גני פרס גולדן אלה קובה שרונה פורטו אושן יער ליד בלב מחוז'.split())
def addtown(e,h,strong=0):
    e=e.strip(); h=heb(h) if h else ''
    if not e or re.search(r'\d',e) and e!='770': return
    c=SAYS.get(e,e).replace("'",'’'); h=HFIX.get(c,h)
    if not h: return
    old=TOWN.get(c); v=old or [c,h]
    for k in {e,c,e.replace("'",'’'),e.replace('’',"'")}: TOWN.setdefault(k,v)
    q=hq(h)
    if len(q)>2 and q not in HNOT: (TOWNH.__setitem__ if strong else TOWNH.setdefault)(q,v)
# (the hand table first: towns.txt)
for l in open(HERE+'/towns.txt',encoding='utf8'):
    if l[0]=='#' or '|' not in l: continue
    k,h=l.rstrip('\n').split('|'); k=k.split('=')
    if not h: continue
    h,*ha=h.split('='); v=[k[0],heb(h)]; HAL=globals().setdefault('HAL',[]); HAL+=[(hq(x),v) for x in ha]
    for z in k+[k[0]]:
        for y in(z,z.replace("'",'’'),z.replace('’',"'")): TOWN[y]=v
    q=hq(heb(h))
    if len(q)>2 and q not in HNOT: TOWNH[q]=v
for q,v in HAL: TOWNH[q]=v   # (other spellings of the Hebrew: after "=" there)
# (countries and states first, then the site's own cities, then what has an article)
HE=json.load(open(R+'web/data/he.json')); exec(re.search(r"^STATE=\{\}\nfor l in '''.*?\n.*?$",_src,re.S|re.M)[0]) if 0 else None
STATE={}
for l in re.search(r"for l in '''(US-AK.*?)'''",_src,re.S)[1].split('|'): k,v=l.strip().split(' ',1); STATE[k]=v
STATE['GBR']='United Kingdom'
for k,v in STATE.items():
    if HE['areas'].get(k): addtown(v,HE['areas'][k])
for z in re.search(r"^PL='''(.*?)'''",_src,re.S|re.M)[1].split('|'):
    m=re.match(r"^([^א-ת]+?) ((?:[א-ת770].*))$",z)
    if m and not re.search(r'[Cc]emeter|section|near|Har Ha|Mount|Ohel|formerly|unmarked|[Hh]ospital',m[1]): addtown(m[1],m[2])
for e,h in HE['cities'].items(): addtown(e,h)
AREA=set(STATE.values())|set('England Russia Poland Ukraine Belarus Latvia Lithuania France Canada Siberia Galicia Volhynia Bessarabia Podolia Bukovina Austria Hungary Romania Holland Crimea Scotland Wales Caucasus Europe Georgia Morocco Tunisia Germany Australia'.split())|{'Eretz Yisroel','America','United States','Soviet Union','White Russia','Great Britain','United Kingdom','Long Island','South Africa','Czechoslovakia','North America','South America','Central Asia','Eastern Europe','Western Europe'}
# (what an article is about, by its categories)
CATE=collections.defaultdict(set)
for r in csv.reader(open(CB+'categories.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if len(r)>1: CATE[r[0]].add(r[1])
PLC=re.compile(r"^(?:Cities|Towns?|Settlements|Neighborhoods|Countries|Shtetl|Villages|Places|States of|Continents|European Countries|Moshavim|Kibbutz|Regional Councils|Chabad Communities|Geography|Jewish Communities|Former Soviet Union States|Staten Island|New York City|United States$|Cities )")
PLACE=set()
for e,h in E2H.items():
    if any(PLC.match(c) for c in CATE.get(e,())) and not re.search(r'Category:|Template:|Yeshiv|Tomchei|Synagogue|Vaad|Chassidus|Organization|Beis |Beit C|Rabb|Council|Community|Camp|List of|Cemetery|Ohel|Shluchim|\d',e): PLACE.add(e); addtown(bare(e),bare(h))
for e,h in E2H.items():
    if e in PLACE:
        for k in ER: pass
for k,v in ER.items():   # (other spellings, by redirects)
    if v in PLACE and bare(v) in TOWN and not re.match(r'(?:Category|Template|Portal|File|User|Talk):',k): TOWN.setdefault(bare(k),TOWN[bare(v)])
for k,v in SAYS.items():
    if v in TOWN: TOWN[k]=TOWN[k.replace("'",'’')]=TOWN[v]
for h,e in {'קרית גת':'Kiryat Gat','קרית מלאכי':'Kiryat Malachi','ביתר':'Beitar Illit','ביתר עלית':'Beitar Illit','ביתר עילית':'Beitar Illit','קרית ביאליק':'Kiryat Bialik','קרית אתא':'Kiryat Ata','קרית שמונה':'Kiryat Shmona','קרית ארבע':'Kiryat Arba','קרית שמואל':'Kiryat Shmuel','קרית ים':'Kiryat Yam','קרית מוצקין':'Kiryat Motzkin','נצרת עילית':'Nof HaGalil','נצרת עלית':'Nof HaGalil','ברוקלין':'Brooklyn','ארהב':'United States','ארצות הברית':'United States','ארץ הקודש':'Eretz Yisroel','ארץ ישראל':'Eretz Yisroel','ארהק':'Eretz Yisroel','הארץ':'Eretz Yisroel','ישראל':'Eretz Yisroel','קווקז':'Caucasus','פטרבורג':'Petersburg','לנינגרד':'Leningrad','סאו פאולו':'S. Paulo','סן פאולו':'S. Paulo','סאן פאולו':'S. Paulo','סמרקנד':'Samarkand','טשקנט':'Tashkent','קראון הייטס':'Crown Heights','קראון הייטס':'Crown Heights','ניו יורק':'New York','שיכון חבד':'Shikun Chabad','שיכון חבד לוד':'Shikun Chabad','נחלת הר חבד':'Nachlas Har Chabad','רוסיה':'Russia','ברית המועצות':'Soviet Union','אוטבוצק':'Otvotzk','אוטווצק':'Otvotzk','אטוואצק':'Otvotzk','ווארשא':'Warsaw','ורשה':'Warsaw','וורשה':'Warsaw','ליובאוויטש':'Lubavitch','דנייפר':'Dnepr','דניפרו':'Dnepr','דנייפרופטרובסק':'Dnepr','דניפרופטרובסק':'Dnepr','מונטריאל':'Montreal','מונטריאול':'Montreal','לונדון':'London','פריס':'Paris','פריז':'Paris','צפת':'Tzfas','צפת עיהק':'Tzfas','רחובות':'Rechovot','באר שבע':'Be’er Sheva','פתח תקוה':'Petach Tikva','פתח תקווה':'Petach Tikva','ראשון לציון':'Rishon LeZion','אנטווערפן':'Antwerp','אנטוורפן':'Antwerp','ריגה':'Riga','ריגא':'Riga','פוקינג':'Pocking','קישינוב':'Kishinev','קישינב':'Kishinev','בוברויסק':'Bobruisk','חרקוב':'Kharkov','חארקוב':'Kharkov','נעוול':'Nevel','נעוועל':'Nevel','ניעזין':'Niezhin','נייזין':'Niezhin','ראסטוב':'Rostov','רוסטוב':'Rostov','קרמנצוג':'Kremenchug','קרעמענצוג':'Kremenchug','סמרקאנד':'Samarkand','וינה':'Vienna','ווינה':'Vienna','לודז':'Lodz','לודזש':'Lodz','מאה שערים':'Meah Shearim','קייב':'Kiev','קיוב':'Kiev','הומיל':'Homel','האמיל':'Homel','קאפוסט':'Kapust','קופוסט':'Kapust','ראמען':'Romny','רומני':'Romny','ארגנטינה':'Argentina','אוסטרליה':'Australia','צרפת':'France','אנגליה':'England','מרוקו':'Morocco','תוניסיה':'Tunisia','איטליה':'Italy','ברזיל':'Brazil','קנדה':'Canada','גרמניה':'Germany','פולין':'Poland','לטביה':'Latvia','ליטא':'Lithuania','גרוזיה':'Georgia','גאורגיה':'Georgia','דרום אפריקה':'South Africa','אמריקה':'America','אירופה':'Europe','סיביר':'Siberia'}.items():
    if e in TOWN: TOWNH[hq(h)]=TOWN[e]
PRE='(?:ש?[במלה]|וב|ומ|ול)?'
def town(t):
    """an English name of a place -> [English, Hebrew], or None"""
    t=t.strip(' .,');
    for k in(t,re.sub(r'^[Tt]he (?:city|town|village|shtetl|settlement|moshav|kibbutz|community|state|country|island|region|area|neighborhood) of (?:the )?','',t),re.sub(r'^the ','',t),re.sub(r'\s*\([^()]*\)$','',t)):
        if k in TOWN: return TOWN[k]
    e=eres(t)
    return TOWN.get(bare(e)) if e in PLACE else None
def town_at(w,i,need=1):
    """Hebrew words from i on: a town named there -> ([English, Hebrew], words used); need: with a letter before it (in, from, to)"""
    for k in(4,3,2,1):
        if i+k>len(w): continue
        z=' '.join(w[i:i+k])
        for cut in(0,1):
            if cut and z[:1] not in 'במלה' : continue
            if not cut and need: continue
            q=hq(z[cut:]).rstrip('.,')
            if q in TOWNH and q not in HNOT and len(q)>2: return TOWNH[q],k
    return None,0
# ---------- yeshivos, mosdos, shuls, seforim, papers: every name of each -> [English, Hebrew], with no brackets, one name for one place
INS=re.compile(r"Yeshiv|Institution|Organization|Kollel|School|Cheder|Talmud Torah|Synagog|Seminar|Machon|Institute|Newspaper|Magazine|Camp|Publish|Vaad|Agudas Chassidei|Tzeirei|Books|Website|Bulletins|Periodical|Radio|Film|Album|Kashrus Org|Chesed Org|Funds|Projects|Compan|Museum|Librar|Conventions|Government|Rabbinate|Israel Defense|Universit|Hospital|Movements|Committees|Networks|Chabad Houses|Beis Din|Rabbinical Courts|Publications|Journals|Campaigns|Phone|Broadcast|Music|Weekl|Kinus|Political",re.I)
INAME=re.compile(r"^(?:Yeshiv|Mesivta|Metivta|Tomchei|Achei Temimim|Toras Emes|Oholei|Ohalei|Talmud Torah|Cheder|Kollel|Kolel|Colel|Machon|Vaad|Agudas|Tzeirei|Merkaz|Merkos|Machne|Keren|Kupas|Reshet|Irgun|Beis|Beit|Beth|Bais|Gan |Camp|Otzar|Kehot|Heichal|Mosdos|Nshei|Neshei|Mateh|Matteh|Tzivos|Chabad House|Chabad Library|Chamah|Shamir|Ezras|Aguch|Agudah|Lishkas|Badatz|Seminar|Machane|Chevra|Friendship|JLI|JEM|NCFJE|Federation|Rabbinical|Chief Rabbinate|Council|OK |OU|Knesset|IDF|Ministry|Hiskashrus|Kfar Chabad Mag|COL|Anash)")
NOTI=re.compile(r"^(?:5\d\d\d|\d+ |Category:|Template:|Portal:|List of|Shluchim to|The Rebbe|Rebbe |Moshiach$|Shliach|Mashpia|Rosh |Rav|Melamed|Chozer|Farbreng|Bris Milah|Tishrei|Sefer Torah$|Shlichus|Sunday Dollars|Admur|Kvutza|Bachur|Tamim|Niggun |Synagogue$|Yeshiva$|Kollel$|Cheder$|Talmud Torah$|Chabad House$|Yeshivos|Mivtza|Siyum HaRambam$|.*\(disambig)",re.I)
INST={}; INSTH={}
def yname(e,h):
    """a mosad's name as it's said: 'Tomchei Temimim Lod', 'Toras Emes', 'Oholei Torah'"""
    e=bare(e).replace("'",'’').replace('Tmimim','Temimim').replace('Synagogue','Shul').replace('Yeshivah','Yeshiva').replace('Yitzchak','Yitzchok').replace('Holy Land','Eretz Yisroel').replace('Eretz HaKodesh','Eretz Yisroel'); h=heb(bare(h))
    if ' - ' in e and ' - ' in h or re.search(r' - .*(?:Organization|Institute|Network|Association)',e): e=e.split(' - ')[0]; h=h.split(' - ')[0]
    e=re.sub(r"^Yeshivas (?=Tomchei|Toras Emes|Oholei)",'',e); h=re.sub(r"^ישיבת (?=תומכי|תורת אמת|אהלי|אוהלי|חח״ל)",'',h)
    for a,b in SAYS.items():
        if len(a)>4 and a not in('Israel','America','the Holy Land') and a!=b: e=re.sub(r"(?<![\w’])"+re.escape(a.replace("'",'’'))+r"(?![\w’])",b,e)
    return [e.strip(),h.strip()]
FIX={}   # article -> [English, Hebrew], by hand
for l in open(HERE+'/mosdos.txt',encoding='utf8') if os.path.exists(HERE+'/mosdos.txt') else []:
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    k,e,h=(l.split('|')+['',''])[:3]; FIX[k]=None if e=='-' else [e,h]
for e,h in E2H.items():
    if e in PLACE or NOTI.match(e) and e not in FIX: continue
    if e in FIX or INAME.match(e) or any(INS.search(c) and not re.match(r'(?:Staff|Alumni|Members|Mashpi|Rosh|Former|Director|Founder|People|Shluchim|Chassidim|Teacher|Melamed|Author|Editor|Writer|Principal|Head|Rabb|Mashg|Magg|Dayan|Kollel Heads|Synagogue Rab|Rabbis)',c) for c in CATE.get(e,())):
        if any(re.match(r'(?:People|Rabbonim|Chassidim|Shluchim|Alumni|Staff|Mashpiim|Living|Members|Directors|Educators|Authors)',c) for c in CATE.get(e,())) and not INAME.match(e) and e not in FIX: continue
        v=FIX[e] if e in FIX else yname(e,h)
        if v is None: continue
        for k in(e,bare(e)): INST.setdefault(k,v)
        INSTH.setdefault(nq(h),v); INSTH.setdefault(bare(nq(h)),v)
for k,v in FIX.items():
    if v: INST[k]=v; INST[bare(k)]=v; INSTH.setdefault(nq(v[1]).replace('״','"'),v)
for k,v in ER.items():
    if v in INST: INST.setdefault(k,INST[v])
for k in [k for k in INST if (k in TOWN or len(k)<5 and k!='770' and not k.isupper() or k in('Beis','Beit','Camp','Geulah','Tzach','Chabad','Moshiach','Kollel','Yeshiva'))]: INST.pop(k)
for k in [k for k in INSTH if hq(k) in TOWNH or len(k)<4 and k!='770' or k in('בית','מחנה','חב"ד','משיח','גאולה','צא"ח','כולל','ישיבה','שלוחים','מוסד','קהילה')]: INSTH.pop(k)
for h,k in {'מתיבתא אהלי תורה':'Oholei Torah','ישיבת אהלי תורה':'Oholei Torah','ישיבה גדולה אהלי תורה':'Oholei Torah','אוהלי תורה':'Oholei Torah','מוסדות אהלי תורה':'Oholei Torah','ישיבת אוהלי תורה':'Oholei Torah','אהלי תורה':'Oholei Torah','תורת אמת':'Yeshivas Toras Emes','ישיבת תורת אמת':'Yeshivas Toras Emes','ישיבה גדולה תורת אמת':'Yeshivas Toras Emes','חח"ל':'Yeshivas Chassidei Chabad Lubavitch Tzfat','ישיבת צפת':'Yeshivas Chassidei Chabad Lubavitch Tzfat','הישיבה בצפת':'Yeshivas Chassidei Chabad Lubavitch Tzfat','ישיבת חסידי חב"ד ליובאוויטש צפת':'Yeshivas Chassidei Chabad Lubavitch Tzfat','ישיבת חסידי חב"ד ליובאוויטש':'Yeshivas Chassidei Chabad Lubavitch Tzfat','צא"ח':'Tzeirei Agudas Chabad','הישיבה בלובביץ':'Tomchei Temimim Lubavitch'}.items():
    if FIX.get(k): INSTH[h]=FIX[k]
INSTHQ={hq(k):v for k,v in INSTH.items()}
# ---------- the roles (roles.txt)
ROLES=collections.OrderedDict()
for l in open(HERE+'/roles.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    k,e,h,x,y,p=[z.strip() for z in l.rstrip('\n').split(' ¦ ')]; two=lambda v:(v.split('/')*2)[:2]
    ROLES[k]=dict(e=two(e),h=two(h),x=x,y=y,p=p)
RXE=re.compile('|'.join(f'(?P<{k}>{v["x"]})(?![\\w’])' for k,v in ROLES.items() if v['x']!=r'\0'))
RXH=re.compile('|'.join(f'(?P<{k}>{v["y"]})(?![א-ת"\'])' for k,v in ROLES.items() if v['y']!=r'\0'))
# ---------- whose, or of what
REBBE={'alter':['the Alter Rebbe','אדמו״ר הזקן'],'mitteler':['the Mitteler Rebbe','אדמו״ר האמצעי'],'tzemach':['the Tzemach Tzedek','אדמו״ר הצמח צדק'],'maharash':['the Rebbe Maharash','אדמו״ר מהר״ש'],'rashab':['the Rebbe Rashab','אדמו״ר הרש״ב'],'frierdiker':['the Frierdiker Rebbe','אדמו״ר הריי״צ'],'rebbe':['the Rebbe','הרבי'],'besht':['the Baal Shem Tov','הבעל שם טוב'],'maggid':['the Mezritcher Maggid','המגיד ממעזריטש']}
RBE=[(re.compile(r"(?:[Tt]he )?"+x),k) for x,k in ((r"Alter Rebbe\b",'alter'),(r"Mitteler Rebbe\b",'mitteler'),(r"Tzemach Tzedek\b(?! (?:Shul|Synagogue|in|Kollel|yeshiv|Yeshiv))",'tzemach'),(r"Rebbe Maharash\b",'maharash'),(r"Rebbe Rashab\b",'rashab'),(r"(?:Frierdiker Rebbe|Previous Rebbe|Rebbe Rayatz)\b",'frierdiker'),(r"(?:Lubavitcher )?Rebbe\b(?! (?:of|Rashab|Rayatz|Maharash))",'rebbe'),(r"Baal Shem Tov\b",'besht'),(r"(?:Mezritcher Maggid|Maggid of Me[zs]e?rit(?:ch|sh))\b",'maggid'))]
RBH=[(re.compile(x),k) for x,k in ((r'''(?:כ"ק )?ה?אדמו"ר ה?זקן|בעל התניא''','alter'),(r'''(?:כ"ק )?ה?אדמו"ר ה?אמצעי''','mitteler'),(r'''(?:כ"ק )?(?:אדמו"ר )?ה"?צמח[ -]צדק"?(?! ב)''','tzemach'),(r'''(?:כ"ק )?(?:אדמו"ר )?(?:ה)?מהר"ש(?! שפירא)''','maharash'),(r'''(?:כ"ק )?(?:אדמו"ר |הרבי )?ה?רש"ב''','rashab'),(r'''(?:כ"ק )?(?:אדמו"ר |הרבי )?ה?ריי"צ''','frierdiker'),(r'''(?:כ"ק )?(?:אדמו"ר שליט"א|אדמו"ר מליובאוויטש(?: שליט"א)?|אדמו"ר זי"ע|הרבי(?: מליובאוויטש| מלך המשיח)?(?: שליט"א)?)''','rebbe'),(r'ה?בעל שם טוב|הבעש"ט','besht'),(r'ה?מגיד ממ[א-ת]+','maggid'))]
COMM=[(re.compile(r"(?:the )?(?:local )?(?:Chabad|Lubavitch|Chabad-Lubavitch|Chabad Lubavitch|[Aa]nash|Chabad chassidic)(?: (?:[Cc]ommunity|[Cc]ongregation|kehill?ah?|[Kk]ehil(?:la|as)))?(?: center)?(?= (?:in|of|and)\b|,|$)(?<!Chabad)(?<!Lubavitch)"),['anash','אנ״ש']),(re.compile(r"(?:the )?(?:local )?(?:Jewish|Orthodox|Ashkenazi|local) [Cc]ommunit(?:y|ies)"),['the kehillah','הקהילה']),(re.compile(r"(?:the )?(?:Georgian|Gruzinian) (?:Jewish )?[Cc]ommunity"),['the Georgian kehillah','קהילת יוצאי גאורגיה']),(re.compile(r"(?:the )?(?:Bukhar(?:ian|an)|Buchari) (?:Jewish )?[Cc]ommunity"),['the Bucharian kehillah','הקהילה הבוכרית']),(re.compile(r"(?:the )?Russian[ -](?:speaking )?(?:Jewish )?[Cc]ommunity"),['the Russian kehillah','קהילת דוברי הרוסית']),(re.compile(r"(?:the )?Sephardic (?:Jewish )?[Cc]ommunity"),['the Sephardic kehillah','הקהילה הספרדית']),(re.compile(r"(?:the )?(?:French|French-speaking) (?:Jewish )?[Cc]ommunity"),['the French kehillah','קהילת דוברי הצרפתית']),(re.compile(r"(?:the )?(?:Israeli) [Cc]ommunity"),['the Israelis','קהילת הישראלים'])]+[(re.compile(r"(?:the )?"+a+r" (?:Jewish )?(?:[Cc]ommunity|[Cc]ongregation|kehill?ah?)"),[f'the {b} kehillah','קהילת יוצאי '+c]) for a,b,c in(('Syrian','Syrian','סוריה'),('Moroccan','Moroccan','מרוקו'),('Tunisian','Tunisian','תוניסיה'),('Turkish','Turkish','טורקיה'),('(?:Persian|Iranian)','Persian','פרס'),('Yemenite','Yemenite','תימן'),('Romanian','Romanian','רומניה'),('Libyan','Libyan','לוב'),('Kavkazi?','Kavkazi','קווקז'))]
FOR=[(re.compile(r"(?:the )?Hebrew[ -]speakers|(?:the )?Israelis(?: living)?|(?:the )?Israeli community"),['Israelis','ישראלים']),(re.compile(r"(?:the )?Russian[ -]speakers|(?:the )?Russian(?:-speaking)? Jews|(?:the )?Russian immigrants|immigrants from the (?:former )?Soviet Union"),['Russian speakers','דוברי רוסית']),(re.compile(r"(?:the )?French[ -]speakers"),['French speakers','דוברי צרפתית']),(re.compile(r"(?:the )?English[ -]speakers|(?:the )?Anglos"),['English speakers','דוברי אנגלית']),(re.compile(r"(?:the )?Spanish[ -]speakers"),['Spanish speakers','דוברי ספרדית']),(re.compile(r"(?:the )?(?:college |university )?students(?: on campus)?"),['students','סטודנטים']),(re.compile(r"(?:the )?(?:local )?(?:youth|teens|teenagers|young people)"),['youth','נוער']),(re.compile(r"(?:the )?(?:Israeli )?backpackers|(?:the )?(?:Israeli )?(?:travelers|trekkers)"),['backpackers','מטיילים']),(re.compile(r"(?:the )?(?:young professionals|young adults)"),['young professionals','צעירים']),(re.compile(r"(?:the )?(?:Persian|Iranian) (?:Jewish )?(?:community|Jews)|(?:the )?Persian[ -]speakers"),['the Persian kehillah','קהילת יוצאי פרס']),(re.compile(r"(?:the )?(?:IDF )?soldiers|(?:the )?IDF bases"),['soldiers','חיילים']),(re.compile(r"(?:the )?kibbutzim"),['the kibbutzim','הקיבוצים']),(re.compile(r"(?:the )?tourists"),['tourists','תיירים']),(re.compile(r"(?:the )?(?:Georgian|Gruzinian) Jews"),['the Georgian kehillah','קהילת יוצאי גאורגיה'])]
class A:   # one argument: k its kind (t town, i mosad, r one of the Rebbeim, c the kehillah, y a yeshiva of no name, s a shul, u a university, w a work, g who for)
    def __init__(s,k,e,h,p='',near=0): s.k,s.e,s.h,s.p,s.near=k,e,h,p,near
    def __repr__(s): return f'{s.p}:{s.k}:{s.e}={s.h}'
TT=re.compile(r"(?:the )?(?:Central |central )?(?:[Yy]eshivah?s? )?Tomchei T[’']?e?mimim(?: Lubavitch)?(?: [Yy]eshiv(?:ah|a|os|as))?(?: network)?(?=$|[ ,.;])(?! (?:Central|HaMerk|[A-Z]))")
T770=re.compile(r"(?:the )?(?:Central )?(?:[Yy]eshivas? )?Tomchei T[’']?e?mimim(?: (?:Central|HaMerkazis|HaMerkazit))?(?: [Yy]eshivah?)?(?:,? (?:in |at |- |– )?(?:the )?)(?:770(?: Eastern Parkway)?|Central(?: Yeshivah?)?)\b|(?:the )?[Cc]entral [Yy]eshivah?(?: (?:in|at) 770)?|770(?: Eastern Parkway)?\b")
GEN=[(re.compile(r"(?:the |a )?[Yy]eshivah? [Kk]e?tan(?:ah?|os)\b"),['the yeshiva ketana','הישיבה קטנה']),(re.compile(r"(?:the |a )?[Yy]eshivah? [Gg]edol(?:ah?|os)\b"),['the yeshiva gedola','הישיבה גדולה']),(re.compile(r"(?:the |a )?(?:local |Chabad |Lubavitch |Chabad Lubavitch )*[Yy]eshiv(?:ah?)\b"),['the yeshiva','הישיבה']),(re.compile(r"(?:various |several |a number of |Chabad )?[Yy]eshiv(?:os|as|ot)\b"),['yeshivos','ישיבות']),(re.compile(r"(?:the |a )?(?:local |Chabad )*(?:[Cc]heder|[Tt]almud [Tt]orah)\b"),['the cheder','החיידר']),(re.compile(r"(?:the |a )?(?:local |Chabad )*(?:[Kk]ollel)\b"),['the kollel','הכולל']),(re.compile(r"(?:the |a )?(?:local |Chabad |Jewish )*(?:[Dd]ay [Ss]chool)\b"),['the day school','בית הספר היהודי']),(re.compile(r"(?:the |a )?(?:local |Chabad |Jewish )*(?:[Ss]chools?)\b"),['the Chabad school','בית ספר חב״ד']),(re.compile(r"(?:the |a )?(?:local |Chabad )*(?:[Mm]esivta)\b"),['the mesivta','המתיבתא']),(re.compile(r"(?:the |a )?(?:local |Chabad )*(?:[Kk]indergartens?|[Pp]reschools?|[Gg]an(?:im)?)\b"),['the Chabad gan','גן חב״ד']),(re.compile(r"(?:the |a )?(?:local |Chabad )*(?:girls[’'] school)\b"),['the girls’ school','בית הספר לבנות']),(re.compile(r"(?:the |a )?(?:local |Chabad )*(?:[Ss]eminary)\b"),['the seminary','הסמינר']),(re.compile(r"(?:the |a )?(?:local |rabbinical court|[Bb]eis [Dd]in)\b"),['the beis din','בית הדין']),(re.compile(r"(?:the |a )?(?:local |central )?Chabad [Hh]ouses?\b"),['the Chabad house','בית חב״ד']),(re.compile(r"(?:the )?(?:local )?Chabad (?:[Ii]nstitutions|[Mm]osdos)\b"),['the Chabad mosdos','מוסדות חב״ד']),(re.compile(r"(?:the )?(?:local )?[Rr]eligious [Cc]ouncil\b"),['the religious council','המועצה הדתית']),(re.compile(r"(?:the )?(?:local )?(?:[Rr]abbinate|[Rr]abbinical [Oo]ffice)\b"),['the rabbanus','הרבנות']),(re.compile(r"(?:the )?(?:local )?(?:Chabad )?(?:[Ss]ynagogue|[Ss]hul)s?\b"),['the Chabad shul','בית כנסת חב״ד']),(re.compile(r"(?:the )?(?:local )?[Mm]ikva(?:h|os)?\b"),['the mikveh','המקווה'])]
UNI=re.compile(r"(?:the )?((?:University of (?:[A-Z][\w.’-]+)(?:(?: at|,)? [A-Z][\w.’-]+){0,3})|(?:[A-Z][\w.’&-]+ ){1,4}(?:University|College|Institute of Technology)(?: of [A-Z]\w+)?)")
UNH={}
for z in '''Stanford University אוניברסיטת סטנפורד|Harvard University אוניברסיטת הרווארד|Princeton University אוניברסיטת פרינסטון|Columbia University אוניברסיטת קולומביה|New York University אוניברסיטת ניו יורק|Yale University אוניברסיטת ייל|Tel Aviv University אוניברסיטת תל אביב|Bar-Ilan University אוניברסיטת בר אילן|Bar Ilan University אוניברסיטת בר אילן|Hebrew University האוניברסיטה העברית|Ben-Gurion University אוניברסיטת בן גוריון|Ben Gurion University אוניברסיטת בן גוריון|University of Haifa אוניברסיטת חיפה|Haifa University אוניברסיטת חיפה|Ariel University אוניברסיטת אריאל|Rutgers University אוניברסיטת ראטגרס|University of Pennsylvania אוניברסיטת פנסילבניה|University of Miami אוניברסיטת מיאמי|University of Florida אוניברסיטת פלורידה|University of Michigan אוניברסיטת מישיגן|University of Maryland אוניברסיטת מרילנד|University of Illinois אוניברסיטת אילינוי|University of Chicago אוניברסיטת שיקגו|University of California אוניברסיטת קליפורניה|University of Texas אוניברסיטת טקסס|University of Arizona אוניברסיטת אריזונה|University of Wisconsin אוניברסיטת ויסקונסין|University of Virginia אוניברסיטת וירג׳יניה|University of Kansas אוניברסיטת קנזס|University of Colorado אוניברסיטת קולורדו|University of Massachusetts אוניברסיטת מסצ׳וסטס|University of Hartford אוניברסיטת הרטפורד|University of Rochester אוניברסיטת רוצ׳סטר|University of Delaware אוניברסיטת דלאוור|University of Oregon אוניברסיטת אורגון|University of Washington אוניברסיטת וושינגטון|University of Cambridge אוניברסיטת קיימברידג׳|Cambridge University אוניברסיטת קיימברידג׳|Oxford University אוניברסיטת אוקספורד|University of Oxford אוניברסיטת אוקספורד|Cornell University אוניברסיטת קורנל|Duke University אוניברסיטת דיוק|Emory University אוניברסיטת אמורי|Brandeis University אוניברסיטת ברנדייס|Tufts University אוניברסיטת טאפטס|Boston University אוניברסיטת בוסטון|Syracuse University אוניברסיטת סירקיוז|Binghamton University אוניברסיטת בינגהמטון|Temple University אוניברסיטת טמפל|Drexel University אוניברסיטת דרקסל|Indiana University אוניברסיטת אינדיאנה|Ohio State University אוניברסיטת אוהיו סטייט|Arizona State University אוניברסיטת אריזונה סטייט|Florida State University אוניברסיטת פלורידה סטייט|Pennsylvania State University אוניברסיטת פן סטייט|Penn State University אוניברסיטת פן סטייט|Michigan State University אוניברסיטת מישיגן סטייט|Tulane University אוניברסיטת טוליין|Vanderbilt University אוניברסיטת ונדרבילט|Northwestern University אוניברסיטת נורת׳ווסטרן|Georgetown University אוניברסיטת ג׳ורג׳טאון|George Washington University אוניברסיטת ג׳ורג׳ וושינגטון|American University אוניברסיטת אמריקן|McGill University אוניברסיטת מקגיל|Concordia University אוניברסיטת קונקורדיה|York University אוניברסיטת יורק|Hofstra University אוניברסיטת הופסטרה|Pace University אוניברסיטת פייס|Lehigh University אוניברסיטת ליהיי|Brown University אוניברסיטת בראון|Johns Hopkins University אוניברסיטת ג׳ונס הופקינס|Brooklyn College ברוקלין קולג׳|Queens College קווינס קולג׳|Baruch College ברוך קולג׳|Hunter College האנטר קולג׳|Dartmouth College דארטמות׳ קולג׳'''.split('|'):
    m=re.match(r"^([^א-ת]+?) ([א-ת].*)$",z); UNH[m[1]]=m[2]
AREAW=re.compile(r"(?:(?:the )?(?:northern|southern|eastern|western|central|north|south|east|west|greater|downtown) )")
OFPL=re.compile(r"(?:the )?(?:(?:northern|southern|eastern|western|central|coastal|resort|port|capital|old|small|nearby|religious|communal|Chabad|haredi) )*(?:city|cities|town|towns|village|shtetl|settlement|settlements|moshav|moshavim|kibbutz|community|communities|state|country|island|region|area|province|suburb|neighborhood|borough|yishuv|municipality|emirate|metropolitan area) (?:of |in |near |the )*")
NBH=re.compile(r"^([A-Z][\w’'.-]*(?: (?:[A-Z][\w’'.-]*|\d+|the|and|de|la|del|HaRav)){0,4}) (?:neighborhoods?|quarter|district|section|borough)\b(?:(?:,| of| in) (?:the )?(?=[A-Z]))?")
def span(s,i,D,n=9):
    """the longest name in D that starts at i -> (what it is, where it ends)"""
    w=[(m.start(),m.end()) for m in re.finditer(r"\S+",s[i:i+140])][:n]
    if not w or w[0][0]: return None,i
    for k in range(len(w),0,-1):
        t=s[i:i+w[k-1][1]]; t2=t.rstrip(',.;:)”"')
        for z in(t,t2,re.sub(r"[’']s$",'',t2)):
            if z in D: return D[z],i+len(z)
    return None,i
_K=lambda *v:[(re.compile(x),t) for x,t in v]
KIND=_K((r"(?:the )?(?:Central )?(?:[Yy]eshivah?s? )?(?:[Gg]edolah? |[Kk]etanah? |[Kk]tanah? )?Tomchei T[’']?e?mimim(?: (?:Chabad )?Lubavitch)?(?: [Yy]eshiva(?: (?:[Kk]e?tanah?|[Gg]edolah?))?)?(?: (?:in|of))?,? ",['Tomchei Temimim {}','תומכי תמימים {}']),
 (r"(?:the )?(?:Chabad |Lubavitch )*[Yy]eshivas? [Gg]edolah?(?: (?:Chabad|Lubavitch|of|in))*,? ",['Yeshiva Gedola {}','ישיבה גדולה {}']),
 (r"(?:the )?(?:Chabad |Lubavitch )*[Yy]eshivas? [Kk]e?tanah?(?: (?:Chabad|Lubavitch|of|in))*,? ",['Yeshiva Ketana {}','ישיבה קטנה {}']),
 (r"(?:the )?(?:Chabad |Lubavitch )?(?:[Yy]eshiva(?:s)?|[Mm]esivta) (?:Chassidei )?(?:Chabad |Lubavitch |Lubavitcher )*(?:in |of )?",['Yeshivas Chabad {}','ישיבת חב״ד {}']),
 (r"(?:the )?(?:Chabad |Lubavitch )*(?:[Tt]almud [Tt]orah|[Cc]heder)(?: (?:Chabad|Lubavitch|Menachem|of|in))*,? ",['Cheder Chabad {}','תלמוד תורה חב״ד {}']),
 (r"(?:the )?(?:Camp )?Gan Israel(?: (?:of|in))?,? ",['Camp Gan Israel {}','קעמפ גן ישראל {}']),
 (r"(?:the )?(?:Beis|Beth) Rivkah?(?: (?:of|in|school|seminary))*,? ",['Beis Rivkah {}','בית רבקה {}']),
 (r"(?:the )?(?:Chabad [Hh]ouse(?: of| in)?|Chabad(?: Lubavitch|-Lubavitch)? (?:of|in|at)|Beit Chabad|Beis Chabad(?: of)?|Lubavitch of),? ",['Chabad of {}','בית חב״ד {}']),
 (r"(?:the )?Oholei Torah(?: (?:in|of))?,? (?=Crown|Brook)",['Oholei Torah','אהלי תורה']),
 (r"(?:the )?Toras Emes(?: (?:in|of))?,? (?=Jeru|Yeru|Chev|Hebr)",['Toras Emes','תורת אמת']))
def arg_e(s,i,role=''):
    """what's named at i in an English line -> (A, where it ends)"""
    m=T770.match(s,i)
    if m and not re.match(r'(?:s\b| Tomchei)',s[m.end():]): return A('i','770','770'),m.end()
    for r,v in KIND:
        m=r.match(s,i)
        if m:
            c,g=span(s,m.end(),TOWN)
            if c and c[0] not in('Eretz Yisroel','United States','770'): return A('i',v[0].format(c[0]),v[1].format(c[1])),g
    for r,k in RBE:
        m=r.match(s,i)
        if m: return A('r',*REBBE[k]),m.end()
    for L,k in((COMM,'c'),(FOR,'g')):
        for r,v in L:
            m=r.match(s,i)
            if m: return A(k,*v),m.end()
    m=TT.match(s,i)
    if m and not span(s,i,INST)[0]: return A('i','Tomchei Temimim','תומכי תמימים'),m.end()
    j=i; m=re.match(r"the ",s[i:]); j=i+4 if m else i
    a,e=span(s,j,INST); b,f=span(s,j,TOWN)
    m=UNI.match(s,i)
    if m and m.end()>max(e if a else 0,f if b else 0): u=m[1]; return A('u',u,UNH.get(u,'')),m.end()
    if a and e>=f:
        m=re.match(r" (?:[Yy]eshivah?|[Oo]rganizations?|[Ii]nstitutions|[Ss]chools?|[Ii]nstitute|[Nn]etwork|[Cc]heder|[Kk]ollel|[Pp]roject|[Ww]ebsite|[Mm]agazine|[Nn]ewspaper|[Ss]hul|[Ss]ynagogue|[Cc]ommunity|[Cc]amps?|[Pp]ublishing [Hh]ouse|weekly|news site)\b",s[e:]); return A('i',*a),e+(m.end() if m else 0)
    m=NBH.match(s[j:])
    if m:
        t=town(m[1]); 
        if t: 
            c,g=span(s,j+m.end(),TOWN)
            if c and c is not t and re.search(r'(?:,| of| in) (?:the )?$',m[0]): return A('t',f'{t[0]}, {c[0]}',f'{t[1]}, {c[1]}'),g
            return A('t',*t),j+m.end()
        c,g=span(s,j+m.end(),TOWN)
        if c and re.search(r'(?:,| of| in) (?:the )?$',m[0]): return A('t',*c,near=m[1]),g
    if b:
        m=re.match(r",? (?=[A-Z])",s[f:]); 
        if m and s[f]==',':   # (a town and its state)
            c,g=span(s,f+m.end(),TOWN)
            if c and (c[0] in AREA and b[0] not in AREA or c[0] in('Brooklyn','Manhattan','Queens','Yerushalayim','Tel Aviv','Haifa','London','Montreal','Lod','Kiryat Malachi','New York','Los Angeles','Chicago','Paris','Miami','Moscow') and c is not b) and not (c[0] in('Yerushalayim','Tel Aviv','Haifa','Lod','London','Montreal','Chicago','Paris','Moscow') and b[0] in PLACEBIG): return A('t',f'{b[0]}, {c[0]}',f'{b[1]}, {c[1]}'),g
        return A('t',*b),f
    m=OFPL.match(s,i)
    if m:
        c,g=span(s,m.end(),TOWN)
        if c:
            q=arg_e(s,m.end())
            return q if q[0] and q[0].k=='t' else (A('t',*c),g)
    m=AREAW.match(s,i)
    if m:
        c,g=span(s,m.end(),TOWN)
        if c:
            w=re.search('northern|southern|eastern|western|central|north|south|east|west|greater|downtown',m[0])[0]; q={'northern':('Northern','צפון'),'north':('Northern','צפון'),'southern':('Southern','דרום'),'south':('Southern','דרום'),'eastern':('Eastern','מזרח'),'east':('Eastern','מזרח'),'western':('Western','מערב'),'west':('Western','מערב'),'central':('Central','מרכז'),'greater':('Greater','אזור'),'downtown':('Downtown','מרכז העיר')}[w]; return A('t',f'{q[0]} {c[0]}',f'{q[1]} {c[1]}'),g
    for r,v in GEN:
        m=r.match(s,i)
        if m: return A('y',*v),m.end()
    m=re.match(r"(?:the )?(?:[Yy]eshiv(?:a|as|ah|at) |[Tt]almud [Tt]orah |[Cc]heder |[Kk]ollel |[Cc]ongregation |[Ss]hul |[Oo]rganization )?“([^”]{2,60})”(?: (?:weekly|magazine|newspaper|series|website|organization|project|institute|publishing house|yeshivah?|kollel|shul|synagogue|column|newsletter|radio program|program))?",s[i:])
    if m:
        z=INST.get(m[1]) or INST.get(m[1].replace('’',"'")); return (A('i',*z) if z else A('n',(re.match(r'(?:the )?((?:[Yy]eshiv\w+|[Tt]almud [Tt]orah|[Cc]heder|[Kk]ollel|[Cc]ongregation) )?',s[i:])[1] or '').replace('eshiva ','eshivas ').replace('eshivat ','eshivas ')+m[1],'')),i+m.end()
    m=re.match(r"(?:the )?((?:Chabad|Lubavitch|Chabad-Lubavitch|Chabad Lubavitch)(?: [Hh]ouse)?(?: Center)? (?:of|at|in|on) (?:the )?(?:[A-Z][\w’.-]*)(?: [A-Z][\w’.-]*)*)",s[i:])
    if m: return A('n',m[1],''),i+m.end()
    # (a name that's in no table: its own words, as they're written)
    m=NAME.match(s,i)
    if m:
        n=m[1]; k=re.search(r' (?:and|in|of|at|for|the)$',n)
        if k: n=n[:k.start()]
        if not NONAME.search(n) and (len(n)>3): return A('n',('the ' if THEN.search(n) and s[i:i+4]=='the ' else '')+n,''),i+m.start(1)-i+len(n)+(len(m[2] or '') if m.end(1)-m.start(1)==len(n) else 0)
    return None,i
THEN=re.compile(r"\b(?:Center|Centre|Library|Council|Association|Organization|Committee|Society|Federation|Union|Museum|Fund|Shul|School|Board|Agency|Authority|Congress|Parliament|Palisades|Hamptons|Bronx|University|Hospital|Company|Conference|Foundation|Institute|Jewish|Great|Central|Project)\b")
NAME=re.compile(r"(?:the |a )?((?:[A-Z][\w’.&”-]*|\d{2,3})(?: (?:(?:of|the|de|la|du|del|sur|on|for|HaKodesh|and the) )?(?:[A-Z][\w’.&-]*|\d{1,3}))*)( (?:[Yy]eshiva(?:s)?|[Oo]rganization|[Aa]ssociation|[Ii]nstitutions|[Ii]nstitute|[Nn]etwork|[Cc]heder|[Kk]ollel|[Pp]roject|[Ww]ebsite|[Mm]agazine|[Nn]ewspaper|[Ss]hul|[Cc]ommunity|[Cc]ongregation|[Cc]ompany|[Pp]ublishing [Hh]ouse|[Ss]eminary|[Ss]chool|[Pp]rogram|[Ff]oundation|[Hh]otel|[Rr]estaurant|chain|series|branch))?(?![\w’])")
NONAME=re.compile(r"^(?:Yamim Noraim|Nigleh|High Holidays|Chassid|Chassidus|Chassidic|Torah|Jewish|Judaism|Rabbi|R’|Reb|His|Her|Chabad|Lubavitch|Soviet|Holocaust|Geulah|Moshiach|Israeli|Russian|Hebrew|Yiddish|Kabbalah|Talmud|Gemara|Halacha|Halachah|Bible|Tanya|Rambam|Shiur|English|French|American|Early|Kashrus|Internet|Nazi|Nazis|God|Hashem|Mivtza|Mivtzoim|Beis|Yeshiva|Yeshivas|Tomchei Temimim|The|Anash|Shabbos|Orthodox|Kollel|Cheder|Synagogue|Shul|Talmud Torah|Bukharian|Georgian|Sephardic|Ashkenazi|Zionist|World|Dayanus|Gaon|Rogatchover)$|’s\b|\b57\d\d\b|\b(?:Chassid|Rabbi|Shliach|Wife|Son|Father|Daughter)\b")
PLACEBIG=set('''Lubavitch|Rostov|Riga|Warsaw|Otvotzk|Leningrad|Petersburg|Moscow|Kiev|Kharkov|Samarkand|Tashkent|Minsk|Vitebsk|Homel|Nevel|Kherson|Odessa|Nikolayev|Kremenchug|Poltava|Chevron|Yerushalayim|Tzfas|Tel Aviv|Kfar Chabad|Nachlas Har Chabad|Crown Heights|Lod|Haifa|Netanya|Bnei Brak|Ramat Gan|Petach Tikva|Rechovot|Be’er Sheva|Rishon LeZion|Paris|London|Berlin|Vienna|Budapest|Milan|Montreal|Toronto|Philadelphia|Pittsburgh|Chicago|Melbourne|Sydney|Lodz|Rochester|Caracas|Casablanca|Mohilev|Niezhin|Batumi|Givatayim|Gedera|Afula|Kiryat Gat|Kiryat Ata|Nof HaGalil|Arad|Rudnya|Liadi|Yekaterinoslav|Zaporozhye|Boro Park|New York|Brooklyn'''.split('|'))
# ---------- an English line -> the roles in it
QE=re.compile(r"(?:(?:a|an|the|one of the|among the|formerly|former|previously|currently|today|now|later|then|also|served as|serves as|was|is|as|long-?time|veteran|senior|elder|early|noted|well-known|renowned|prominent|leading|distinguished|popular|sought-after|prolific|famed|famous|great|young|junior|active|pioneering|first|second|third|last|current|present|acting|interim|founding|dedicated|devoted|beloved|outstanding|influential|respected|[Cc]hassidic|Chabad|Lubavitch|Lubavitcher|Jewish|Israeli|American|Russian|Torah|internationally|widely|world|full-time|part-time|unofficial|official|local|central|main|chief)\s+)+",re.I)
AND=re.compile(r"(?:,\s*(?:and\s+)?|\s+and\s+|\s*&\s*|/|\s+as well as\s+)")
PREP=re.compile(r"\s*,?\s*(?:(?:who (?:serves|served|lived|lives|worked|works)|serving|living|based|residing|located|originally|formerly|and|also|later|today|now)\s+)*(of|in|at|to|for|on|from|with|within|among|serving)\s+")
def norm_e(s):
    s=s.replace("'",'’').replace('Synagogue','Shul').replace('synagogue','shul').replace('yeshivah','yeshiva').replace('Yeshivah','Yeshiva').replace('Sta”m','STaM').replace('Sta“m','STaM').replace('STa”M','STaM').replace('STA”M','STaM')
    s=re.sub(r'(?<=[A-Za-z])["“”](?=[A-Za-z]{1,2}\b)','’’',s); s=re.sub(r"(?<![\w’])[’‘]([A-Z][^’‘“”]{2,40})’(?![\w])",r'“\1”',s); s=re.sub(r'"([^"]*)"',r'“\1”',s); s=re.sub(r' ,',',',s); s=re.sub(r"\bthe Holy Land\b|\bEretz HaKodesh\b",'Eretz Yisroel',s); s=re.sub(r'\s*\((?:[^()]*\d[^()]*|Chabad|Lubavitch)\)','',s)
    s=re.sub(r"(Tomchei T[’']?e?mimim),? Central(?: [Yy]eshiva)? (?=in (?!770|Crown|Brooklyn|New York))",r'\1 ',s)
    s=re.sub(r"\bChabad (?:[Cc]hassidim|[Cc]hasidim)\b",'Chabad community',s)
    s=re.sub(r"(?:(?<=\bof )|(?<=\bin )|(?<=\bto )|(?<=\bfor )|^)(?:the )?(?:Principality|(?:Turkish )?Republic|State|Jews|[Cc]hassidim|Jewish Ghetto) (?:of|in) (?=(?:the )?[A-Z])",'',s)
    s=re.sub(r"(?<!Congress of )(?<!Congress of the )(?<!Congress )\b(Georgian|Bukharian|Bukharan|Russian|Moroccan|Tunisian|Turkish|Persian|Yemenite|Romanian|Syrian) (?:Jewry|Jews)\b",r'\1 community',s)
    s=re.sub(r"\b(?:the )?National Committee for (?:the )?Furtherance of Jewish Education\b",'NCFJE',s); s=re.sub(r"\bEnglish-language Beis Moshiach\b",'Beis Moshiach',s); s=re.sub(r"\b([RKOS])oshei\b",r'\1oshei',s)
    s=re.sub(r"(?<=”) (?:community|congregation|kehill?ah?)\b",'',s)
    return re.sub(r'\s+',' ',s).strip(' .;,')
NOTNAME=re.compile(r"""(?:[Tt]he )?(?:Chassidic UN|Minyan of the Covenant|Seven Branches.*|Global Headquarters for Bringing.*|World Headquarters for Saving.*|A Platform.*|Abramovitz|Abdon|Activities|Aliyah(?: and.*)?|Anash(?: and.*)?|Ashkenazic?(?: Romanian)?|Avoseinu|Atid|Beinoni|Center(?: for.*)?|Chabad in .*|Chassidim.*|Chassidus|Children|Children of Israel|Commerce|Covenant|Damon|Hermon|Dayanus.*|Department.*|Descendants|Development.*|Division.*|Education|Encounter|English|Ezer|Friends|Furtherance.*|Israeli.*|Jews|Kfar|Library|Ministry.*|Minyan|Moroccan|North|South|East|West|Organi[sz]ation|Our Land.*|Park|Rabbanus|Ramat|Rashi|Rebbeim|Refugees|Regional Rabbinical Court|Relief Committee|Renewal|Research|Romanian|Shlichus|Shluchim(?: for Unity)?|Smicha|Soviet.*|Study of.*|Syrian|Talmud Torahs.*|Teachings.*|True|Tunisian|Turkish|Union|University|Vaad|Volunteers|Women|World|Yeshiva|Zal .*|Association(?: of Descendants)?|Committee.*|Council|Federation|Congress|Institute(?: for Research)?|National Committee|Central (?:Administration|Organization).*|Shiur (?:Alef|Beis|Gimmel|Daled)|Perlman|Descend.*|Cave.*|Hunter|Psychiatry|Community|Chevra|Anash|Machon|Merkaz|Keren|Otzar|Maor|STaM|Tanya|Rashbi|Rabbinic Ordination|Complete Redemption|Northern District|Southern District|Shevach.*|Workshops.*|Programs?|Series|Section|Branch|Board|Staff|Editorial.*|Unit|Project|Campaign|Movement|Group|Team|Class|Classes)$""")
MOSW=re.compile(r'(?:Anshei|Anshe|Ansh|Adas|Adass|Bnei|Bnai|Bnos|Ohel|Ohr|Or|Shaarei|Shaar|Toras|Tiferes|Chevra|Congregation|Kehill?as|Agudas|Bris|Kav|Etz|Ahavas|Ateres|Beth|Darkei|Neve Chabad|Yad|Mishkan|Mivtza|Mizrachi|Young)\b|.*(?:Movement|Fund|Center|Centre|Community|School|House)$')
NOTNAMEH=re.compile(r"(?:ארגון עליה.*|קהילת ה“.*|ההלכה והמנהג.*|ארגון ילדי|אוצר|מניין|סמיכה לרבנות|סדנאות.*|ספר התניא|האיחוד האירופי|קהילת האיחוד.*|מרכז העיר.*|מערכת ההוצאה.*|מרכז הלאומי.*|מרכז חב״ד לסטודנטים|הרבנים|ה?ארגון|ה?מכון|ה?מרכז|ה?ועד|ה?קהילה)$")
class Role:
    """roles that share what they're of: r their keys, a the A's, past: he was it once"""
    def __init__(s,r,a,past=0): s.r,s.a,s.past=r,a,past
    def __repr__(s): return f"<{'+'.join(s.r)} {s.a}{' past' if s.past else ''}>"
UNK=collections.Counter()
OPEN=re.compile(r"^(?:(?:The )?Rebbe’s |(?:(?:[A-Z][a-z]+|[Ee]arly|[Vv]eteran|[Ee]lder|[Ll]ongtime|Crown Heights|Tomchei Temimim|of|the|a|an|in) )*(?:[Cc]hassid|[Tt]amim|[Tt]almid|[Aa]lumnus|[Ss]tudent|[Ss]cholar|[Aa]nash member|[Bb]aal teshuvah|[Ss]urvivor|elder)(?: (?:of|in|at|from) (?:the )?[A-Z][\w’-]*(?: (?:the )?[A-Z][\w’-]*)*(?: and (?:the )?[A-Z][\w’-]*(?: [A-Z][\w’-]*)*)?)?(?:,? and (?:an? |the |later )?|, (?:an? |the )?|; (?:an? |the )?))")
def parse_en(s):
    """-> (roles, what's left unread)"""
    s=norm_e(s); i=0; out=[]
    for _ in range(3):   # ("Chassid in Rostov and", "The Rebbe’s": the role comes after)
        m=OPEN.match(s,i)
        if not m or RXE.match(s,i): break
        i=m.end()
    m=re.match(r"(?:Early |Veteran |Elder |Prominent |Former )?([A-Z][\w’-]*(?: [A-Z][\w’-]*){0,3}) (?=(?:Chassid and |communal |community |public )?[a-z])",s[i:])
    if m and town(m[1]) and not RXE.match(s,i):   # ("Crown Heights activist")
        z=re.sub(r'^Chassid and ','',s[i+m.end():]); q=RXE.match(z)
        if q: s=z[:q.end()]+' in '+m[1]+z[q.end():]; i=0
    while i<len(s):
        q=QE.match(s,i); j=q.end() if q else i; past=bool(re.search(r'former|previous',q[0],re.I)) if q else 0; m=None
        for z in((i,j) if q else (i,)):   # ("head of", "chief rabbi": the word may be the role's own)
            m=RXE.match(s,z)
            if m: break
        if not m: break
        roles=[m.lastgroup]; i=m.end()
        while 1:
            k=AND.match(s,i)
            if not k: break
            q=QE.match(s,k.end()); m=RXE.match(s,k.end()) or q and RXE.match(s,q.end())
            if not m: break
            roles.append(m.lastgroup); i=m.end()
        args=[]
        while 1:
            k=PREP.match(s,i)
            if not k: break
            a,e=arg_e(s,k.end(),roles[-1])
            if not a:
                UNK[' '.join(s[k.end():].split()[:5])]+=1; break
            a.p=k[1]; args.append(a); i=e
            k=EAT.match(s,i); i=k.end() if k and a.k in 'iny' else i
            while 1:   # ("in Moscow and Kiev")
                k=re.match(r"(?:,\s*(?:and\s+)?|\s+and\s+)(?:later |then |formerly |also )?(?:(?:in|of|at|to)\s+)?",s[i:])
                if not k or RXE.match(s,i+k.end()): break
                b,e=arg_e(s,i+k.end(),roles[-1])
                if not b or b.k!=a.k and not(b.k in 'iy' and a.k in 'iy'): break
                b.p=a.p; b.near='and'; args.append(b); i=e
                k=EAT.match(s,i); i=k.end() if k and b.k in 'iny' else i
        k=re.match(r",\s*(?=[A-Z])",s[i:])   # (", Crown Heights": where)
        if k:
            c,e=span(s,i+k.end(),TOWN)
            if c:
                b,e=arg_e(s,i+k.end())
                if b and b.k=='t' and re.match(r"\s*(?:$|[,;]|and\b)",s[e:]):
                    b.p='at' if args else 'in'; b.near='loc' if args else 0; args.append(b); i=e
        out.append(Role(roles,args,past))
        k=re.match(r"\s*(?:[,;]|and\b|&|-)\s*(?:and\s+)?",s[i:])
        if not k or not k[0].strip(): break
        if not (RXE.match(s,i+k.end()) or (q:=QE.match(s,i+k.end())) and RXE.match(s,q.end())): break
        i+=k.end()
    return out,s[i:].rstrip(' ,.;')
EAT=re.compile(r" (?:[Yy]eshiva(?:s)?(?: [Kk]e?tanah?| [Gg]edolah?)?|[Oo]rganization|[Aa]ssociation|[Ii]nstitutions?|[Ii]nstitute|[Nn]etwork|[Cc]heder|[Tt]almud [Tt]orah|[Kk]ollel|[Pp]roject|[Ww]ebsite|[Mm]agazine|[Nn]ewspaper|[Ss]hul|[Cc]ommunity|[Ss]eminary|[Ss]chool|[Pp]rogram|[Ff]oundation|[Cc]enter|branch|neighborhood|region)(?![\\w’])")

# what may be left at the end of a line without its having said something else
REST=re.compile(r"^(?:$|(?:and |or )?(?:also |later |then |former |formerly |a |an |the |one of the |among the )*(?:who|whose|whom|known|killed|murdered|died|exiled|arrested|imprisoned|during|under|since|from|until|before|after|between|through|with|in the (?:era|time|days|years|early|late|19|20|Soviet|underground|\d)|for (?:many|over|more|some|decades|years|about|\d)|at the time|of the previous|and (?:Chassid|chassid|elder|an? |one|friend|Holocaust|disciple|student|Torah scholar|prisoner|partisan|survivor|survivors|descendant|great|grand|son|father|brother|uncle|media|longtime|veteran|noted|known|his|her|the Rebbe)|(?:chassid|Chassid|elder|disciple|student|talmid|pupil|friend|father|son|brother|uncle|grandson|descendant|great-|grand|son-in-law|father-in-law|brother-in-law|member of (?:the )?[A-Z][a-z]+ family|tamim|alumnus|Tamim|Holocaust|survivor|prisoner|partisan)|killed|on behalf|born|son of|today|now|there|originally|based|living|Ukraine|Russia|Israel|USA|Brazil|N\\.Y))")
ALONE=set('presisrael shliach headshliach rav rosh mesivta roshkollel headmashpia mashpia headmashgiach kashmash mashgiach ram magid meishiv nosen chozer melamed mechanech teacher menruchni mengashmi menchin menahel mazkir meshamesh gabbai shamash chazzan tefillah koreh menagen shemuah sofer shochet mohel badchan composer singer musician dayan moreh horaah avbd posek shadar seforim teditor journalist historian lecturer photographer artist librarian writer askan gvir diamond business merchant doctor lawyer toen accountant engineer architect professor scientist psych yoetz therapist chosson kallah chaplain printer baker travel rebbe tokea designer butcher watch tailor politician kabbalist nshei researcher author'.split())
# ---------- a Hebrew line -> the roles in it
HP='(?:של |את |עבור |על ידי )?'
RALL='|'.join(v['y'] for v in ROLES.values() if v['y']!=r'\0')
GENH=_K((r'(?:אנ"ש|אנשי שלומנו|(?:ה)?קהי?לת? (?:אנ"ש|חב"ד|ליובאוויטש)|קהילות חב"ד|הקהילה החב"דית)',('c',['anash','אנ״ש'])),
 (r'(?:ה)?קהי?לה ה?(?:יהודית|מקומית|אשכנזית)|קהי?לת? היהודים|הקהילה',('c',['the kehillah','הקהילה'])),
 (r'(?:ה)?קהי?לה ה?ספרדית',('c',['the Sephardic kehillah','הקהילה הספרדית'])),
 (r'(?:יוצאי|עולי|קהי?לת(?: יוצאי| עולי)?) (?:גרוזיה|גאורגיה)|(?:ה)?קהי?לה ה?(?:גרוזינית|גאורגית)',('c',['the Georgian kehillah','קהילת יוצאי גאורגיה'])),
 (r'(?:יוצאי|עולי|קהי?לת(?: יוצאי| עולי)?) בוכרה|(?:ה)?קהי?לה ה?בוכרית|הבוכרים',('c',['the Bucharian kehillah','הקהילה הבוכרית'])),
 (r'(?:דוברי|קהי?לת דוברי) ה?רוסית|יוצאי ברית המועצות|יוצאי חבר ה?עמים|עולי (?:רוסיה|חבר העמים|ברית המועצות)',('g',['Russian speakers','דוברי רוסית'])),
 (r'(?:דוברי|קהי?לת דוברי) ה?צרפתית',('g',['French speakers','דוברי צרפתית'])),
 (r'(?:דוברי|קהי?לת דוברי) ה?אנגלית',('g',['English speakers','דוברי אנגלית'])),
 (r'(?:דוברי|קהי?לת דוברי) ה?ספרדית',('g',['Spanish speakers','דוברי ספרדית'])),
 (r'ה?ישראלים|קהי?לת הישראלים|דוברי ה?עברית',('g',['Israelis','ישראלים'])),
 (r'ה?סטודנטים',('g',['students','סטודנטים'])),
 (r'ה?(?:מטיילים|תרמילאים)(?: ישראלים| הישראלים)?',('g',['backpackers','מטיילים'])),
 (r'ה?(?:נוער|בני נוער)',('g',['youth','נוער'])),(r'ה?קיבוצים',('g',['the kibbutzim','הקיבוצים'])),
 (r'ה?ישיבה ה?קטנה|הישיבה הקטנה',('y',['the yeshiva ketana','הישיבה קטנה'])),(r'ה?ישיבה ה?גדולה',('y',['the yeshiva gedola','הישיבה גדולה'])),
 (r'(?:ה)?ישיבה|ישיבת חב"ד|ישיבת ליובאוויטש|הישיבה המקומית',('y',['the yeshiva','הישיבה'])),
 (r'ישיבות(?: חב"ד)?|ישיבות תומכי תמימים',('y',['yeshivos','ישיבות'])),
 (r'(?:ה)?(?:חיידר|ת"ת|תלמוד תורה)(?: חב"ד| המקומי)?',('y',['the cheder','החיידר'])),
 (r'(?:ה)?כולל(?: חב"ד)?(?: ה?מקומי| אברכים)?',('y',['the kollel','הכולל'])),
 (r'בית[ -]?ה?ספר(?: חב"ד| לבנות| המקומי| לבנים)*',('y',['the Chabad school','בית ספר חב״ד'])),
 (r'(?:ה)?(?:סמינר|בית רבקה)',('y',['the seminary','הסמינר'])),
 (r'בתי?[ -]חב"ד|ה?בית חב"ד',('y',['the Chabad house','בית חב״ד'])),
 (r'(?:מוסדות חב"ד|ה?מוסדות|מוסדות חינוך(?: חב"ד)?)',('y',['the Chabad mosdos','מוסדות חב״ד'])),
 (r'ה?מועצה ה?דתית',('y',['the religious council','המועצה הדתית'])),(r'ה?רבנות(?: המקומית)?',('y',['the rabbanus','הרבנות'])),
 (r'בית[ -]ה?כנסת(?: חב"ד| ליובאוויטש| המקומי| המרכזי)?|בית המדרש',('y',['the Chabad shul','בית כנסת חב״ד'])),
 (r'ה?מקוו?ה|מקוואות',('y',['the mikveh','המקווה'])),
 (r'גני?(?: ה?ילדים)? ?חב"ד|גני ה?ילדים|ה?גנים',('y',['the Chabad gan','גן חב״ד'])))
KINDH=_K((r'(?:ישיבת |ה?ישיבה |ישיבות )?(?:ה?(?:קטנה|גדולה|מרכזית) )*(?:תומכי[ -]תמימים|תות"ל)(?: ליובאוויטש)?(?: ה?(?:מרכזית|קטנה|גדולה))* ',['Tomchei Temimim {}','תומכי תמימים {}']),
 (r'(?:ישיבת |ה?ישיבה )(?:חסידי )?(?:חב"ד|ליובאוויטש)(?: ליובאוויטש)? ',['Yeshivas Chabad {}','ישיבת חב״ד {}']),
 (r'(?:ה?ישיבה ה?גדולה)(?: חב"ד| ליובאוויטש)* ',['Yeshiva Gedola {}','ישיבה גדולה {}']),
 (r'(?:ה?ישיבה ה?קטנה)(?: חב"ד| ליובאוויטש)* ',['Yeshiva Ketana {}','ישיבה קטנה {}']),
 (r'(?:תלמוד תורה|ת"ת|ה?חיידר|חדר)(?: חב"ד| ליובאוויטש)* ',['Cheder Chabad {}','תלמוד תורה חב״ד {}']),
 (r'(?:קעמפ|מחנה) גן ישראל ',['Camp Gan Israel {}','קעמפ גן ישראל {}']),(r'בית רבקה ',['Beis Rivkah {}','בית רבקה {}']),
 (r'(?:בית|מוסדות) חב"ד ',['Chabad of {}','בית חב״ד {}']))
LEADH=re.compile(r'(?:ה?(?:עיר|עיירה|מושב|מושבה|קיבוץ|ישוב|יישוב|שכונה|מדינה|אי|מחוז|אזור|כפר|קהילה)|ערי|שכונת|קהי?לת|קהי?לות|עיירת|מדינת|היישוב הקהילתי|רחבי|מרכז|צפון|דרום|מזרח|מערב)(?: [הו]?(?:החרדית|הקהילתי|הדתי))? ')
NAMEDH=re.compile(r'(ישיבת|כולל|תלמוד תורה|ת"ת|חיידר|בית הכנסת|בית כנסת|בית מדרש|בית המדרש|קהי?לת|ארגון|עמותת|מוסדות|מכון|מוסד|הוצאת|הוצאת הספרים|מערכת|ספר|הספר|ספרי|סדרת|עיתון|העיתון|שבועון|ירחון|כתב העת|אתר|רשת|קרן|חברת|תזמורת|מגזין|מדרשת|סמינר|אולפנת|מרכז|אגודת|ועד|חנות|אוניברסיטת) (["“]?[^,;.()]{2,48}?["”]?)(?=$|[,;.()]| ו(?:ה|מ|ב)?(?:'+RALL+r')| ב(?=[א-ת]{3})| של | על | ש(?=[א-ת]{3})| לשעבר| וכן)')
def spanh(t,D,n=8):
    w=[(m.start(),m.end()) for m in re.finditer(r'\S+',t[:120])][:n]
    if not w or w[0][0]: return None,0
    for k in range(len(w),0,-1):
        z=t[:w[k-1][1]].rstrip('.,;:)'); q=hq(z)
        if q in D and len(q)>2: return D[q],len(z)
    return None,0
R770=re.compile(r'(?:(?:ישיבת )?תומכי תמימים(?: ה?מרכזית)?(?: -)? (?:ב)?|ה?ישיבה (?:ה?מרכזית )?(?:ב|של )?|בית מדרשו של (?:הרבי|רבינו) (?:ב)?|בית חיינו(?: -| ב)? ?|בית הכנסת )?770(?!\w)')
def arg_h(s,i):
    """what's named at i in a Hebrew line -> (A, where it ends)"""
    m=re.match(HP,s[i:]); i+=m.end(); best=None
    for cut in(0,1,2):
        if cut and (s[i+cut-1:i+cut] not in tuple('בלמהכ') or not s[i+cut:i+cut+2].strip()): break
        t=s[i+cut:]; c=[]
        for r,k in RBH:
            m=r.match(t)
            if m and not re.match(r"[א-ת\"']",t[m.end():m.end()+1]): c.append((m.end(),A('r',*REBBE[k])))
        m=R770.match(t)
        if m: c.append((m.end(),A('i','770','770')))
        for r,v in KINDH:
            m=r.match(t)
            if m:
                for q in(0,1,2):
                    if q and t[m.end()+q-1:m.end()+q] not in tuple('בה'): break
                    x,n=spanh(t[m.end()+q:],TOWNH,4)
                    if x and x[0]!='770': c.append((m.end()+q+n,A('i',v[0].format(x[0]),v[1].format(x[1])))); break
        x,n=spanh(t,INSTHQ)
        if x: c.append((n,A('i',*x)))
        x,n=spanh(t,TOWNH,4)
        if x:
            m=re.match(r', ?ב?',t[n:]); y,k=spanh(t[n+m.end():],TOWNH,3) if m else (None,0)
            if y and (y[0] in AREA or y[0] in('Brooklyn','Manhattan','New York','Yerushalayim','Tel Aviv','Haifa','London')) and x[0]!=y[0] and x[0] not in PLACEBIG and x[0] not in AREA: c.append((n+m.end()+k,A('t',f'{x[0]}, {y[0]}',f'{x[1]}, {y[1]}')))
            else: c.append((n,A('t',*x)))
        m=LEADH.match(t)
        if m:
            for q in(0,1):
                x,n=spanh(t[m.end()+q:],TOWNH,4) if not q or t[m.end():m.end()+1] in tuple('בה') else (None,0)
                if x: c.append((m.end()+q+n,A('t',*x))); break
        for r,(k,v) in GENH:
            m=r.match(t)
            if m and not re.match(r"[א-ת\"']",t[m.end():m.end()+1]): c.append((m.end(),A(k,*v)))
        m=NAMEDH.match(t)
        if m and not c:
            h=heb(m[2].strip('"“” ')); k={'ספר':'w','הספר':'w','ספרי':'w','סדרת':'w'}.get(m[1],'n')
            if len(h)>2 and not re.match(r'ה?(?:ישיבה|תורה|מוסדות|ספרים|קהילה|חסידות)$',h): c.append((m.end(),A(k,'',(h if k=='w' else m[1]+' '+h))))
        for n,a in c:
            if best is None or i+cut+n>best[1]: best=(a,i+cut+n)
    return best or (None,i)
KINH=re.compile(r"ו?(?:ה?בן |ה?בת |בנו|בתו|נכד|נין|חתנו?|חתן|אביו?|אבי |אמו|אחיו?|אחי |אחות|גיסו?|דודו?|סבו|סבא|תלמידו|תלמיד |תלמידי|אשתו|אשת |רעיית|אלמנת|בעלה|צאצא|מצאצאי|ממשפחת|משפחת|אב ל|אם ל|קרוב|יליד|נולד|נפטר|נרצח|נהרג|נספה)")
NEXTH=re.compile(r'[,;]|\. | ו(?=(?:'+RALL+r')(?![א-ת"\']))')
FILLH=re.compile(r"[,;.\-– ]*(?:ו(?:כן )?|וגם )?(?:(?:כ|גם|אף|היה|היתה|הייתה|כיהן כ|כיהנה כ|שימש כ|שימשה כ|משמש כ|משמשת כ|מכהן כ|מכהנת כ|לשעבר|כיום|בעבר|אחד|אחת|ה?ידוע|ה?נודע|ה?ראשון|ה?ראשונה)\s*)*")
ENDH=re.compile(r"\s*(?:$|[,;.\-–])| (?:ו|ש|אשר|לשעבר|וכן|כיום|בעבר|בשנים|משנת|עד |מאז|במשך|בתקופת|בזמן|לצד|יחד|לפני|אחרי|בראשית|תחת)")
def parse_he(s):
    """-> (roles, what's left unread)"""
    s=nq(s).replace('״','"').replace('׳',"'").replace('־','-'); s=re.sub(r'\([^()]*\)','',s); s=re.sub(r'\s+',' ',s).strip(' .;,'); i=0; out=[]; left=[]
    while i<len(s):
        j=i+FILLH.match(s[i:]).end(); m=RXH.match(s,j)
        if not m:
            for z in(i,re.match(r'[,;.\-– ]*ו?',s[i:]).end()+i):
                m=RXH.match(s,z)
                if m: break
        if not m:
            if KINH.match(s,j): left.append(s[j:]); break
            k=NEXTH.search(s,j+1); left.append(s[j:k.start() if k else len(s)])   # (what isn't a role: to the next comma, or "and" with one)
            if not k: break
            i=k.start()+(1 if k[0][0] in ',;.' else 0); continue
        roles=[m.lastgroup]; i=m.end()
        while 1:
            k=re.match(r"(?:, ?| )(?:וכ|וה|ו)|, ?",s[i:]); m=RXH.match(s,i+k.end()) if k else None
            if not m: break
            roles.append(m.lastgroup); i=m.end()
        args=[]
        while i<len(s):
            k=re.match(r" (?:ראשי |מרכזי |ו?ותיק |הרבי |חב\"ד |כיום |לשעבר |בעבר )*",s[i:])
            if not k: break
            a,e=arg_h(s,i+k.end())
            if not a: break
            args.append(a); i=e; k=re.match(r' (?:שב|אשר ב)',s[i:])   # ("in Milan that's in Italy")
            if k and a.k=='t':
                x,n=spanh(s[i+k.end():],TOWNH,3)
                if x: args.append(A('t',*x)); i+=k.end()+n
            while 1:
                k=re.match(r"(?:, ?|)(?: ?וב| ?ול| ו)|, (?=[בל])",s[i:])
                if not k or RXH.match(s,i+k.end()): break
                b,e=arg_h(s,i+k.end()-(1 if k[0][-1] in 'בל' else 0))
                if not b or b.k!=a.k and not(b.k in 'iyn' and a.k in 'iyn'): break
                b.near='and'; args.append(b); i=e
        r=Role(roles,args,0); r.cut=not ENDH.match(s[i:]); out.append(r)
        if r.cut: k=NEXTH.search(s,i); left.append(s[i:k.start() if k else len(s)]); i=k.start() if k else len(s)
    return out,' | '.join(z.strip() for z in left if z.strip())
# ---------- and back, in the words above
ONLYOF=set('hanhala editors staff vchair chair vpres president treasurer secretary spokes cofounder founder head director member ceo deputy publisher translator owner tehillim council politician mayor dmayor'.split())
CONS={'shliach':'שליח','rosh':'ראש'}
def bh(h,p='ב'):   # (the letter before a Hebrew name)
    if h[0]=='ו' and h[1:2]!='ו': h='ו'+h
    if re.match(r'[A-Za-z0-9“]',h): return p+'־'+h
    return p+h[1:] if h[0]=='ה' and re.match(r'(?:המרכז |הרפובליקה|הכותל|הפיליפינים|הקריות|הישיבה|החיידר|הכולל|הקהילה|הסמינר|המתיבתא|המועצה|הרבנות|המקווה|הקריות|הקיבוצים|האיים|הערבה|העיר העתיקה|המושבה|הגבעה|השומרון|המבצר|הדרום|הצפון|הבירה)',h) else p+h
THE=set('Soviet Union|United States|Krayot|Shomron|Old City|Bronx|Netherlands|Gaza Strip|Central Arava|German Colony|Lower East Side|Upper East Side|Upper West Side|Lower Galilee|Upper Galilee|Galilee|Negev|Golan Heights|Twin Cities|Caribbean|Hamptons|Philippines|Bahamas|Dominican Republic|United Kingdom|Virgin Islands|Czech Republic|United Arab Emirates|Poconos|Catskills|Netherlands|Taanachim'.split('|'))
MENONLY=set('ram magid meishiv nosen rosh roshkollel mesivta headmashgiach mashgiach sofer shochet mohel chazzan gabbai shamash dayan moreh horaah avbd posek chiefrav rav tefillah koreh tokea chozer shadar menruchni'.split())
CROLE=set('shliach headshliach rav chiefrav mashpia headmashpia gabbai shamash dayan moreh horaah avbd chair vchair president vpres treasurer secretary director ceo founder cofounder head chazzan sofer shochet mohel posek spokes'.split())   # (who's said to be something of anash)
BIGT=PLACEBIG|set('Buenos Aires|Rio de Janeiro|Los Angeles|Johannesburg|Antwerp|Brussels|Miami|Boston|Detroit|Manchester|Vilna|Dnepr|Madrid|Amsterdam|Poland|Lubavitch|Kfar Chabad|Brunoy|Kiryat Malachi|Migdal HaEmek|Elad|Beit Shemesh|Beitar Illit|Emmanuel|Teveria|Cholon'.split('|'))
SEVEN=set('gabbai shamash chazzan photographer librarian menruchni mengashmi'.split())
def fam(e,h):
    """a branch of Tomchei Temimim: "Tomchei Temimim Kremenchug", but "Tomchei Temimim in Russia" """
    m=re.search(r'Tomchei Temimim (in )?([A-Z][^,]*?)(?= and |,|$)',e); n=re.search(r'תומכי תמימים (?!ו)([^,]+?)(?=,|$)',h); t=town(m[2]) if m else None
    if t and t[0]==m[2]:
        land=t[0] in AREA; e=e[:m.start()]+'Tomchei Temimim '+('in ' if land else '')+('the ' if t[0] in THE else '')+t[0]+e[m.end():]
        if n and n[1] in(t[1],bh(t[1])): h=h[:n.start()]+'תומכי תמימים '+(bh(t[1]) if land else t[1])+h[n.end():]
    return e,h
CUTOK=set('headmashpia mashgiach dayan mohel sofer rav shliach mashpia melamed mechanech gabbai shochet maggid magid ram roshkollel rosh teacher speaker lecturer author'.split())
def lst(v,e): v=[z for i,z in enumerate(v) if z and z not in v[:i]]; return (v[0] if len(v)==1 else ', '.join(v[:-1])+(' and '+v[-1] if e else (' ו־' if re.match(r'[A-Za-z0-9“]',v[-1]) else ' ו')+v[-1])) if v else ''
def again(r,k,a,w):
    q=Role(k,a,r.past); q.cut=getattr(r,'cut',0); return say(q,w)
def say(r,w=0):
    """a Role -> [English, Hebrew] ('' where a language can't say it)"""
    q=[]
    for k in r.r:
        if not any(ROLES[k]['e'][0]==ROLES[z]['e'][0] or ROLES[k]['h'][0]==ROLES[z]['h'][0] for z in q): q.append(k)
    if len(q)<len(r.r): r=Role(q,r.a,r.past)
    cut=getattr(r,'cut',0); bad=[a.k in 'in' and bool(NOTNAME.match(a.e) or NOTNAMEH.match(a.h)) for a in r.a]
    if any(bad):   # (not a name: "the Association")
        if r.r[-1] not in CUTOK and any(b and x+1<len(r.a) and r.a[x+1].near!='and' and r.a[x+1].k in 'in' for x,b in enumerate(bad)): return ['','']
        r=Role(r.r,[a for a,b in zip(r.a,bad) if not b],r.past); r.cut=cut=1
    if cut and r.r[-1] not in CUTOK and not any(a.k in 'inurcw' for a in r.a): return ['','']
    if any(a.k=='y' for a in r.a) and any(a.k=='c' for a in r.a): z=[a for a in r.a if a.k!=('c' if any(a.k=='c' and a.h=='אנ״ש' for a in r.a) else 'y')]; q=Role(r.r,z,r.past); q.cut=cut; return say(q,w)
    hcut=0
    for x,y in zip(r.a,r.a[1:]):   # ("Karop and Kozelets": both are towns)
        if x.k=='n' and y.k=='t' and not x.h and (y.near=='and' or y.e in AREA and len(x.e.split())<3 and not INAME.match(x.e) and not INS.search(x.e) and not MOSW.match(x.e)): x.k='t'; hcut=1
    if w and any(k in MENONLY for k in r.r): return ['','']   # (the line tells of her husband)
    if any(a.k=='y' for a in r.a) and not any(a.k in 'tinucr' for a in r.a if a.k!='y'):   # ("the kollel": which?)
        a=[a for a in r.a if a.k!='y']; k=[x for x in r.r if x in ALONE]; return again(r,k,a,w) if k else ['','']
    if r.a and r.a[0].k=='c' and r.r[-1] in CROLE: r.a=[a for a in r.a if not(a.k in 'inu' and a.near=='and')]
    if any(a.k=='c' for a in r.a) and (any(a.k in 'inu' for a in r.a) or r.r[-1] not in CROLE): r=Role(r.r,[a for a in r.a if a.k!='c'],r.past)
    if r.a and all(a.k=='c' and a.h in('אנ״ש','הקהילה') for a in r.a): z=[k for k in r.r if k in ALONE]; return again(r,z,[],w) if z else ['','']   # (whose rav: of which town?)
    if not r.a and not any(k in ALONE for k in r.r): return ['','']
    K=[ROLES[k] for k in r.r]; last=r.r[-1]; E=[k['e'][w] for k in K]; H=[k['h'][w] for k in K]
    E=[E[0]]+[z if z[:2] in('CE',) else z[0].lower()+z[1:] for z in E[1:]]; of=K[-1]['p']=='of'
    g=[a for a in r.a if a.k=='g']; t=[a for a in r.a if a.k=='t']; m=[a for a in r.a if a.k in 'inyu']; c=[a for a in r.a if a.k=='c']; rb=[a for a in r.a if a.k=='r']; wk=[a for a in r.a if a.k=='w']
    e=(lst(E,1) if len(E)<3 else ', '.join(E[:-1])+' and '+E[-1]); h=(lst(H,0)); eok=hok=1
    if any(a.k=='y' for a in m) and any(a.k in 'inu' for a in m) and not any(a.near=='and' for a in m): m=[a for a in m if a.k!='y']
    names=' '.join(a.e for a in m); hnames=' '.join(a.h for a in m); te=[]; th=[]
    t=[a for a in t if not(a.e=='United States' and any(b.e.split(', ')[-1] in AREA for b in t if b is not a))]
    for a in t:
        for v,z,q in((te,a.e,names),(th,a.h,hnames)):
            if not z or z.split(', ')[0] in q: continue
            if v is te and z.split(', ')[0] in THE and not te: z='the '+z
            if v and a.near!='and' and z.split(', ')[-1] not in v[-1] and not(a.e.split(', ')[0] in BIGT and t[t.index(a)-1].e.split(', ')[0] in BIGT): v[-1]+=', '+z
            elif z not in v: v.append(z)
    if last=='shliach' or last in('gabbai','shamash') and (m or t): rb=[]
    if any(a.e.startswith('Tzach') for a in m):
        if last=='rav': return ['','']
        if te and te!=['Eretz Yisroel']: m=[A(a.k,'Tzach','צעירי אגודת חב״ד',a.p,a.near) if a.e=='Tzach in Eretz Yisroel' else a for a in m]
    if rb:
        if last in('mazkir','meshamesh','chozer','teacher','melamed','shadar','gabbai','librarian','shochet','photographer'): e+=' of '+lst([a.e for a in rb],1); h+=' של '+lst([a.h for a in rb],0)
        else: return ['','']
    if wk:
        we=[a.e for a in wk if a.e]; wh=[a.h for a in wk if a.h]
        if last in('author','editor','edchief','translator','publisher','seforim','writer'):
            e=e+' of '+lst([f'“{z}”' for z in we],1) if we else e if last not in('author','translator','publisher') else ''; h=h+' '+lst([f'“{z}”' for z in wh],0) if wh else h if last not in('author','translator','publisher') else ''
        elif last in ONLYOF: return ['','']
    if m:
        me=[]; mh=[]
        for a in m:
            for v,z,o in((me,a.e,' of '),(mh,a.h,' של ')):
                if z and v and a.near!='and' and a.p=='of': v[-1]+=o+z
                elif z: v.append(z)
        seven='770' in me and last in SEVEN
        if me: e+=(' at ' if m[0].k=='u' or '770' in me and (seven or not of) else ' of ' if of else ' in ')+lst(me,1)
        elif last not in ALONE: e=''
        if mh:
            z=lst(mh,0)
            if last=='rosh': h=h[:-5]+(z if z.startswith('ישיבת') else 'ה'+z[1:] if z.startswith('הישיב') else ('ישיבת '+z if not z.startswith('ישיב') else z)) if h.endswith('ישיבה') else h+' '+z
            elif seven: h+=' '+bh(z)
            elif last=='rav': h+=' '+(z if re.match(r'(?:קהילת|בית)',z) else bh(z))
            elif last in('hanhala','editors'): h={'hanhala':'חבר הנהלת ','editors':'חבר מערכת '}[last] .replace('חבר','חברת' if w else 'חבר')+z if len(H)==1 else h[:-1 if h.endswith('הנהלה') else None]+('ת ' if h.endswith('הנהלה') else ' ')+z
            elif last in('owner',): h+=' של '+z
            elif last=='member': h+=' '+bh(z)
            elif last=='staff': h=('חברת' if w else 'חבר')+' צוות '+z if len(H)==1 else h+' '+z
            elif of and last not in('avbd','headshliach','chiefrav','shochet'): h+=' '+(z if z[0]!='ה' or re.match(r'(?:הו|הח)',z) else z)
            else: h+=' '+bh(z)
        elif last not in ALONE: h=''
    if c and e and h:
        z=c[0]; an=z.h=='אנ״ש'
        if an and last in('founder','cofounder','director','chair','vchair','ceo','head','president','vpres','treasurer','secretary','spokes'): z=A('c','the Chabad kehillah','קהילת חב״ד')
        e+=(' for ' if last in('sofer','shochet','mohel') else ' of ')+z.e; q=z.h if z.h!='אנ״ש' else 'קהילת אנ״ש'
        h+=(' של ' if last in('chiefrav','avbd') else ' ')+(q if last in('mashpia','headmashpia','rav','chiefrav','avbd','gabbai','shamash','director','ceo','chair','vchair','president','vpres','treasurer','secretary','spokes','founder','cofounder','head') else bh(q,'ל') if last in('headshliach','shliach') else bh(q))
    if g and e and h: e+=(' to ' if last=='shliach' else ' for ')+lst([a.e for a in g],1); h+=' '+lst([bh(a.h,'ל') if a.h[0]!='ה' else 'ל'+a.h[1:] for a in g],0)
    if last=='member' and c: 
        k=[x for x in r.r if x!='member']; return again(r,k,r.a,w) if k else ['','']
    e0,h0=e,h
    if te or th:
        first=not(m or c or g or rb or wk or cut)
        if first and last in ONLYOF and last not in('mayor','dmayor','council'): 
            k=[x for x in r.r if x not in ONLYOF]; return again(r,k,r.a,w) if k else ['','']
        if te: e+=(' of ' if first and of and last not in('rosh','roshkollel','menahel','shadar','gabbai','shamash','chazzan','photographer','librarian','historian','researcher','seforim','author','editor','edchief','menruchni','mengashmi','menchin') else ' in ')+lst(te,1)
        e=e.replace(' in the Kosel',' at the Kosel').replace('at University of','at the University of')
        if th:
            z=lst(th,0)
            h+=(' '+bh(z)) if hcut or not(first and of) or last in('rosh','roshkollel','menahel','headshliach','shadar','gabbai','shamash','chazzan','photographer','librarian','historian','researcher','seforim','author','editor','edchief','menruchni','mengashmi','menchin') else ' של '+z
            if first and last=='rav' and not hcut: h=re.sub(r'^רב(?= של )','רבה',h)
            if first and last=='mayor': h='ראש העיר '+z
            if first and last=='dmayor': h='סגן ראש העיר '+z
            if first and last=='council': h='חבר מועצת העיר '+z
            if first and last=='president': h='נשיא '+z
    if not e0: e=''
    if not h0: h=''
    if not r.a:
        if r.r==['author']: return ['Author','סופר']
        k=[x for x in r.r if x in ALONE]
        if not k: return ['','']
        if len(k)<len(r.r): return again(r,k,[],w)
    e=re.sub(r'\bthe the\b','the',re.sub(r'(?<= )The (?!Moshiach Times|Daily Sicha|Hague|Jewish Learning Group|Algemeiner)','the ',e)); h=h.strip(); e,h=fam(e,h); e=re.sub(r'(?<= )Of (?=[Tt]he )','of ',re.sub(r'\b((?:Rova|Shikun|Ramat|Neve|Kiryat|Givat) \w+) in (?=[A-Z])',r'\1, ',e)).replace('of Global Siyum','of the worldwide Siyum'); h=h.replace('חבר בהכנסת','חבר כנסת').replace('חברת בהכנסת','חברת כנסת')
    if e.count('“')!=e.count('”'): e=re.sub('[“”]','',e)
    if h.count('“')!=h.count('”'): h=re.sub('[“”]','',h)
    if r.past and e: e='Formerly '+(e if e[:2]=='CE' else e[0].lower()+e[1:])
    if r.past and h: h='לשעבר '+h
    return [e.strip(),h.strip()]
def prune_e(R,rest):
    """what the English reader took, without a last name cut in its middle"""
    raw=rest; rest=rest.strip(' ,.;')
    if not R or not rest or REST.match(rest): return R
    r=R[-1]; bad=not re.match(r"\s*(?:[,;.–-]|(?:and|or|who|which|where|in|at|on|for|to|from|with|during|near|under)\b)",raw) and re.match(r"\s*[\w“’(”]",raw)
    if bad:
        a=r.a[:-1] if r.a else []
        R=R[:-1]+([Role(r.r,a,r.past)] if a or any(k in ALONE for k in r.r) else [])
    elif re.match(r'(?:in|at|on|for|to|of)\b',rest) and not r.a and not any(k in ALONE for k in r.r): R=R[:-1]
    return R
# ---------- a mosad by either of its names -> [English, Hebrew] as it's said, one name for one place; None where it isn't told
FIXQ={re.sub(r"['’‘]",'’',k):v for k,v in FIX.items()}
MOS=[(re.compile(r"(?:The )?(?:Yeshivas? )?Tomchei Te?mimim (?:in |of )?(.+)$"),'Tomchei Temimim {}','תומכי תמימים {}'),(re.compile(r"(?:Yeshivas? )?Achei Temimim (.+)$"),'Achei Temimim {}','אחי תמימים {}'),
 (re.compile(r"(?:Yeshivas )?Chassidei Chabad(?: Lubavitch)? (.+)$"),'Yeshivas Chabad {}','ישיבת חב״ד {}'),(re.compile(r"Talmud Torah (?:Chabad )?(.+)$"),'Cheder Chabad {}','תלמוד תורה חב״ד {}'),
 (re.compile(r"(?:Beis|Beth) Rivkah? (.+)$"),'Beis Rivkah {}','בית רבקה {}'),(re.compile(r"(?:Beis|Beit) Chana (.+)$"),'Beis Chana {}','בית חנה {}'),(re.compile(r"Yeshiva(?:h|s)? Gedolah?(?: Lubavitch)? (.+)$"),'Yeshiva Gedola {}','ישיבה גדולה {}'),(re.compile(r"Yeshiva(?:h|s)? Ke?tanah?(?: Lubavitch)? (.+)$"),'Yeshiva Ketana {}','ישיבה קטנה {}')]
def mosad(e,h=''):
    e=re.sub(r"['’‘]",'’',bare(e or '')).strip()
    if e in FIXQ: return FIXQ[e] and list(FIXQ[e])
    if not e and h:
        q=INSTHQ.get(hq(h)) or INSTHQ.get(hq(re.sub('^ישיבת ','',h))); return list(q) if q else None
    for r,a,b in MOS:
        m=r.match(e); t=town(m[1]) if m else None
        if t: return [a.format(t[0]),b.format(t[1])]
    if e in INST: return list(INST[e])
    e,h=yname(re.sub('^The ','',e),h or ''); m=re.match(r'Talmud Torah (.+)$',e)
    if m: e='Cheder '+m[1]
    return [e,h] if e and h else None
# ---------- places: a field of the box, or a few words -> [[English, Hebrew], ...]
NB={e for e in PLACE if any('eighborhood' in c for c in CATE.get(e,()))}; NBT={v[0] for v in (town(e) for e in NB) if v}|{'Crown Heights','Boro Park','Flatbush','Williamsburg','Flushing','Geulah','Meah Shearim','Sanhedria','Har Nof','Ramot','Gilo','Bayit VeGan','Neve Yaakov','Ramat Shlomo','Old City','Ramat Aviv','Jaffa'}
CITYN={'Yerushalayim','Tel Aviv','Haifa','London','Paris','Brooklyn','New York','Manhattan','Queens','Bronx','Los Angeles','Chicago','Melbourne','Sydney','Buenos Aires','Moscow','Budapest','Montreal','Toronto','S. Paulo','Be’er Sheva','Tzfas','Lod','Netanya','Petersburg','Kfar Chabad','Rishon LeZion','Petach Tikva','Bnei Brak'}
OWNCITY={'Crown Heights','Boro Park','Flatbush','Williamsburg','Brooklyn','Manhattan','Queens','Bronx','Staten Island'}
ALONECITY=PLACEBIG|set('S. Paulo|Buenos Aires|Rio de Janeiro|Los Angeles|Johannesburg|Antwerp|Brussels|Miami|Boston|Detroit|Cleveland|Baltimore|Frankfurt|Zurich|Manchester|Krakow|Vilna|Kovno|Dnepr|Hamburg|Marseille|Lyon|Rome|Madrid|Amsterdam|Copenhagen|Stockholm|Hong Kong|Bangkok|Tokyo|Shanghai|Istanbul|Athens|Prague|Houston|Dallas|San Francisco|Seattle|Atlanta|Washington|Vancouver|Cape Town|Tbilisi|Tallinn|Almaty|Bobruisk|Polotzk|Disna|Klimovitch|Homel|Brunoy|Dublin|Mexico City|Bogota|Lima|Santiago|Montevideo|Cincinnati|Bronx|Kutaisi|Petropolis'.split('|'))
LKS=re.compile(r'\[\[([^\]|]+)(?:\|([^\]]*))?\]\]'); WTAG=re.compile(r"\{\{[^{}]*\}\}|'''?|<[^>]+>")
def places(v,n=9):
    v=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->','',v or '',flags=re.S); v=re.sub(r'<br ?/?>|\n[*#:]*','; ',v); v=WTAG.sub('',v); v=re.sub(r'\(([^()]*\[\[[^()]*)\)',r', \1',v); v=re.sub(r'\([^()]*\)','',v)
    v=LKS.sub(lambda m:(m[1] if town(m[1].split('#')[0]) else m[2] or m[1]).replace(',','‚').split('#')[0],v); out=[]
    for part in re.split(r';|\bthen\b|\blater\b|\bafterwards\b',v):
        g=[]
        for z in re.split(r',\s*|\s+and\s+(?=[A-Z])|\s*/\s*|\s+-\s+',part):
            z=re.sub(r'\s*(?:from|until|since|in|at|during|around|as of) (?:the )?(?:\d{3,4}|5\d).*$','',z.replace('‚',',')).strip(' .'); m=re.match(r"(near(?: the)?|next to|outside|formerly|[Oo]ld City of|the (?:city|town|village|shtetl) of|both in|in|childhood in|born in|originally(?: from)?)\s+",z,re.I); w=m[1].lower() if m else ''; z=z[m.end():] if m else z
            t=town(z) or (town(z.split(',')[0]) if ',' in z else None)
            if not t: continue
            land=t[0] in AREA
            if w=='old city of' and t[0]=='Yerushalayim': g.append(['Old City','העיר העתיקה',0,'Old City']); continue
            if g and land:
                p=g[-1]
                if p[2]: continue   # (a state, and its country)
                if p[3] in ALONECITY or p[3] in OWNCITY or t[0] in('Eretz Yisroel','United States') or p[3]==t[0] or ', ' in p[0]: continue
                p[0]+=', '+t[0]; p[1]+=', '+t[1]; continue
            if g and g[-1][3] in NBT and t[0] in CITYN and ', ' not in g[-1][0]:
                if g[-1][3] in OWNCITY or t[0]=='Tel Aviv' and g[-1][3]=='Jaffa': g[-1][3]=t[0]; continue
                g[-1][0]+=', '+t[0]; g[-1][1]+=', '+t[1]; g[-1][3]=t[0]; continue
            if g and g[-1][3] in OWNCITY and t[0] in('Brooklyn','New York'): continue
            near=w.startswith('near') or w in('next to','outside'); g.append([('Near ' if near else '')+t[0],('ליד ' if near else '')+t[1],1 if land else 0,t[0]])
        for q in g:
            if [q[0],q[1]] not in out: out.append([q[0],q[1]])
    if any(z[0].split(', ')[0] not in AREA for z in out): out=[z for z in out if z[0] not in('Eretz Yisroel','United States','Europe')]
    return out[:n]
# (where one's buried: the known batei hachaim by name, else the town)
BUR=[(re.compile(x,re.I),e,h) for x,e,h in ((r'rebbetzins','Ohel of the Rebbetzins, Lubavitch','אוהל הרבניות, ליובאוויטש'),(r'montefiore.*philadelphia','Montefiore Cemetery, Philadelphia','בית העלמין מונטיפיורי, פילדלפיה'),
 (r'(?:near|next).*(?:ohel|tziyun).*(?:montefiore|frierdiker)|montefiore.*(?:near|next).*(?:ohel|tziyun)|^near the ohel$','Montefiore Cemetery, near the Ohel','בית העלמין מונטיפיורי, ליד האוהל'),(r'montefiore|agudas chassidei chabad section','Montefiore Cemetery','בית העלמין מונטיפיורי'),
 (r'(?:chabad section|colel chabad).*(?:mount of olives|har hazeisim)|(?:mount of olives|har hazeisim).*chabad section','Har HaZeisim, Chabad section','הר הזיתים, חלקת חב״ד'),(r'mount of olives|har hazeisim','Har HaZeisim','הר הזיתים'),(r'har hamenuchos|givat shaul','Har HaMenuchos','הר המנוחות'),
 (r'machpelah','Me’aras HaMachpelah','מערת המכפלה'),(r'kever rochel','Kever Rochel','קבר רחל'),(r'achiezer','Achiezer','אחיעזר'),(r'segulah?','Segula, Petach Tikva','סגולה, פתח תקווה'),(r'yarkon','Yarkon, Petach Tikva','ירקון, פתח תקווה'),(r'kiryat shaul','Kiryat Shaul, Tel Aviv','קריית שאול, תל אביב'),
 (r'nachal\w+ yitzc?h\w+','Nachalas Yitzchok, Givatayim','נחלת יצחק, גבעתיים'),(r'trumpeldor|old cemetery, tel aviv','Trumpeldor, Tel Aviv','טרומפלדור, תל אביב'),(r'sanhedria','Sanhedria, Yerushalayim','סנהדריה, ירושלים'),(r'eretz hachaim','Eretz HaChaim, Beit Shemesh','ארץ החיים, בית שמש'),(r'mount herzl','Har Herzl, Yerushalayim','הר הרצל, ירושלים'),
 (r'ohel of the alter rebbe','Haditch','האדיטש'))]
def buried(v):
    v=WTAG.sub('',re.sub(r"<ref.*?</ref>",'',v or '',flags=re.S)); t=LKS.sub(lambda m:m[2] or m[1],v)
    m=re.search(r'\b(?P<n>[Nn]ear |[Nn]ext to |[Cc]lose to )?(?:the )?[Oo]hel of (?:the )?',t)
    if m:
        for r,z in RBE:
            k=r.match('the '+t[m.end():])
            if k and z in('mitteler','tzemach','maharash','rashab'):
                T={'mitteler':['Niezhin','ניעז׳ין'],'rashab':['Rostov','רוסטוב']}.get(z,['Lubavitch','ליובאוויטש']); n=bool(m['n']); return [('Near the' if n else 'The')+' Ohel of '+REBBE[z][0]+', '+T[0],('ליד אוהל ' if n else 'אוהל ')+REBBE[z][1]+', '+T[1]]
    for r,e,h in BUR:
        if r.search(t): return [e,h]
    w=places(re.sub(r"\b(?:[Tt]he )?(?:[Aa]ncient|[Oo]ld(?! [Cc]ity)|[Nn]ew(?! (?:York|Haven|Jersey|Orleans|Zealand))|[Jj]ewish|[Mm]ass grave|[Uu]nmarked grave)\b|\b(?:[Cc]emetery|[Gg]rave|[Ss]ection|[Cc]habad [Ss]ection)\b(?: (?:of|in|at))?(?: the)?",',',v),1)
    if not w: return None
    old=re.search(r'\b(?:old|ancient)\b',t,re.I); return ['Old cemetery, '+w[0][0],'בית העלמין העתיק, '+w[0][1]] if old else w[0]
RELE={'Mother':'אמו','Father':'אביו','Wife':'אשתו','Son':'בנו','Daughter':'בתו','Brother':'אחיו','Sister':'אחותו','Aunt':'דודתו','Uncle':'דודו','Grandson':'נכדו','Granddaughter':'נכדתו','Grandfather':'סבו','Grandmother':'סבתו','Son-in-law':'חתנו','Daughter-in-law':'כלתו','Father-in-law':'חותנו','Mother-in-law':'חותנתו','Brother-in-law':'גיסו','Great-grandson':'נינו','Great-granddaughter':'נינתו','Great-grandfather':'אבי סבו'}
ORD={'First':('הראשון','הראשונה'),'Second':('השני','השנייה'),'Third':('השלישי','השלישית'),'Fourth':('הרביעי','הרביעית'),'Fifth':('החמישי','החמישית'),'Sixth':('השישי','השישית'),'Eldest':('הבכור','הבכורה'),'Oldest':('הבכור','הבכורה'),'Youngest':('הצעיר','הצעירה'),'Only':('היחיד','היחידה'),'Middle':('האמצעי','האמצעית')}
def rel(t):
    """"Mother of the Alter Rebbe", "Second daughter of the Mitteler Rebbe" and nothing else -> [English, Hebrew]"""
    m=re.match(r"(?:The )?(?:("+'|'.join(ORD)+r") )?([A-Za-z]+(?:-in-law|-grandson|-granddaughter|-grandfather)?) of (?:the )?",norm_e(t))
    if not m: return None
    k=m[2][0].upper()+m[2][1:]
    if k not in RELE: return None
    q=norm_e(t)[m.start(2)+len(m[2])+4:]
    for r,z in RBE:
        n=r.match(q)
        if n and re.match(r"$|,? (?:and|who|passed|died|wife|rabbi|rav|in|of)\b|,",q[n.end():]):
            f=k in('Mother','Wife','Daughter','Sister','Aunt','Granddaughter','Grandmother','Daughter-in-law','Mother-in-law','Great-granddaughter')
            return [REBBE[z][0][0].upper()+REBBE[z][0][1:]+'’s '+(m[1].lower()+' ' if m[1] else '')+k.lower(),RELE[k]+(' '+ORD[m[1]][f] if m[1] else '')+' של '+REBBE[z][1]]
def both(en,he,woman=0):
    """the English line and the Hebrew one -> [[English, Hebrew], ...], the first the one that says what he was"""
    RE_=[]
    for z in (en if isinstance(en,list) else [en]):
        if z: a,b=parse_en(z); RE_+=prune_e(a,b)
    RH_=[]
    for z in (he if isinstance(he,list) else [he]):
        if z: a,b=parse_he(z); RH_+=[Role(x.r,x.a[:-1] if getattr(x,'cut',0) and x.a and x.a[-1].k!='t' else x.a,x.past) for x in a]
    out=[]
    def add(p):
        if (p[0] or p[1]) and not any(p[0] and p[0]==q[0] or p[1] and p[1]==q[1] for q in out): out.append(p)
    for r in RE_:
        for a in r.a:   # (a name the tables haven't: as the Hebrew article has it)
            if not a.h:
                q=[b for x in RH_ if set(x.r)&set(r.r) for b in x.a if b.k in 'nwu' and b.h and not b.e] 
                if len(q)==1: a.h=q[0].h; q[0].e=a.e
        add(say(r,woman))
    if not RE_ or not any(p[0] for p in out):
        for r in RH_: add(say(r,woman))
    k=rel((en[0] if isinstance(en,list) and en else en) or '') if en else None
    if k: out.insert(0,k)
    # (what another line says and more besides goes)
    W=lambda t:set(re.findall(r'[\w’]+',t.lower()))-{'in','of','and','the','to','at','for'}
    return [p for i,p in enumerate(out) if not any(i!=j and p[0] and q[0] and (W(p[0])<W(q[0]) and p[0].split()[0]==q[0].split()[0]) for j,q in enumerate(out))]
