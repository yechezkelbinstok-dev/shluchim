# What each one's profile on the tree tells beside his family (owner, Dec 31: "I don't like how each entry on the tree just has name and
# years there should be a proper profile for people like complete with locations for example and info about them. Not a weird ai slop
# paragraph but proper info presented well"). Run last, after export.py: reads the tree, writes
#   web/data/people/<n>.json   {number on the tree: {n: his English name (to be sure it's he), and any of
#       s  what he was, one line   b, d  born, passed away {d: date, g: civil date, p: place}   u  buried   l  lived in   w  served in
#       r  positions [...]   k  known as   t  learned from [a number on the tree, or a name]   o  books [...]
#       h  his houses on the map [[id, name, his position], ...]}}, every text [English, Hebrew], '' where there's none
#   web/data/family.json       pl: places [English, Hebrew]; each person's l: where he was (a number in pl), for his card; h: [city, city, state or country, same]
# From: the boxes of both Chabadpedias and the articles' first sentences (box.json, both copies), for one with no article the line that
# names him in his father's; the map. Only what is told there; no years other than the tree's.
import sys,re,json,pickle,collections,os,csv
sys.argv=['x']
from cross import FN,O,B,AL,E2H,H2E,eres,EP as ETITLES,eline,clean as cleanl
import cross as CR
from keys import alike
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'parse.py')).read().split('def name(')[0])   # (idx, res, strip_t, nq)
S=os.environ.get('FAM','/home/user/shluchim/work/family')+'/'; R='/home/user/shluchim/'; CB='/home/user/chabadpedia/en/'
D=json.load(open(R+'web/data/family.json')); P=D['p']; IDS=json.load(open(S+'ids.json')); HE=json.load(open(R+'web/data/he.json'))
X,up,fam,mi,SPEC=pickle.load(open(S+'tree2.pkl','rb'))
EPATH={r['title']:r['path'] for r in csv.DictReader(open(CB+'index.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
def tp(i):
    while up[i]!=i: i=up[i]
    return i
N={i:n for n,i in enumerate(IDS)}; GX={x['gx']:i for i,x in enumerate(X) if 'gx' in x}
def node(g):
    while 'to' in O[g]: g=O[g]['to']
    return tp(GX[g])
BYART={}
for n,p in enumerate(P):
    if p.get('a'): BYART.setdefault(p['a'],n)
LK=re.compile(r'\[\[([^\]|]+)(?:\|([^\]]*))?\]\]')
def bare(t): return re.sub(r'\s*\([^()]*\)$','',t.split('#')[0].replace('_',' ')).strip()
# (the Rebbe is written of as the site writes; the Frierdiker Rebbe by the name he has here)
REB=re.compile(r'''((?:כ"ק )?(?:אדמו"ר|האדמו"ר|הרבי|מרן)(?: מליובאוויטש)?)(?: מלך המשיח)?,? שליט"א(?: מלך המשיח)?''')
def balance(t):
    if t.count('(')!=t.count(')'): t=re.sub(r'\s*\([^()]*$','',t); t=t if t.count('(')==t.count(')') else re.sub(r'[()]','',t)
    return t.strip(' ,;')
def fin_h(t):
    t=REB.sub(lambda m:('כ״ק אדמו״ר' if m[1]=='הרבי' else m[1])+' זי״ע',t); t=re.sub(r'(?<!ה)(?<![א-ת])מלך המשיח| שליט"א','',t)
    t=re.sub(r"(?<![א-ת])'([^']{3,60})'(?![א-ת])",r'“\1”',t); t=re.sub(r'(?<![א-ת])([ובהלמכש]?)"([^"]{3,60})"(?![א-ת])',r'\1“\2”',t)
    t=re.sub(r'(?<=[א-ת])"(?=[א-ת])','״',t); t=re.sub(r"(?<=[א-ת])'",'׳',t); return balance(re.sub(r'\s+([,.])',r'\1',re.sub(r'\s+',' ',t)).strip(" ,;.-–"))
# (the towns and words as Lubavitchers say them)
LUB=[(re.compile(a),b) for a,b in ((r'(?<!University of )\bJerusalem\b(?! Post)','Yerushalayim'),(r'\bTiberias\b','Teveria'),(r'\b(?:Tzfat|Safed|Zefat)\b','Tzfas'),(r'\bHebron\b','Chevron'),(r'\bAcre\b','Akko'),
    (r"\b[Tt]he Rebbe’s emissaries\b",'The Rebbe’s shluchim'),(r'\bemissaries\b','shluchim'),(r'\bemissary\b','shliach'),(r'\bnon-Jews\b','goyim'),(r'\bnon-Jew\b','goy'),(r'\bnon-Jewish\b','goyishe'),(r',? of blessed memory\b,?',''),(r'\bson of (?=R’|Rabbi )','ben '),(r'\bdaughter of (?=R’|Rabbi )','bas '),(r'\bin Israel\b(?! [A-Z])','in Eretz Yisroel'))]
def lub(t):
    for a,b in LUB: t=a.sub(b,t)
    return t
def fin_e(t):
    t=re.sub(r'\b([Tt])he Rebbe (?:Rayatz|Rayatz)\b|\b([Tt])he Previous Rebbe\b',lambda m:f'{m[1] or m[2]}he Frierdiker Rebbe',t); t=t.replace(' - ',', ').replace("'’",'’'); t=re.sub(r"(?<=\w)'(?=\w|\s|$)",'’',t)
    t=re.sub(r'"([^"]*)"',r'“\1”',t).replace(' · ',', ')
    if not re.search('Ha(?:Melech|melech)',t): t=re.sub(r",? ?\b(?:Shlita,? )?(?:the )?(?:King Moshiach|Melech HaMoshiach)(?:,? [Ss]hlita)?,?",' of the Rebbe',t)
    t=re.sub(r',? ?\b[Ss]hlita\b,?','',t); return balance(re.sub(r'\s+',' ',lub(t)).strip(' ,;.-–'))
cap=lambda t:t[:1].upper()+t[1:]
def plain(v,keep=0):
    """wikitext to text; keep: the links stay"""
    v=v or ''; v=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->','',v,flags=re.S); v=re.sub(r'<br ?/?>|\n[*#:]*','; ',v)
    for _ in range(3): v=re.sub(r'\{\{[^{}]*\}\}','',v)
    v=re.sub(r"'''?|<[^>]+>|(?<=[א-ת])''+",'',v).replace('&nbsp;',' ').replace('\xa0',' ').replace('—','-').replace('–','-')
    if not keep: v=LK.sub(lambda m:m[2] or bare(m[1]),v)
    return re.sub(r'\s+',' ',v).strip(' ;')
# ---------- dates
MON=[('Tishrei','תשרי'),('Mar ?[Cc]heshvan|Cheshvan','חשוון','Cheshvan'),('Kislev','כסלו'),('Teves|Tevet|Teves','טבת','Teves'),('Shevat|Shvat','שבט','Shevat'),('Adar (?:II|Sheni|2|Bet)','אדר ב׳','Adar II'),('Adar (?:I|Rishon|1|Alef)','אדר א׳','Adar I'),('Adar','אדר'),
 ('Nissan|Nisan','ניסן','Nissan'),('Iyar|Iyyar','אייר','Iyar'),('Sivan','סיוון'),('Tammuz|Tamuz','תמוז','Tammuz'),('Menachem[ -]Av|Av','מנחם אב','Menachem Av'),('Elul','אלול')]
GM=['January','February','March','April','May','June','July','August','September','October','November','December']; GH=['ינואר','פברואר','מרץ','אפריל','מאי','יוני','יולי','אוגוסט','ספטמבר','אוקטובר','נובמבר','דצמבר']
CY={672:'תער״ב',698:'תרח״צ',744:'תשד״מ',751:'תנש״א'}
def gem(n):
    if n in CY: return CY[n]
    o,t,h=['','א','ב','ג','ד','ה','ו','ז','ח','ט'],['','י','כ','ל','מ','נ','ס','ע','פ','צ'],['','ק','ר','ש','ת']; z,r=n//100,n%100; s=''
    while z>4: s+='ת'; z-=4
    s+=h[z]+({15:'טו',16:'טז'}.get(r) or t[r//10]+o[r%10]); return s[:-1]+'״'+s[-1] if len(s)>1 else s+'׳'
HMON=re.compile(r'(?:(\d{1,2}) )?('+'|'.join(m[0] for m in MON)+r')\b(?: (\d{1,2})(?!\d))?')
def date(v):
    """-> ([Hebrew date, the same in Hebrew letters], [civil date, same], Hebrew year) """
    v=plain(v); v=re.sub(r'\b(?:at the age|aged) .*$','',v); y=re.search(r'\b(5[0-7]\d\d)\b',v)
    if re.search(r'\bor\b|between|unknown|before|after|\d-5\d\d\d',v): return None
    c=bool(re.search(r'\bc\.|circa|about|approx|around',v)); g=re.search(r"(?:(\d{1,2}) )?("+'|'.join(GM)+r")(?: (\d{1,2}))?,? (\d{4})(?!\d)",v); gy=re.search(r'\b(1[5-9]\d\d|20[0-2]\d)(-\d\d(?:\d\d)?)?\b',v)
    m=HMON.search(v); e=h=ge=gh=''
    if y:
        k=int(y[1]); e,h=str(k),gem(k%1000)
        if m:
            i=next(i for i,q in enumerate(MON) if re.fullmatch(q[0],m[2])); d=m[1] or m[3]; e=f"{d+' ' if d else ''}{MON[i][-1] if len(MON[i])>2 else m[2]} {k}"; h=f"{gem(int(d))+' ב' if d else ''}{MON[i][1]} {gem(k%1000)}"
    if g and (g[1] or g[3]): d=g[1] or g[3]; ge,gh=f'{g[2]} {d}, {g[4]}',f'{d} ב{GH[GM.index(g[2])]} {g[4]}'
    elif gy: ge=gh=gy[1]+(gy[2] or '').replace('-','–')
    if c and e: e,h='about '+e,'בערך '+h
    if not(e or ge): return None
    return [e,h],[ge,gh],int(y[1]) if y else None
# ---------- places: the Hebrew of each
CITY=dict(HE['cities'])
PL='''near ליד|Montefiore Cemetery בית העלמין מונטיפיורי|Montefiore cemetery בית העלמין מונטיפיורי|Russia רוסיה|Poland פולין|Har HaMenuchos הר המנוחות|Chabad section חלקת חב״ד|England אנגליה|Canada קנדה|France צרפת|Kutaisi כותאיסי|Mount of Olives הר הזיתים|Har HaZeisim הר הזיתים|Mount of Olives Cemetery הר הזיתים|United States ארצות הברית|Leningrad לנינגרד|White Russia רוסיה הלבנה|Soviet Union ברית המועצות|Ukraine אוקראינה|Germany גרמניה|Israel ישראל|Belarus בלארוס|Latvia לטביה|Segula Cemetery בית העלמין סגולה|Ireland אירלנד|Czechoslovakia צ׳כוסלובקיה|Eretz Yisroel ארץ הקודש|the Holy Land ארץ הקודש|The Holy Land ארץ הקודש|Holy Land ארץ הקודש|Eretz HaKodesh ארץ הקודש|Long Island לונג איילנד|Kulashi קולאשי|Polotsk פולוצק|Galicia גליציה|Hungary הונגריה|South Africa דרום אפריקה|Morocco מרוקו|Belgium בלגיה|Romania רומניה|Lithuania ליטא|Chelm חלם|Shikun Chabad שיכון חב״ד|Georgia גאורגיה|Bessarabia בסרביה|Australia אוסטרליה|Wyszków וישקוב|Slonim סלונים|Uzbekistan אוזבקיסטן|Siberia סיביר|Mir מיר|Katamon קטמון|Chernobyl צ׳רנוביל|Meah Shearim מאה שערים|Brazil ברזיל|Switzerland שווייץ|Lodz לודז׳|Volhynia ווהלין|Argentina ארגנטינה|Kyiv קייב|Kiev קייב|Har Nof הר נוף|Denmark דנמרק|East Flatbush איסט פלטבוש|Chevron חברון|Neve Yaakov נווה יעקב|Austria אוסטריה|Finland פינלנד|Colombia קולומביה|Treblinka טרבלינקה|Auschwitz אושוויץ|Velikiye Luki וויליקי לוקי|Elon Moreh אלון מורה|Rishon LeZion ראשון לציון|Bialystok ביאליסטוק|Manhattan מנהטן|Upper East Side אפר איסט סייד|Virgin Islands איי הבתולה|Lepel ליעפלי|Velizh ועליז׳|Berditchev ברדיצ׳ב|Podolia פודוליה|Ruzhin רוז׳ין|Tel HaShomer תל השומר|Crown Heights קראון הייטס|Tzfat צפת|Tzfas צפת|Golan Heights רמת הגולן|China סין|Bayit VeGan בית וגן|Kovel קובל|Ramot רמות|Bukovina בוקובינה|Yemen תימן|Aleppo ארם צובא|Italy איטליה|Shklov שקלוב|Rostov רוסטוב|Uzhhorod אונגוואר|Afghanistan אפגניסטן|Batei Ungarin בתי אונגרין|Yekaterinoslav יקטרינוסלב|Ecuador אקוודור|Europe אירופה|Rehovot רחובות|Rechovot רחובות|Tel Aviv תל אביב|Tel Aviv-Yafo תל אביב|Yafo יפו|Jaffa יפו|New York ניו יורק|New York City ניו יורק|Vienna וינה|Pleshchenitz פלשצ׳ניץ|Vietka ויעטקא|Vetka ויעטקא|Nikolayev ניקולייב|Nikolaev ניקולייב|Sri Lanka סרי לנקה|Abu Dhabi אבו דאבי|Menachemia מנחמיה|Petrikov פטריקוב|Estonia אסטוניה|Donetsk דונייצק|Shchedrin שצעדרין|Chernovitz צ׳רנוביץ|Mariupol מריופול|Miami Beach מיאמי ביץ׳|Budapest בודפשט|Pardes Hanna פרדס חנה|Philippines הפיליפינים|Horki הורקי|Hong Kong הונג קונג|Uman אומן|Brighton Beach ברייטון ביץ׳|United Arab Emirates איחוד האמירויות|Lublin לובלין|Barcelona ברצלונה|770 770|Boro Park בורו פארק|Borough Park בורו פארק|Brooklyn ברוקלין|Williamsburg וויליאמסבורג|Flatbush פלטבוש|Bronx ברונקס|the Bronx ברונקס|Queens קווינס|London לונדון|Stamford Hill סטמפורד היל|Golders Green גולדרס גרין|Manchester מנצ׳סטר|Paris פריז|Montreal מונטריאול|Toronto טורונטו|Melbourne מלבורן|Sydney סידני|Jerusalem ירושלים|Old City העיר העתיקה|Moscow מוסקבה|Warsaw ורשה|Vilna וילנה|Kovno קובנה|Riga ריגא|Samarkand סמרקנד|Tashkent טשקנט|Japan יפן|India הודו|Turkey טורקיה|Greece יוון|Spain ספרד|Holland הולנד|Netherlands הולנד|Iran איראן|Persia פרס|Iraq עיראק|Syria סוריה|Egypt מצרים|Lebanon לבנון|Tunisia תוניסיה|Algeria אלג׳יריה|Libya לוב|Djerba ג׳רבה|Czech Republic צ׳כיה|Slovakia סלובקיה|Bulgaria בולגריה|Sweden שוודיה|Norway נורווגיה|Moldova מולדובה|Kazakhstan קזחסטן|Azerbaijan אזרבייג׳ן|Dagestan דגסטן|Crimea קרים|Caucasus קווקז|Bukhara בוכרה|Mexico מקסיקו|Chile צ׳ילה|Peru פרו|Venezuela ונצואלה|Uruguay אורוגוואי|Panama פנמה|Thailand תאילנד|Vietnam וייטנאם|Singapore סינגפור|South Korea דרום קוריאה|New Zealand ניו זילנד|Scotland סקוטלנד|Wales ויילס|Great Britain בריטניה|United Kingdom בריטניה|USA ארצות הברית|U.S. ארצות הברית|the United States ארצות הברית|Lubavitch ליובאוויטש|Liozna ליאזנא|Liadi ליאדי|Vitebsk וויטבסק|Minsk מינסק|Homel הומיל|Nevel נעוול|Krislava קרסלבה|Dvinsk דווינסק|Kherson חרסון|Poltava פולטבה|Kharkov חרקוב|Odessa אודסה|Lod לוד|Haifa חיפה|Ashdod אשדוד|Ashkelon אשקלון|Beersheba באר שבע|Eilat אילת|Netanya נתניה|Petach Tikva פתח תקווה|Bnei Brak בני ברק|Kfar Chabad כפר חב״ד|Nachlas Har Chabad נחלת הר חב״ד|Kiryat Malachi קריית מלאכי|Kiryat Gat קריית גת|Beitar Illit ביתר עילית|Beitar ביתר עילית|Elad אלעד|Migdal HaEmek מגדל העמק|Nof HaGalil נוף הגליל|Kazimirov קזימירוב|Montrouge מונרוז׳|Lakewood לייקווד|Monsey מונסי|Stamford סטמפורד|Kever Rochel קבר רחל|Tzfat Cemetery בית העלמין בצפת|Tzfas Cemetery בית העלמין בצפת|Old Jewish cemetery בית העלמין היהודי הישן|Jewish cemetery בית העלמין היהודי|Jewish Cemetery בית העלמין היהודי|Old cemetery בית העלמין הישן|Old Cemetery בית העלמין הישן|New cemetery בית העלמין החדש|Ohel of the Rebbetzins אוהל הרבניות|Ohel of the Rebbe Rashab אוהל אדמו״ר הרש״ב|Displaced persons camp מחנה עקורים|Riga Ghetto גטו ריגא|Warsaw Ghetto גטו ורשה|Ivano-Frankivsk איוונו־פרנקיבסק|Gorky גורקי|Kuibyshev קויבישב|St. Petersburg פטרבורג|Saint Petersburg פטרבורג|St Petersburg פטרבורג|Petersburg פטרבורג|Petrograd פטרוגרד|Judea יהודה|Hudson Valley עמק ההדסון|Long Beach לונג ביץ׳|Los Angeles לוס אנג׳לס|Miami מיאמי|Chicago שיקגו|Detroit דטרויט|Pittsburgh פיטסבורג|Boston בוסטון|Philadelphia פילדלפיה|Baltimore בולטימור|Buffalo באפלו|Washington, D.C. וושינגטון|Washington וושינגטון|Milwaukee מילווקי|Cleveland קליבלנד|Cincinnati סינסינטי|Seattle סיאטל|San Francisco סן פרנסיסקו|San Diego סן דייגו|Houston יוסטון|Dallas דאלאס|Atlanta אטלנטה|St. Louis סנט לואיס|St. Paul סנט פול|New Haven ניו הייבן|Morristown מוריסטאון|Newark ניוארק|Johannesburg יוהנסבורג|Cape Town קייפטאון|Pretoria פרטוריה|Sao Paulo סאו פאולו|São Paulo סאו פאולו|Rio de Janeiro ריו דה ז׳ניירו|Buenos Aires בואנוס איירס|Milan מילאנו|Rome רומא|Venice ונציה|Antwerp אנטוורפן|Brussels בריסל|Berlin ברלין|Frankfurt פרנקפורט|Zurich ציריך|Lyon ליון|Marseille מרסיי|Strasbourg שטרסבורג|Nice ניס|Cannes קאן|Brunoy ברינואה|Casablanca קזבלנקה|Fez פאס|Marrakesh מרקש|Meknes מקנס'''
PLH={}
for z in PL.split('|'):
    m=re.match(r"^([^א-ת]+?) ((?:[א-ת770].*))$",z)
    if m: PLH[m[1]]=m[2]
STATE={}
for l in '''US-AK Alaska|US-AL Alabama|US-AR Arkansas|US-AZ Arizona|US-CA California|US-CO Colorado|US-CT Connecticut|US-DC Washington DC|US-DE Delaware|US-FL Florida|US-GA Georgia|US-HI Hawaii|US-IA Iowa|US-ID Idaho|US-IL Illinois|US-IN Indiana|US-KS Kansas|US-KY Kentucky|US-LA Louisiana|US-MA Massachusetts|US-MD Maryland|US-ME Maine|US-MI Michigan|US-MN Minnesota|US-MO Missouri|US-MS Mississippi|US-MT Montana|US-NC North Carolina|US-ND North Dakota|US-NE Nebraska|US-NH New Hampshire|US-NJ New Jersey|US-NM New Mexico|US-NV Nevada|US-NY New York|US-OH Ohio|US-OK Oklahoma|US-OR Oregon|US-PA Pennsylvania|US-RI Rhode Island|US-SC South Carolina|US-SD South Dakota|US-TN Tennessee|US-TX Texas|US-UT Utah|US-VA Virginia|US-VT Vermont|US-WA Washington|US-WI Wisconsin|US-WV West Virginia|US-WY Wyoming|CA-AB Alberta|CA-BC British Columbia|CA-MB Manitoba|CA-NL Newfoundland|CA-NS Nova Scotia|CA-ON Ontario|CA-QC Quebec|CA-SK Saskatchewan|CA-NB New Brunswick|ABW Aruba|AGO Angola|ALB Albania|AND Andorra|ARE United Arab Emirates|ARG Argentina|ARM Armenia|AUS Australia|AUT Austria|AZE Azerbaijan|BEL Belgium|BGR Bulgaria|BHS Bahamas|BLM Saint Barthélemy|BLR Belarus|BLZ Belize|BMU Bermuda|BOL Bolivia|BRA Brazil|BRB Barbados|CHE Switzerland|CHL Chile|CHN China|CIV Ivory Coast|COD DR Congo|COL Colombia|CRI Costa Rica|CUW Curaçao|CYM Cayman Islands|CYP Cyprus|CZE Czech Republic|DEU Germany|DNK Denmark|DOM Dominican Republic|ECU Ecuador|ESP Spain|EST Estonia|ETH Ethiopia|FIN Finland|FRA France|GBR England|GEO Georgia|GHA Ghana|GRC Greece|GRD Grenada|GTM Guatemala|HKG Hong Kong|HND Honduras|HRV Croatia|HUN Hungary|IDN Indonesia|IND India|IRL Ireland|ISL Iceland|ISR Israel|ITA Italy|JAM Jamaica|JPN Japan|KAZ Kazakhstan|KEN Kenya|KGZ Kyrgyzstan|KHM Cambodia|KOR South Korea|LCA Saint Lucia|LKA Sri Lanka|LTU Lithuania|LUX Luxembourg|LVA Latvia|MAR Morocco|MCO Monaco|MDA Moldova|MEX Mexico|MLT Malta|MNE Montenegro|MUS Mauritius|NAM Namibia|NCL New Caledonia|NGA Nigeria|NIC Nicaragua|NLD Netherlands|NOR Norway|NPL Nepal|NZL New Zealand|PAN Panama|PER Peru|PHL Philippines|POL Poland|PRI Puerto Rico|PRT Portugal|PRY Paraguay|REU Réunion|ROU Romania|RUS Russia|RWA Rwanda|SAU Saudi Arabia|SGP Singapore|SLV El Salvador|SRB Serbia|SVK Slovakia|SVN Slovenia|SWE Sweden|SXM Sint Maarten|TCA Turks and Caicos|THA Thailand|TUN Tunisia|TUR Turkey|TWN Taiwan|TZA Tanzania|UGA Uganda|UKR Ukraine|URY Uruguay|UZB Uzbekistan|VEN Venezuela|VIR US Virgin Islands|VNM Vietnam|XNC Northern Cyprus|ZAF South Africa|ZMB Zambia'''.split('|'): k,v=l.split(' ',1); STATE[k]=v
STATE['GBR']='United Kingdom'; AH={**HE['areas'],'AUS':'אוסטרליה','MEX':'מקסיקו'}
for k,v in STATE.items():
    if AH.get(k): PLH.setdefault(v,AH[k])
PLH['Georgia']='גאורגיה'
AREA=set(STATE.values())|set('England Russia Poland Ukraine Belarus Latvia Lithuania France Israel Canada USA Siberia Galicia Volhynia Bessarabia Podolia Bukovina Austria Hungary Romania Holland Crimea Scotland Wales Caucasus Europe'.split())|{'United States','Soviet Union','White Russia','Eretz Yisroel','Holy Land','the Holy Land','The Holy Land','Eretz HaKodesh','Great Britain','United Kingdom','Long Island','South Africa','U.S.','the United States','Czechoslovakia','New York (State)'}
# (one town, one spelling)
ALIAS={}
for z in """Safed Tzfas>Tzfat|Rehovot>Rechovot|Migdal ha-Emek>Migdal HaEmek|Be'er Sheva>Beersheba|Be’er Sheva>Beersheba|Rishon Lezion>Rishon LeZion|Holon H̱olon>Holon|El’ad>Elad|El'ad>Elad|Emanuel>Emmanuel|Kyiv>Kiev|Nikolaev>Nikolayev|Saint Petersburg>St. Petersburg|Petersburg>St. Petersburg|Zürich>Zurich|Hebron>Chevron|Harish>Charish|Modiin Ilit>Modiin Illit|Yits'har>Yitzhar|Karmi'el>Karmiel|Ness Ziona>Nes Ziyona|Rosh Pinna>Rosh Pina|The Bronx>Bronx|Vilnius>Vilna|Rosh Ha'Ayin>Rosh HaAyin|Rosh HaAyin>Rosh HaAyin|Marseille 05>Marseille|Giv'at Shmuel>Givat Shmuel|New York City>New York|Kohav Ya'ir>Kochav Yair|Alma Ata>Almaty|Beitar>Beitar Illit|Be'er Yaakov>Beer Yaakov|Ma'ale Efrayim>Maale Efraim|Tsur Hadassa>Tzur Hadassah|Yokne'am Illit>Yokneam|Rostov-on-Don>Rostov|Polotsk>Polotzk|Łódź>Lodz|Mikhmoret>Michmoret|Borough Park>Boro Park|Ramat Hasharon>Ramat HaSharon""".split('|'):
    a,b=z.split('>'); ALIAS[a]=b
ALIAS.update({'Yerushalayim':'Jerusalem','Teveria':'Tiberias','Jaffa':'Yafo','Czernowitz':'Chernovitz','Chernivtsi':'Chernovitz','Nezhin':'Niezhin','Safed':'Tzfat','Tzfas':'Tzfat','Holon':'Holon'}); 
NOTOWN=re.compile(r"University|Hospital|Medical|Defense|Mashpia|Library|[Nn]eighborhood|world|[Cc]emetery|Chabad House|Tomchei|Yeshiv|Council|Center$|HaMenuchos")
# ---------- what he was
RE=r"(?:[Ss]hl(?:iach|ucha|uchim)|[Rr]abbi|[Rr]av|[Rr]ov|[Rr]osh|[Mm]ashpia|[Mm]ashgiach|[Mm]aggid|[Mm]elamed|[Tt]eacher|[Ee]ducator|[Dd]irector|[Pp]rincipal|[Hh]ead|[Ff]ounder|[Cc]o-|[Mm]ember|[Cc]hairman|[Ss]ecretary|[Ee]ditor|[Aa]uthor|[Ss]ofer|[Ss]hochet|[Mm]ohel|[Gg]abbai|[Cc]hazzan|[Dd]ayan|[Mm]oreh|[Mm]enahel|[Mm]anager|[Bb]usinessman|[Pp]hilanthropist|[Aa]skan|[Aa]ctivist|[Cc]hassid|[Cc]hief|[Dd]eputy|[Aa]dministrator|[Cc]EO|[Ll]ecturer|[Ww]riter|[Jj]ournalist|[Pp]rofessor|[Dd]octor|[Pp]hysician|[Ll]awyer|[Aa]ttorney|[Aa]v [Bb]eis|[Mm]eshiv|[Rr]am\b|[Cc]antor|[Mm]usician|[Ss]inger|[Cc]ounselor|[Tt]amim|[Aa]lumnus|[Ss]tudent|[Oo]wner|[Bb]aker|[Mm]erchant|[Aa]dmor|[Rr]ebbe\b|[Kk]ashrus|[Ff]arbrenger|[Ss]peaker|[Mm]eshamesh|[Aa]ssistant|[Ss]pokesman|[Rr]esident|[Bb]aal|[Cc]hoizer|[Cc]oordinator|[Oo]ne of|[Aa]mong|[Ss]erves?|[Ff]ormer|[Pp]resident|[Vv]ice|[Rr]epresentative|[Ss]cholar|[Pp]ublisher|[Pp]hotographer|[Aa]rtist|[Ee]ngineer|[Pp]sychologist|[Tt]herapist|[Aa]ccountant|[Pp]rograms?|[Ss]hadar|[Cc]haplain|[Pp]osek|[Ss]pir)"
def desc_e(s):
    s=plain(s); s=re.sub(r'\s*\((?:born|died|c\.|\d{3,4}|b\.|d\.)[^()]*\)\s*$','',s); s=re.sub(r'^Chabad (?=[A-Za-z])(?!at |in |House|on |of |Library|World|yesh)','',s); s=re.sub(r'\b(Elder|Veteran|Chassidic) Chabad ',r'\1 ',s); s=re.sub(r'\bChabad ([Cc]hassid)\b',r'\1',s)
    return cap(fin_e(s))
def roles_e(v):
    v=plain(v); ps=[z.strip(' .') for z in v.split(';')]; out=[]
    for z in ps:
        q=re.split(r', (?:and )?(?='+RE+r')',z); out+=q
    out=[cap(fin_e(re.sub(r'^and ','',z))) for z in out if len(z.strip())>2]
    return [z for z in out if not re.match(r'\(|See ',z)]
# (the Hebrew: the first sentence of his article, after "he is", "he was", in its parts)
RH=r"(?:ו?מ?ה?(?:שליח|שליחת|שלוחת|שלוחי|שלוחה|שד\"ר|רב|רבה|רבו|רבני|רבנית|אב\"ד|אב בית|מנהל|מנהלת|מנהלי|משפיע|משפיעי|משגיח|משגיחי|ר\"מ|רמי\"ם|ראש|ראשי|מלמד|מחנך|מחנכת|מורה|סופר|סת\"ם|שוחט|שו\"ב|בודק|מוהל|חבר|חברת|חברי|חבריי|יו\"ר|יושב|מייסד|מייסדת|מייסדי|ייסד|יסד|ראשוני|גבאי|גבאית|עורך|עורכת|עסקן|עסקני|פעיל|פעילת|פעילי|דיין|דיינ|מו\"צ|מוצ|מו\"ל|מוציא|משמש|משמשים|משמשת|מזכיר|מזכירי|מזכירו|תלמיד|תלמידי|בוגר|סגן|חזן|בעל|בעלי|מגיד|מרצה|נואם|מחבר|מחברת|מחברם|איש|אשת|חסיד|חסידי|זקן|זקני|נגיד|נגידי|גביר|תושב|תושבי|אדמו\"ר|האדמו\"ר|מומחה|יועץ|יועצת|רופא|עורך דין|עו\"ד|פרופסור|עיתונאי|סוחר|נשיא|משורר|זמר|צלם|צייר|אמן|מהנדס|מטפל|פסיכולוג|חוקר|היסטוריון|ספרן|מתרגם|מפיק|מלחין|מנכ\"ל|מנכ''ל|אחראי|ממונה|רכז|נציג|ציר|קצין|דמות|למדן|גאון|פוסק|כיהן|שימש|שימשה|מכהן|מכהנת|מתגורר|מתגוררת|התגורר|מגדולי|בחור|יוצר|מגדלי|עוסק|ממלא|עומד|מדריך|מדריכת|בן|בת|נכד|נכדת|נין|אשתו|רעיית|אמו|אביו|אחיו|אחותו|חתן|חתנו|סבו|מארגן|מקים|משווק|מהנהלת|הנהלת|הנהלה|צוות|מתמחה|משנה|טוען|שמש|אופה|נגר|חקלאי|יזם|איל|פילנתרופ|תורם|מראשי|מראשוני|מנהיג|מנהיגי|אישיות|שדכן|מגיה|כתב|פרשן|פובליציסט|סוכן|קבלן|בנקאי|משכיל|מקובל|צדיק|דרשן|לשעבר|בעבר|כיום|ומנהל))(?![א-ת])"
def intro(a):
    r=res(a)
    if not r: return '',''
    t=strip_t(nq(open(idx[r]).read())); t=re.sub(r'__[A-Z]+__','',t)
    while 1:   # (pictures, with the links in their words)
        m=re.search(r'\[\[(?:קובץ|תמונה|File|Image|file|image):',t)
        if not m: break
        d=0; i=m.start()
        while i<len(t):
            if t.startswith('[[',i): d+=1; i+=2; continue
            if t.startswith(']]',i):
                d-=1; i+=2
                if not d: break
                continue
            i+=1
        t=t[:m.start()]+t[i:]
    for l in t.split('\n'):
        l=l.strip()
        if "'''" in l[:90] and l[0] not in '{|=<_*#:': break
    else: return '',''
    m=re.search(r"'''.+?'''",l); return LK.sub(lambda m:m[2] or bare(m[1]),l[m.end():]).replace("'''",''),l
def pred(t):
    """'(born ...) is the shliach of ...' -> what follows the verb, to the end of the sentence"""
    d=0; s=''
    for c in t:
        if c=='(': d+=1; continue
        if c==')' and d: d-=1; continue
        if not d: s+=c
    s=re.sub(r'\s+',' ',s).strip(); m=re.match(r"^(?:[^.]{0,60}?)(?:^|[\s,])(?:הוא|היא|היה|הייתה|היתה|הינו|הינה|הנו|הנה|הי')\s+(?!ב?יום)|^[,\s]*(?:שימש|שימשה|כיהן|כיהנה|משמש|משמשת|מכהן|מכהנת)\s+כ|^[,\s]+(?="+RH+")",s)
    if not m: return ''
    s=s[m.end():]; e=re.search(r"\.(?=\s|$)(?<!\bד\.)(?<!\sס\.)",s); s=s[:e.start()] if e else s
    return s.strip(' ,.')
# (what he's known for beyond that, "who ...", isn't for the one line)
WHO=re.compile(r",? (?:ש(?:ה(?:יה|ית|וא|יא|ינ|ת|ק|פ|ג|צ|ר|ש|וב|וציא|ביא|חזיק)|נ(?!ת |ים|ה |תיים|י )|ז(?:כ|וה)|ע(?:סק|בד|מד|ל |לה|רך|וסק|ומד|שה)|פ(?:על|רצ|ית|רס)|כיהן|שימש|אייש|ייסד|יסד|חיבר|חי |חלה|ק(?:יבל|ירב|בע)|א(?:חר|ף|שר)|ל(?:אחר|מד)|מ(?:סר|ילא|קורב)|כ(?:ונה|תב|ולל|ל )|ת(?:רגם|רם)|גר |יהל|בעבר|הרבי)|(?:אשר|המשדר|הכולל|המוכר|הידוע|הידועים|המוזמן|במשך|בנוסף|ואחר כך|ולאחר מכן|תחת חמיו) )")
def crisp(z):
    m=WHO.search(z,10); z=z[:m.start()] if m else z
    z=re.split(r'\. (?=[א-ת]{2})',z)[0]
    if len(z)>95: k=[q.start() for q in re.finditer(r', | ו(?=[א-ת]{3})',z[:95]) if q.start()>25]; z=z[:k[-1]] if k else ''
    return z.strip(' ,-')
CONT=re.compile(r"^(?:ו?ב|ו?ש|ו?ה|אשר|וכן|ועוד|לשעבר|כיום|בעבר|לפני|אחרי|על|של|עד|את|עם|מאז|משנת|בשנים|תחת|לצד|יחד|וגם|בנו|בתו|ומי)")
def desc_h(a):
    t,_=intro(a); s=pred(t)
    if not s: return []
    out=[]
    for z in re.split(r"[,;] ?| - ",s):
        z=z.strip()
        if not z: continue
        z1=re.sub(r"^(?:כ|וכ|גם )(?="+RH+")",'',z)
        if out and (not re.match(RH,z1) or re.match(r'ו?ה?אדמו"ר |ו?הרבי',z1)): out[-1]+=', '+z; continue
        out.append(z1)
    # ("rav and shliach": "ו" at the head of a part goes)
    o2=[]
    for z in out:
        z=crisp(z)
        if o2 and z.startswith('ו') and re.match(RH,z[1:]): z=z[1:]
        if not re.match(RH,z): 
            if not o2: return []
            continue
        z=fin_h(z)
        if z and z not in o2: o2.append(z)
    # (what says the least, last)
    if len(o2)>1 and re.fullmatch(r'(?:חסיד|מחסידי|איש|תושב|מאנשי)(?: חב״ד| חסידות חב״ד| חב״די| חסד| חינוך)?',o2[0]): o2=o2[1:]
    return o2[:7]
# ---------- the English article's first lines, where it has no box
def intro_e(e):
    p=EPATH.get(e)
    if not p: return {}
    t=open(CB+p,encoding='utf8').read(); m=re.search(r"^.{0,70}?'''.+$",re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->','',t,flags=re.S),re.M); o={}
    if not m: return o
    l=m[0]; k=re.search(r"'''[^']*'''(?:\s*\([^()]*\))?\s*\(",l)
    if k:
        i=k.end(); d=1
        while i<len(l) and d: d+={'(':1,')':-1}.get(l[i],0); i+=1
        q=l[k.end():i-1]
        if re.match(r'\s*born\b',q): o['birth_date']=q
        elif re.match(r'\s*(?:died|passed)\b',q): o['death_date']=q
        else:
            z=re.split(r'\s+[–-]\s+',q)
            if len(z)==2: o['birth_date'],o['death_date']=z
    m=re.search(r"\b[Bb]orn (?:and raised )?in ((?:\[\[[^\]]*\]\]|[^.,;\[\]])+?)(?=,| to | under | into | in (?:5|1[89]|20|the )| and | shortly| during| after| where|\.|;)",l)
    if m and re.search('[A-Z]',m[1]) and not re.search(r'\d|family',m[1]): o['birth_place']=m[1]
    m=re.search(r"\b(?:lives in|a resident of|resident of|who lives in|lived in) ((?:\[\[[^\]]*\]\]|[A-Z][\w'’\-]+(?: [A-Z][\w'’\-]+)*)(?:, (?:\[\[[^\]]*\]\]|[A-Z]\w+))?)",l)
    if m: o['residence']=m[1]
    return o
# ---------- a line in his father's article: "his son, R' Mendel - shliach in Calgary"
hq=lambda s:re.sub(r"[\"'׳״]",'',s)
HTOWN={}
import unicodedata
def asc(t): t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c)).replace('‘',"'").replace('’',"'"); return ALIAS.get(t,t)
for k,v in PLH.items():   # (a land before a town of its name: Colombia)
    if k in AREA and k in STATE.values() and k not in('Israel','Georgia','Mexico','Washington'): HTOWN.setdefault(hq(v),k)
for k,v in PLH.items():
    if len(v)>2 and k not in AREA and not NOTOWN.search(k) and 'section' not in k: HTOWN.setdefault(hq(v),ALIAS.get(k,k))
for h,e in H2E.items():   # (places with an article: those the boxes link to)
    pass
PLINK=collections.Counter()
for v in B.values():
    for q in('birth_place','residence','activity_place','burial_place','death_place'):
        for m in LK.finditer((v['e'] or {}).get(q) or ''): PLINK[m[1].split('#')[0].strip()]+=1
for e,n in PLINK.items():
    if NOTOWN.search(e) or re.match(r'(?:Shliach|Rabbi|Rosh Y|Mashgiach|Lag|Kvutza|Shul|Synagogue|Russia$|The )',e): continue
    h=E2H.get(eres(e)) or E2H.get(e)
    if h and not re.search(r'cemetery|Cemetery|Ohel|Section|Tomchei|Yeshiv|Har Ha|Kollel',e): HTOWN.setdefault(hq(bare(nq(h))),ALIAS.get(bare(e),bare(e)))
for k,v in CITY.items():
    if len(v)>2 and k not in AREA: HTOWN.setdefault(hq(v),asc(k))
for h,e in {'קרית גת':'Kiryat Gat','קרית מלאכי':'Kiryat Malachi','ביתר':'Beitar Illit','ביתר עלית':'Beitar Illit','קרית ביאליק':'Kiryat Bialik','קרית אתא':'Kiryat Ata','קרית שמונה':'Kiryat Shmona','נצרת עילית':'Nof HaGalil','ברוקלין':'Brooklyn','ארהב':'United States','ארצות הברית':'United States'}.items(): HTOWN.setdefault(h,e)
BADT=set('שלוח חיים שלום משה אור דן בר גן יעקב רחל מגדל יורק נווה שילה עלי אריאל בנימין מנחם דוד יוסף הרב כהן לוי מרכז העיר ישיבה בית לב אלי נריה מיר אזור אורה גבעה תקוע ניר נחלה נוף רמה רמת קדומים כפר עיר מולדת שחר תל שלומי שדה מצפה חן לונג סיני תפוח עדי שמש גילה זית אלון ענב נחל אביב צור מוסד מכון תורה חדשה משפיע יהודה קומו קובל נים אולם וסטון גני פרס גולדן אלה קובה שרונה פורטו אושן יער'.split())
def town_h(t):
    """a town named in a Hebrew line: -> English, Hebrew"""
    w=re.findall(r"[א-ת][א-ת\"']*",t)
    for i in range(len(w)):
        for k in(3,2,1):
            if i+k>len(w): continue
            for cut in(0,1):
                z=' '.join(w[i:i+k]); pre=z[0] if cut else ''
                if cut and pre not in 'במל': continue
                q=hq(z[cut:])
                if q=='ליובאוויטש' and not cut: continue
                if q in HTOWN and q not in BADT and len(q)>2 and (cut or k==len(w) or i==0 or w[i-1] in('שכונת','העיר','עיר','בעיר')or re.search(r'[,\-]\s*'+re.escape(w[i]),t)): return HTOWN[q],fin_h(z[cut:])
    return None
RHS=re.compile(r"^(?:"+RH+")")
DROPH=re.compile(r"^(?:נפטר|נולד|נהרג|נרצח|ז\"ל|ע\"ה|הי\"ד|חתן|בן |בת |בנו|בתו|אבי|אחי|נשוי|אשתו|וזוגתו|יליד|בעלה|אשת|חתנו|גיסו|נכד|על שם|קרוי|לא |ראה|בזו\"ש|אב |אם |הוא |היא |שהיה|נישא|התחתן|סבו|סבא|זוגתו|רעיית|אלמנת|תלמידו|נקרא|שנפטר|שנולד|בעל של)")
def line_h(t):
    """(what he does, town) out of the words after the name"""
    t=re.sub(r'\([^()]*\)','',plain(t)); t=t.split('(')[0]; t=re.split(r'\.\s|\sחתן |\sבן הרב |\sנפטר|\sנולד|\sוזוגתו|\sנשוי|\sוחתנ',t)[0].strip(' .,-)'); town=town_h(t); out=[]
    for z in re.split(r"[,;] ?| - ",t):
        z=z.strip(' .')
        if not z or DROPH.match(z): continue
        z=re.sub(r'^(?:משמש|מכהן|שימש|כיהן)(?:ת|ה)? כ','',z)
        if RHS.match(z) and not re.match(r'(?:ה?רב|ר\')\s*$',z): out.append(z)
        elif out and len(z.split())<4 and not re.match(r'(?:הרב|ר\'|מרת)\s',z): out[-1]+=', '+z
    out=[re.sub(r'^ו(?='+RH+')','',re.sub(r'^מ(?=שלוח)','',z)) if n==0 else z for n,z in enumerate(out)]
    out=[re.sub(r'^שלוחי(?= )','שליח',z) for z in out]
    s=fin_h(', '.join(y for y in map(crisp,out) if y)); return (s if 5<len(s)<130 else ''),town
def line_e(x):
    """the same out of the English line"""
    x=cleanl(x); x=re.sub(r'\([^()]*\)','',plain(x)); x=re.split(r'\.\s|\. ?$|\bpassed away|\bdied\b|\bborn\b|\bson-in-law of|\bmarried\b|\bson of\b|\bdaughter of\b|\bmurdered\b',x)[0]
    m=re.search(r"(?:^|[,\-:]\s*|\s-\s)(?:is |was |serves as |served as |a |an |the |currently |one of the Rebbe'?s? |among the (?:Rebbe's )?)?(?=(?:Rebbe's )?"+RE+r"\b)(?!Rabbi [A-Z]|Rav [A-Z]|Rebbe |head of household)",x)
    if not m: return ''
    s=x[m.end():]; s=re.sub(r"^(?:of )?(?:the )?Rebbe's shl",'shl',s); s=re.sub(r"^shluchim\b",'shliach',s); s=re.sub(r"^among the (?:Rebbe's )?shluchim",'shliach',s); s=re.sub(r'^one of the shluchim','shliach',s); s=re.sub(r'\bshliach of the Rebbe\b','shliach',s,flags=re.I); s=cap(fin_e(s.replace(' - ',', ')))
    return s if 5<len(s)<130 and not re.match(r'(?:Rabbi|Rav|Rebbe|Head|Student|Member|Among|One of)$',s) else ''
# ---------- everyone
G=json.load(open(R+'web/data/centers.geojson')); C={}
for f in G['features']:
    for c in f['properties'].get('centers') or []: C[str(c['id'])]=(c,f['properties'])
HC=HE['centers']; HP=HE['positions']; info={}; short={}
LINES=collections.defaultdict(list)
for k,g in FN.items():
    f=CR.F[k]
    if len(f)<6: continue
    try: i=node(g)
    except KeyError: continue
    n=N.get(i)
    if n is None: continue
    t=f[0]
    while t[0]=='#': t=CR.F[int(t[1:])][0]
    e=''
    if len(f)>7 and f[7] is not None and t in B and AL[t].get(f[7]) is not None: e=B[t]['el'][AL[t][f[7]]][1]
    # (a daughter's line tells of her husband: he's the shliach)
    who=n
    if f[1]=='dau' and f[4] and not P[n].get('x')==0:
        s=P[n].get('s') or []
        if len(s)==1: who=s[0]
    LINES[who].append((f[5] or '',e,f[1])); 
    if who!=n: LINES[n].append(('\0'+(f[5] or ''),'',f[1]))
# (bio.py: his life by the years, where he learned, the pictures and the rest)
BIO=json.load(open(S+'bio.json')) if os.path.exists(S+'bio.json') else {}
RY={str(r[0]):r[7] for r in json.load(open(R+'web/data/research.json'))['rows'] if r[7] and r[10]!='low'}   # (when each house was founded, where that's sure)
def folk(v,me=None):
    """the people a field names: those on the tree by their number, the rest by name"""
    ts=[]
    if re.search(r'See |#',v): return ts
    for z in re.split(r'[;,]|\band\b',plain(re.sub(r'\((?![^()]*\|)[^()]*\)(?![^\[]*\]\])','',v),1)):
        m=LK.search(z)
        if m:
            e=eres(m[1].split('#')[0].strip()); q=nq(E2H.get(e,'')); i=BYART.get(res(q) or q) if q else None
            if e=='The Rebbe': i=next(i for i,p2 in enumerate(P) if p2['n'][0]=='The Rebbe')
            if i is not None: ts.append(i); continue
            if not q or e.startswith('Chassidus') or 'Chabad' in e: continue
            ts.append([bare(fin_e(m[2] or m[1])),fin_h(bare(q))])
        else:
            z=fin_e(re.sub(r"^(?:Rabbi|R['’]|Reb|the)\s+",'',z.strip()))
            if re.fullmatch(r"[A-Z][\w’'.-]+(?: (?:[A-Z][\w’'.-]+|of|ben|HaLevi|HaKohen)){1,4}",z): ts.append([z,''])
    return [z for i,z in enumerate(ts) if z not in ts[:i] and z!=me]
import say as SY
# (the seven Rebbeim: their lines and towns are told here)
REBL={'The Alter Rebbe':['The first Rebbe of Chabad','האדמו״ר הראשון של חב״ד'],'The Mitteler Rebbe':['The second Rebbe of Chabad','האדמו״ר השני של חב״ד'],'The Tzemach Tzedek':['The third Rebbe of Chabad','האדמו״ר השלישי של חב״ד'],'The Rebbe Maharash':['The fourth Rebbe of Chabad','האדמו״ר הרביעי של חב״ד'],'The Rebbe Rashab':['The fifth Rebbe of Chabad','האדמו״ר החמישי של חב״ד'],'The Frierdiker Rebbe':['The sixth Rebbe of Chabad','האדמו״ר השישי של חב״ד'],'The Rebbe':['The seventh Rebbe of Chabad','נשיא דורנו, האדמו״ר השביעי של חב״ד']}
REBW={'The Alter Rebbe':[['Liozna','ליאזנא'],['Liadi','ליאדי']],'The Mitteler Rebbe':[['Lubavitch','ליובאוויטש']],'The Tzemach Tzedek':[['Lubavitch','ליובאוויטש']],'The Rebbe Maharash':[['Lubavitch','ליובאוויטש']],'The Rebbe Rashab':[['Lubavitch','ליובאוויטש'],['Rostov','רוסטוב']],'The Frierdiker Rebbe':[['Lubavitch','ליובאוויטש'],['Rostov','רוסטוב'],['Leningrad','לנינגרד'],['Riga','ריגא'],['Warsaw','ורשה'],['Otvotzk','אוטבוצק'],['Crown Heights','קראון הייטס']],'The Rebbe':[['Crown Heights','קראון הייטס']],'Reb Levi Yitzchok Schneerson':[['Yekaterinoslav','יקטרינוסלב']]}
def told(en,he,woman):
    """what he was, in the set wording: [[English, Hebrew], ...]"""
    return SY.both([z for z in en if z],[z for z in he if z],1 if woman else 0)
def town_in(v):
    """(the town of his first position: "Shliach in Calgary" -> Calgary)"""
    for e,h in v:
        m=re.search(r' (?:in|of|at) ([^,]+(?:, [^,]+)?)$',e); t=m and SY.town(m[1].split(' in ')[-1])
        if t and t[0] not in SY.AREA and t[0]!='770': return list(t)
    return None
# ("Known as": only the names in called.txt, as they're said there)
CALLED={}
for l in open('called.txt',encoding='utf8'):
    if l.strip() and l[0]!='#': z=[x.strip() for x in l.rstrip('\n').split('|')]+['','']; CALLED[z[0]]=[z[0] if z[1]=='=' else z[1],z[2]] if z[1] not in('','-') else None
NOTC=collections.Counter()
def called(k,nm):
    if k not in CALLED: NOTC[k]+=1; return None
    z=CALLED[k]; w=lambda x:{re.sub('[^a-z]','',y.lower()) for y in x.split()}-{'r','rabbi','reb','the'}
    return z if z and not w(z[0])<=w(nm) else None
# (whoever heads a shetach says so first, and what he's called there: "Berel"; owner, Dec 31)
import heads as HD
THEH=set('West Coast|Upper Midwest|Maritimes|Lower Balkans|South Area|Merrimack Valley|North Shore|Inland Empire|East Valley|South Bay|Greater South Bay|Florida Panhandle|Cayman Islands|U.S. Virgin Islands|Mexican Caribbean'.split('|'))|SY.THE
FM=json.load(open(R+'web/data/family-map.json')); HEADS=HD.heads(P,FM)
json.dump(FM,open(R+'web/data/family-map.json','w'),ensure_ascii=False,separators=(',',':'))   # (with the former heads: "former:illinois|Shlomo Zalman Hecht")
def headline(l,dead):
    """[[kind, id, [English, Hebrew], [from, to]], ...] -> his line"""
    now=[z for z in l if z[0] in('shetach','sub','within')]; was=[z for z in l if z[0]=='former']; k=now or was
    if not k: return None
    e=[re.sub('^The ','the ',z[2][0]) for z in k]; e=[('the ' if x in THEH else '')+x for x in e]; e=['Eretz Yisroel' if x=='Israel' else x for x in e]; h=['ארץ הקודש' if z[2][0]=='Israel' else z[2][1] for z in k]
    inh=lambda x:'ב'+x[1:] if re.match('ה(?:חוף|מערב|קרוליינות|מחוזות|קריביים|רפובליקה|איים|ברונקס|אי |עמק|פרברים|עיר |איסט)',x) else SY.bh(x)
    if e==['Virginia']: return ['Executive director of Chabad of Virginia','מנכ״ל חב״ד וירג׳יניה']
    t={'shetach':('Head shliach','השליח הראשי'),'former':('Head shliach','השליח הראשי'),'sub':('Regional head shliach','השליח הראשי האזורי'),'within':('Local head shliach','השליח הראשי המקומי')}[k[0][0]]
    a,b=f"{t[0]} of {SY.lst(e,1)}",f"{t[1]} {SY.lst([inh(x) for x in h],0)}"
    if not now:
        y=[x[:4] for x in was[0][3]]; y=f", {y[0]}–{y[1]}" if y[0] and y[1] else f" until {y[1]}" if y[1] else ''; a+=y; b+=y.replace('until','עד')
        if not dead and not y: a='Formerly h'+a[1:]; b=b.replace(' הראשי',' הראשי לשעבר',1)
    return [a,b]
def goes(n,p):
    """(what he goes by on the map, where it isn't the name here)"""
    own=set(HD.parts(p['n'][0]+' x')[0])|{re.sub('[^a-z]','',w.lower()) for w in p['n'][0].split()}; words={re.sub('[^a-z]','',w.lower()) for w in p['n'][0].split()}
    for w in [z for z in HEADNAME.get(n,())]+[k for _,k in p.get('c') or []]:
        g=w.split()[:-1]
        if g and len(g[0])>2 and not g[0].endswith('.') and re.sub('[^a-z]','',g[0].lower()) not in words: return g[0]
    return None
HEADNAME=collections.defaultdict(list); _l=[]; HD.heads(P,FM,_l)
for z in _l:
    if z[3] is not None: HEADNAME[z[3]].append(z[2])
DISP={s['id'] for s in json.load(open(R+'web/data/shetachim.json'))['shetachim'] if re.match('Disputed',s.get('headShliach') or '')}
st=collections.Counter()
# (what the teshuros tell of him, teshuros.txt: only where nothing's told yet)
TSH={}; _n={i:n for n,i in enumerate(IDS)}; TBAD=collections.Counter()
if os.path.exists(S+'tsh.json'):
    for i,v in json.load(open(S+'tsh.json')).items():
        if int(i) in _n: TSH[_n[int(i)]]=v
def tplace(v):
    w=SY.places(v,1)
    if not w: TBAD[v]+=1
    return w[0] if w else None
def teshura(o,v,p):
    for q in('b','d'):
        z=dict(o.get(q) or {}); w=v.get(q) or {}; own=v.get(q.upper())
        if own: z.pop('d',None); z.pop('g',None)   # (the owner's own word, from the page)
        if w.get('d') and not z.get('d'):
            t=date(re.sub('Shushan Purim','15 Adar',re.sub(r'\bPurim','14 Adar',w['d'])))
            if t and (not t[2] or t[2]==p.get(q) or p.get(q) in(None,1)): z['d'],z['g']=t[0],t[1]
        if w.get('p') and not z.get('p'):
            t=tplace(w['p'])
            if t: z['p']=t
        z={k:x for k,x in z.items() if x and x[0]}
        if z: o[q]=z
        elif own: o.pop(q,None)
    if v.get('u') and 'u' not in o:
        t=SY.buried(v['u'])
        if t: o['u']=t
        else: TBAD['u '+v['u']]+=1
    if v.get('L'):   # (the owner's own word, from the page: before anybody's, and a town not known here as he wrote it; "-": none)
        o.pop('w',None); o.pop('l',None)
        if v['l']!='-': e_,_,h_=v['l'].partition('|'); o['l']=[tplace(e_.strip()) or [e_.strip(),h_.strip()]]
    elif v.get('l') and 'l' not in o and 'w' not in o:
        l=[t for t in (tplace(z.strip()) for z in v['l'].split('/')) if t]
        if l: o['l']=l
for n,p in enumerate(P):
    o={}; a=p.get('a'); nm=p['n'][0]; reb=nm=='The Rebbe'; w_=p.get('x')==1; tanach=(p.get('b') or p.get('d') or 9999)<4000
    card=None; en=[]; he=[]
    if a and a in B:
        b=dict(B[a]['e'] or {}); h=B[a]['h'] or {}; ea=B[a].get('en')
        if ea:
            for k,v in intro_e(ea).items(): b.setdefault(k,v)
        en=[desc_e(B[a].get('s') or '')]+roles_e(b.get('roles') or ''); he=desc_h(a)
        for q,k in(('b','birth'),('d','death')):
            if reb: continue
            z={}; t=date(b[k+'_date']) if b.get(k+'_date') else None; y=p.get(q)
            if t and (not y or y==1 or not t[2] or t[2]==y): z['d'],z['g']=t[0],t[1]
            w=SY.places(b.get(k+'_place') or '',1)
            if w: z['p']=w[0]
            z={k:v for k,v in z.items() if v and v[0]}
            if q=='d' and not y: z={}
            if z: o[q]=z
        if not reb:
            u=SY.buried(b.get('burial_place') or '') if b.get('burial_place') else None
            if u: o['u']=u
        l=SY.places(b.get('residence') or ''); w=REBW.get(nm) or SY.places(b.get('activity_place') or '')
        if nm in REBW: l=[]
        if l: o['l']=l
        if w and [z[0] for z in w]!=[z[0] for z in l]: o['l' if reb else 'w']=w
        # (on the card: where he served, or lived, last)
        land=lambda y:y[0] in SY.AREA
        z=[y for y in w[::-1] if not land(y)] or [y for y in l[::-1] if not land(y)] or w[::-1] or l[::-1]
        if z: card=z[0]
        if b.get('nickname') and nm not in REBL:
            k=[cap(fin_e(z)) for z in re.split(r'[;,]|\bor\b',plain(b['nickname'])) if z.strip()]; _,l1=intro(a)
            m=re.search(r"(?:מכונה|ידוע בכינוי|הידוע בכינוי|בכינוי|ידוע כ|הידוע כ|נודע בכינוי)[^'א-ת\"]*(?:בפי כל )?['\"]{2,3}([^'\"]+(?:['\"][^'\"]+)?)['\"]{2,3}",l1); kh=fin_h(plain(h.get('כינוי') or (m[1] if m else '')))
            k=called(', '.join(k),nm)
            if k: o['k']=k
        for k,q in(('teachers','t'),('predecessor','pr'),('successor','su'),('students','td')):
            if b.get(k) and not reb:
                ts=folk(b[k],n)
                if ts: o[q]=ts
        g=BIO.get(a) or {}
        if nm not in REBL and not tanach:
            for k,q in(('y','e'),('learned','y'),('at','i'),('mem','m'),('craft','j')):
                if g.get(k): o[q]=g[k]
            v={k:g[k] for k in('kv','mk','sem','left','jail','army','era','desc') if g.get(k)}
            if v: o['v']=v
        if g.get('g'): o['g']=g['g']
        if b.get('works') and 'See' not in b['works']:
            w=[fin_e(z) for z in plain(b['works']).split(';') if z.strip()]; hw=[fin_h(z) for z in re.split(r'[;,](?![^()]*\))',plain(h.get('חיבוריו') or '')) if z.strip()]
            w=[z for z in w if len(z)<90 and not re.match(r'and |See',z)]
            if w or hw: o['o']=[w,hw]
        st['article']+=1
    v=[list(REBL[nm])] if nm in REBL else [] if tanach else told(en,he,w_)
    if not v and nm not in REBL and not tanach:
        # (one with no article, or none that says: the line that names him in his father's)
        sh=se=''; tw=None
        for hl,el,rel in LINES.get(n,[]):
            fr=hl.startswith('\0'); s,t=line_h(hl.lstrip('\0'))
            if t and not tw: tw=t
            if fr: continue
            if s and (not sh or len(s)>len(sh)): sh=s
            z=line_e(el) if el else ''
            if z and len(z)>len(se): se=z
        nw={z.lower() for z in p['n'][0].split() if len(z)>3}
        if se and nw&{z.lower() for z in re.findall(r"[A-Za-z']+",se)} and not re.match('Shliach|Shlucha|Rabbi of|Rav of|Director|Author',se): se=''
        v=told([se],[sh],w_); st['by a line']+=bool(v)
        t=town_in(v) or (tw and SY.town(tw[0]))
        if t and not card:
            card=list(t)
            if 'l' not in o and 'w' not in o and not any(t[0] in e for e,_ in v): o['l']=[card]
    if n in TSH and not reb:
        teshura(o,TSH[n],p); st['teshuros']+=1
        if TSH[n].get('s') and not v: v=[TSH[n]['s'].split('/')]
        if TSH[n].get('L'): card=o['l'][-1] if o.get('l') else None
        elif not card and o.get('l'): card=o['l'][-1]
    hd=headline([z for z in HEADS.get(n,[]) if z[1] not in DISP],p.get('d'))
    if hd: v=[hd]+[z for z in v if not re.match(r"(?:Formerly )?(?:[Hh]ead |[Cc]hief )?[Ss]hliach(?: (?:in|of|to) .*)?$",z[0]) and z[0]]; st['heads']+=1; v=v[:1]+[[(lambda y:y[:1].upper()+y[1:])(re.sub(r'^[Hh]ead shliach (?:and|,) ?','',e)),re.sub(r'^(?:השליח הראשי|שליח ראשי) ו','',h)] for e,h in v[1:]]; v=[z for i,z in enumerate(v) if z not in v[:i]]
    else: v=[z for z in ([re.sub(r'^((?:Chief rabbi|Rav) and )?[Hh]ead shliach (?:of|in) (?!the .* kehillah)|^Head shliach$',lambda m:'Shliach' if m[0]=='Head shliach' else (m[1] or '')+('shliach in ' if m[1] else 'Shliach in '),e),h.replace('השליח הראשי','שליח')] for e,h in v) if z[0] or z[1]]
    if 'k' not in o:
        k=goes(n,p); k=k and called(k,nm)
        if k: o['k']=k; st['called']+=1
    # (his house on the map says it already: "Shliach in Calgary")
    if v: o['s']=[re.sub(r'(?:the )?Chassidic [Mm]ovement\b','Chassidus',v[0][0] or ''),*v[0][1:]]
    if v[1:]: o['r']=v[1:]
    if not card and v: card=town_in(v)
    if p.get('c'):
        hh=[]
        for cid,k in p['c']:
            c,q=C[cid]; m=next((z for z in c.get('personnel') or [] if f"{(z.get('firstName') or '').strip()} {(z.get('lastName') or '').strip()}"==k),None) or {}
            pos=(m.get('position') or '').strip(); pos='' if re.fullmatch(r'(?i)of blessed memory|o\.?b\.?m\.?',pos) else pos; ph=HP.get(pos,'') if pos else ''
            if isinstance(ph,list): ph=ph[1 if p.get('x') else 0]
            if re.search('[א-ת]',pos): pos={'מנהל':'Director','שליחה':'Shlucha','רב בית הכנסת המקומי':'Rabbi of the local shul'}.get(pos,'')
            pos=pos.replace("''","’"); nc=(c.get('name') or '').strip(); hh.append([cid,[nc,c.get('nameHe') or HC.get(nc) or nc],[pos,ph]]+([RY[str(cid)]] if str(cid) in RY else []))
            if m.get('from') and 'f' not in o: o['f']=[m['from'],m.get('fromHe') or '']
        if hh: o['h']=hh; st['on the map']+=1
    if card: short[n]=[card[0].split(', ')[0],card[1].split(', ')[0] if card[1] else '']
    if o: o['n']=p['n'][0]; info[n]=o
# ---------- whom he comes from (einikel.py, einikel.txt)
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from einikel import descends
DS,DT,DBAD,DD=descends(P)   # (z: by a line on the tree; zx: only told, not shown on the page)
def above(i):
    s=set(); q=[i]
    while q:
        for z in P[q.pop()].get('p',[]):
            if z>=0 and z not in s: s.add(z); q.append(z)
    return s
for n in {*DS,*DT,*[n for n,o in info.items() if isinstance((o.get('v') or {}).get('desc'),int)]}:
    if not any(P[n]['n']): continue
    o=info.setdefault(n,{'n':P[n]['n'][0]}); d=(o.get('v') or {}).pop('desc',None); l=list(DS.get(n,[])); t=list(DT.get(n,[]))
    if isinstance(d,int) and d not in l:
        if d not in above(n): t=[d]+[z for z in t if z!=d]
        elif not any(z in DD.get(d,()) for z in l): l=[d]+l
    if l: o['z']=l
    if t: o['zx']=t
print('descends from',sum(1 for o in info.values() if 'z' in o),'only told',sum(1 for o in info.values() if 'zx' in o),'NOT FOUND' if DBAD else '',*DBAD)
# ---------- written
out=R+'web/data/people'; os.makedirs(out,exist_ok=True); PACKS=128; pk=collections.defaultdict(dict)
for n,o in info.items(): pk[n%PACKS][n]=o
for i in range(PACKS): json.dump(pk[i],open(f'{out}/{i}.json','w'),ensure_ascii=False,separators=(',',':'))
cnt=collections.Counter(z[0] for z in short.values()); hb={}
for e,h in short.values():
    if h: hb.setdefault(e,collections.Counter())[h]+=1
pl=[z for z,_ in sorted(cnt.items(),key=lambda z:(-z[1],z[0]))]; at={z:i for i,z in enumerate(pl)}
for n,p in enumerate(P):
    p.pop('l',None)
    if n in short: p['l']=at[short[n][0]]
D['pl']=[[z,hb[z].most_common(1)[0][0] if z in hb else ''] for z in pl]
for cid,v in D['h'].items():
    q=C[cid][1]; k=q['region'] if q['region'] in STATE else q['country']; D['h'][cid]=[v[0],v[1],STATE.get(k,''),AH.get(k,'')]
for p in P: p['n'][1]=re.sub(r'(?<=[א-ת])"(?=[א-ת])','״',p['n'][1])
json.dump(D,open(R+'web/data/family.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({str(k):v for k,v in info.items()},open(S+'info.json','w'),ensure_ascii=False)
if TBAD: print('TESHUROS, NO SUCH TOWN',dict(TBAD))
F_=lambda k:sum(1 for o in info.values() if k in o)
print('profiles',len(info),dict(st),{k:F_(k) for k in ['s','b','d','u','l','w','r','k','t','o','h','e','y','i','m','j','v','g','f','pr','su','td']},'a place on the card',len(short),'places',len(pl))
print('not in called.txt:',dict(NOTC)); print('one line: both',sum(1 for o in info.values() if o.get('s') and all(o['s'])),'English only',sum(1 for o in info.values() if o.get('s') and o['s'][0] and not o['s'][1]),'Hebrew only',sum(1 for o in info.values() if o.get('s') and o['s'][1] and not o['s'][0]))
