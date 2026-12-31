# The Chabadpedia articles of everyone on the family tree, for web/article.html (owner, Dec 31: "Instead of linking to
# Chabadpedia, you can make some sort of beautiful interface ... And you would present the article locally on the website").
# From the wikitext in the private copy (/home/user/chabadpedia) to clean HTML, in small packs under web/data/articles:
#   <n>.json  {title: {h: the article, i: its first picture, c: that picture's caption, e: the English article's title}}
#   n = the title's place among PACKS (fnv1a, as in article.html)
# Run: python3 -s build.py   (about 40 s; needs mwparserfromhell)
import json,re,os,html,hashlib,gzip,collections,sys,urllib.parse
from concurrent.futures import ProcessPoolExecutor
import mwparserfromhell as M
from mwparserfromhell.nodes import Text,Wikilink,ExternalLink,Template,Tag,Heading,HTMLEntity,Comment,Argument
C='/home/user/chabadpedia/'; W=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/web/'
PACKS=128
# (the Rebbe's own article is here as the others are, without what Chabadpedia, the mishichistim's side, says in it of who Moshiach is;
# owner, Dec 31: "what are you a mishichist?")
REBBE_ART='רבי מנחם מענדל שניאורסאהן (אדמו"ר שליט"א)'
def rebbe(w):
    for a,b,n in ((r', \[\[הרבי כמלך המשיח\|מלך המשיח\]\] \[\[שליט"א\]\]','',1),(r', ו\[\[פסק הדין שהרבי הוא מלך המשיח\|מוגדר\]\].*?והשלימה\]\]\.','.',1),(r"\nב\[\[ג' בתמוז\]\] \[\[תשנ\"ד\]\] נעלם[^\n]*",'',1),
        (r'\n==הרבי כמלך המשיח==\n.*?(?=\n==[^=])','',1),(r'\n\*בשנת \[\[תשנ"ג\]\] החל לעודד הכרזת[^\n]*','',1),(r', והתחלת פעולתו כמלך המשיח בתיקון העולם','',1),(r'\n\*[^\n]*(?:הרבי-מלך-המשיח|"הרבי חי וקיים")[^\n]*','',2)):
        w,k=re.subn(a,b,w,flags=re.S)
        if k!=n: print('!! the Rebbe’s article, changed there:',k,a[:50])
    return w
F=json.load(open(W+'data/family.json')); PEOPLE={p['a'] for p in F['p'] if p.get('a')}
IDX={c[2]:c[3] for c in (l.split('\t') for l in open(C+'index.tsv').read().split('\n')[1:]) if len(c)>3 and c[1]=='0'}
RED={c[0]:c[1] for c in (l.split('\t') for l in open(C+'redirects.tsv').read().split('\n')[1:]) if len(c)>1}
# what's linked from everywhere (a Jew, chinuch, London) is only a word here
def common():
    n=collections.Counter()
    for t in PEOPLE&set(IDX):
        n.update({RED.get(a,a) for a in (x.split('#')[0].strip().replace('_',' ') for x in re.findall(r'\[\[([^|\]]+)',open(C+IDX[t]).read()))})
    return {t for t,k in n.items() if k>14}
COMMON=common()
E=lambda s: html.escape(s,quote=False)
def fnv(s):
    h=0x811c9dc5
    for b in s.encode(): h=((h^b)*0x01000193)&0xffffffff
    return h%PACKS
def pic(name):
    n=re.sub(r'\s+',' ',name.replace('_',' ')).strip(); n=(n[:1].upper()+n[1:]).replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest()
    return f'{h[0]}/{h[:2]}/{urllib.parse.quote(n)}'
YEAR=re.compile(r'''^(?:ה?['"׳״]?ת[א-ת]{0,3}["״'׳][א-ת]|ה?ת[א-ת]{1,3}["״][א-ת]|\d{3,4}|(?:[א-ל][א-ט]?["'׳״]?[א-ט]?['׳]? (?:ב|ב?מר)?(?:תשרי|מר ?חשון|חשון|חשוון|כסלו|טבת|שבט|אדר|ניסן|אייר|סי?ו?ון|תמוז|(?:מנחם )?אב|אלול).*))$''')
# a small word after a link, for what it is or whose site it's on
ICON={'וידאו':'וידאו','וידיאו':'וידאו','סרטון':'וידאו','צליל':'אודיו','אודיו':'אודיו','PDF':'PDF','pdf':'PDF','תמונה':'תמונה','אינפו':'חב"ד אינפו','חב"ד אינפו':'חב"ד אינפו','וידפו':'חב"ד אינפו, וידאו',
 'COL':'COL','Col':'COL','col':'COL','חב"ד און ליין':'COL','COLlive':'COLlive','אנש':'אנ"ש','אנ"ש':'אנ"ש','בית חבד':'בית חב"ד','בית חב"ד':'בית חב"ד','בית חב"ד (אתר)':'בית חב"ד','אתר בית חבד':'בית חב"ד',
 'לחלוחית':'לחלוחית גאולתית','הגאולה':'הגאולה','שטורעם':'שטורעם','בית משיח':'בית משיח','שבועון בית משיח':'בית משיח','שבועון כפר חב"ד':'כפר חב"ד','כפר חב"ד':'כפר חב"ד','JEM':'JEM','חב"ד בישראל':'חב"ד בישראל',
 'חבד בישראל':'חב"ד בישראל','חב"ד FM':'חב"ד FM','נשי':'נשי','הב':'היברובוקס','אנגלית':'אנגלית','באנגלית':'אנגלית','יידיש':'יידיש','יוטיוב':'יוטיוב','תורת הרבי':'תורת הרבי'}
DROP=set('''הערות שוליים|פירוש נוסף|מפנה|אין תמונה|קצרמר|קישור שבור|דרוש מקור|הבהרה|להשלים|עריכה|לשכתב|מקורות|דרושים מקורות|דרושה הבהרה|עדכון|דרייב|מיון רגיל|DEFAULTSORT|יחי|השלמה|סימון זכויות|אזהרה|שינוי|בעבודה|למחיקה|לאחד|איחוד|הערות'''.split('|'))
REBBE=re.compile(r'''((?:כ"ק )?(?:אדמו"ר|האדמו"ר|הרבי|מרן)(?: מליובאוויטש)?)(?: מלך המשיח)?,? שליט"א(?: מלך המשיח)?''')
ziya=lambda t:REBBE.sub(lambda m:('כ״ק אדמו״ר' if m[1]=='הרבי' else m[1])+' זי״ע',t)  # (owner, Dec 31: never הרבי זי״ע)
unknown=collections.Counter()
class Conv:
    def __init__(s,title): s.title=title; s.notes=[]; s.named={}; s.lead=None; s.en=None; s.quote=0; s.innote=0; s.blocks=[]
    def text(s,t):
        t=t.replace("'''''",'').replace("'''",'').replace("''",'') if "''" in t else t
        t=re.sub(r'__[A-Zא-ת_]+__','',t)
        # (what was never closed there)
        if re.search(r'[\[\]{}]{2}',t): t=re.sub(r'\[\[(?:קובץ|תמונה|File):[^\]]*|\{\{[^|{}]*\|(?:\w+=)?|\{\{|\}\}|\[\[(?:[^|\]]*\|)?|\]\]','',t)
        if not s.quote: t=ziya(t)
        return E(t)
    def go(s,code): return ''.join(s.node(n) for n in code.nodes) if code is not None else ''
    def inline(s,code): return re.sub(r'\s*\n\s*',' ',s.go(code)).strip(' \x03\x04\x05\x06')
    def block(s,h):  # a block kept whole through the line pass
        s.blocks.append(h); return f'\n\x07{len(s.blocks)-1}\x07\n'
    def link(s,title,shown):
        t=title.split('#')[0].strip().replace('_',' ').lstrip(':'); t=RED.get(t,t)
        if not shown.strip(): return ''
        if t in PEOPLE: return f'<a href="?a={urllib.parse.quote(t)}">{shown}</a>' if t!=s.title else shown
        if t not in IDX or t in COMMON or YEAR.match(t) or re.sub('<[^>]*>','',shown).strip()=='': return shown
        return f'<a class="x" href="https://chabadpedia.co.il/index.php/{urllib.parse.quote(t.replace(" ","_"))}">{shown}</a>'
    def out(s,url,shown):
        if not re.match(r'(?:https?:)?//',url): return shown
        return f'<a class="o" href="{html.escape(url)}">{shown}</a>'
    def file(s,n):
        name=str(n.title).split(':',1)[1].strip(); cap=''
        if re.search(r'\.(?:pdf|mp3|ogg|webm|mp4|djvu)$',name,re.I): return ''
        P=[]
        if n.text is not None:  # the last part that isn't a setting is the caption
            parts=[[]]
            for x in n.text.nodes:
                if isinstance(x,Text):
                    q=str(x).split('|'); parts[-1].append(q[0])
                    for z in q[1:]: parts.append([z])
                else: parts[-1].append(x)
            for p in parts:
                raw=''.join(map(str,p)).strip()
                if not raw or re.fullmatch(r'(?:ממוזער|thumb|thumbnail|שמאל|ימין|מרכז|left|right|center|ללא|none|מסגרת|frame|frameless|לא ממוסגר|גבול|border|upright.*|\d+ ?(?:px|פיקסלים)?|\d*x\d+ ?(?:px|פיקסלים)|(?:alt|קישור|link|טקסט|גובה|עמוד|page)\s*=.*)',raw,re.I): continue
                P=p
            cap=''.join(s.text(x) if isinstance(x,str) else s.node(x) for x in P); cap=re.sub(r'\s+',' ',cap.replace('\x03','')).strip()
        if s.innote: return ''
        return s.figure(name,cap)
    def figure(s,name,cap):
        if s.lead is None and re.search(r'\.(?:jpe?g|png|webp|gif|bmp|jfif|tiff?)$',name,re.I): s.lead=(pic(name),cap); return ''
        return s.block(f'<figure><img data-f="{pic(name)}" alt="" loading="lazy">'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>')
    def note(s,code,name=None):
        if name and code is None:
            if name not in s.named: s.named[name]=len(s.notes); s.notes.append('')
            k=s.named[name]
        else:
            if s.innote: t=s.inline(code); return f' ({t})' if t else ''
            s.innote+=1; t=s.inline(code); s.innote-=1
            if not re.sub(r'<[^>]*>|\s','',t): return ''
            if name and name in s.named: k=s.named[name]; s.notes[k]=s.notes[k] or t
            else:
                k=len(s.notes); s.notes.append(t)
                if name: s.named[name]=k
        return f'\u2060<sup><a href="#n{k+1}" id="r{k+1}">{k+1}</a></sup>'
    def date(s,d):
        d=d.strip(); m=re.match(r'(\d{4})[-/.](\d\d?)[-/.](\d\d?)$',d)
        if m: return f'{int(m[3])}.{int(m[2])}.{m[1]}'
        m=re.match(r'(\d\d?)[-/.](\d\d?)[-/.](\d{4})$',d)
        return f'{int(m[1])}.{int(m[2])}.{m[3]}' if m else ''
    def tpl(s,n):
        name=re.sub(r'\s+',' ',str(n.name).replace('_',' ')).strip(); name=re.sub(r'^תבנית:','',name); name=(RED.get('תבנית:'+name) or name).replace('תבנית:','')
        g=lambda *k: next((n.get(x).value for x in k if n.has(x,ignore_empty=True)),None)
        S=lambda *k: re.sub(r'\s+',' ',s.inline(g(*k))) if g(*k) is not None else ''
        R=lambda *k: str(g(*k)).strip() if g(*k) is not None else ''
        if name in('הערה','מקור','ביאור') or name=='#tag:ref':
            c=g('1','הערה','תוכן'); nm=R('שם','2') if name!='ביאור' else ''
            if c is None and not nm: return ''
            return s.note(c,nm or None)
        if name.startswith('קישור ') or name in('כפר','בית','היברובוקס','אוצר החכמה','קישור'):
            d=lambda *k: (', '+s.date(R(*k))) if s.date(R(*k)) else ''
            who=lambda *k: (S(*k)+', ') if S(*k) and not re.search(r'[a-z]{4}',S(*k)) else ''
            more=(', '+S('מידע נוסף')) if S('מידע נוסף') else ''
            at=lambda x: '' if R('ללא אתר') else f' <i>{E(x)}</i>'
            if name in('קישור חבד און ליין','קישור חב"ד און ליין'): return who('כותב','3')+s.out('https://col.org.il/news/'+R('1'),S('כותרת','2'))+more+d('תאריך','4')+at('COL')
            if name in('קישור חב"ד אינפו','קישור חבד אינפו'): return who('כותב','3')+s.out('https://chabad.info/?p='+R('1'),S('כותרת','2'))+more+d('תאריך','4')+at('חב"ד אינפו')
            if name in('קישור חבד אינפו ישן','קישור חב"ד אינפו ישן'): return who('כותב','3')+s.out('http://old2.ih.chabad.info/#!g=1&url=article&id='+R('1'),S('כותרת','2'))+more+d('תאריך','4')+at('חב"ד אינפו')
            if name=='קישור היברובוקס': return s.out('https://www.hebrewbooks.org/pdfpager.aspx?req='+R('1')+('&pgnum='+R('2') if R('2') else ''),S('כותרת','3'))+more
            if name=='קישור ספריית חבד': return s.out('https://chabadlibrary.org/books/'+R('1'),S('כותרת','2'))+(' מתוך '+S('מתוך','3') if S('מתוך','3') else '')+more
            if name=='קישור שטורעם':
                u='http://www.shturem.net/'+(R('קובץ','נתיב') or f"index.php?section={R('2') or 'news'}&id={R('1')}")
                return who('כותב','4')+s.out((f"https://web.archive.org/web/{R('ארכיון')}/" if R('ארכיון') else '')+u,S('כותרת','3'))+more+at('שטורעם')
            if name in('כפר','בית'):
                return ('\n\x03' if S('1') else '')+(S('1')+', ' if S('1') else '')+f'<b>{S("2")}</b>, '+('שבועון כפר חב"ד' if name=='כפר' else 'שבועון בית משיח')+(f', גיליון {S("3")}' if S('3') else '')+(f', עמוד {S("4")}' if S('4') else '')+(f' ({S("5")})' if S('5') else '')
            if name in('היברובוקס','אוצר החכמה'):
                pg=R('עמוד דיגיטלי'); u=(f'https://www.hebrewbooks.org/pdfpager.aspx?req={R("3")}&pgnum={pg}' if pg else f'https://www.hebrewbooks.org/{R("3")}') if name=='היברובוקס' else f'https://tablet.otzar.org/he/book/book.php?book={R("3")}'+(f'&pagenum={pg}' if pg else '')
                t=S('כותרת') or S('2'); b=', '.join(x for x in((S('2') if S('כותרת') else ''),S('כרך'),S('מקום הוצאה'),S('שנת הוצאה'),('עמ\' '+S('עמ') if S('עמ') else ''),S('4')) if x)
                return (S('1')+', ' if S('1') else '')+s.out(u,t)+(', '+b if b else '')
            t=S('כותרת','2','1'); unknown[name]+=1; return t
        if name=='דמות': return s.info(n,g)
        if name in('ציטוטון',):
            s.quote+=1; q=S('1'); s.quote-=1; q=q.strip('"״“”'); return f'<q>{q}</q>'+(f' ({S("2")})' if S('2') else '')
        if name=='ציטוט' or name=='ציטוט ארוך':
            c=g('תוכן','1','ציטוט'); s.quote+=1; q=s.go(c) if c is not None else ''; s.quote-=1; by=S('מקור','2') 
            return s.block('<blockquote>'+s.lines(q)+(f'<cite>{by}</cite>' if by else '')+'</blockquote>')
        if name=='חלונית':
            s.quote+=1; q=s.go(g('תוכן')) if g('תוכן') is not None else ''; s.quote-=1
            return s.block('<aside>'+(f'<h4>{S("כותרת")}</h4>' if S('כותרת') else '')+s.lines(q)+'</aside>')
        if name=='טורים': return '\n'+(s.go(g('תוכן','1')) if g('תוכן','1') is not None else '')+'\n'
        if name in('ערך מורחב','הפניה לערך מורחב'):
            c=g('ערך'); q=S('ערך') if c is not None and '[[' in str(c) else ', '.join(s.link(R(str(k)),S(str(k))) for k in range(1,5) if R(str(k)))
            q=q or S('1'); return s.block(f'<p class="more">ערך מורחב: {q}</p>') if q else ''
        if name=='חב"דטקסט': return S('2') or S('1').replace('#',', ')
        if name=='ה': return s.link('ה'+R('1'),E(R('1')))
        if name=='מונחון': return S('1')
        if name in('*','נקודה'): return ' • '
        if name=='ש': return ' '
        if name in('=','!','רווח קשיח','רווח קל'): return {'=':'=','!':'|'}.get(name,' ')
        if name=='תע': d=s.date(R('1')) ; m=re.match(r'(\d\d?)/(\d\d?)/(\d{4})$',R('1')); return f'{int(m[2])}.{int(m[1])}.{m[3]}' if m else d
        if name=='קובץ': return s.figure(R('1')+'.'+(R('3') or 'jpg'),S('2'))
        if name=='סדרה':
            r=S('רשימה')
            if not r: return ''
            a,b=S('הקודם'),S('הבא'); x=lambda q: q and q.strip(' -–—') 
            return s.block('<div class="line">'+f'<b>{r}</b>'+(f'<span>{S("שנה")}</span>' if S('שנה') else '')+(f'<p><i>{S("כותרת הקודם") or "הקודם"}</i>{a}</p>' if x(a) else '')+(f'<p><i>{S("כותרת הבא") or "הבא"}</i>{b}</p>' if x(b) else '')+'</div>')
        if name in ICON: return f' <i>{E(ICON[name])}</i>'
        if name in DROP or name.startswith(('עץ משפחת','משפחת ','בית רבי','שלוחי ','חברי ','רבני ','נאמני ','סדר הדורות','מיון רגיל','ניווט','צאצאי','תומכי ','יחידה','#','PAGENAME')) : return ''
        if name=='ציטוט-צף': q=S('תוכן','1'); return s.block(f'<blockquote><p>{q}</p></blockquote>') if q else ''
        if name in('כתב קטן','קו תחתון','ללא גלישה','קישור אם קיים','מה','חב"ד','קח','יישור טקסט'): return S('1') if name!='חב"ד' else ' <i>חב"ד</i>'
        if name in('עברית','קטן','גדול','הדגשה','צבע','nowrap','ltr','rtl','LTR','RTL','משמאל לימין','דו כיווני','יחידת טקסט','טקסט'): return S('2') or S('1')
        unknown[name]+=1; return ''
    def info(s,n,g):
        im=str(g('תמונה') or '').strip()
        if im and im not in('ללא','אין תמונה') and s.lead is None:
            im=re.sub(r'^\[\[(?:קובץ|תמונה|File|Image):|[|\]].*$','',im); cap=s.inline(g('תיאור')) if g('תיאור') is not None else ''; s.lead=(pic(im),cap)
        L=[('כינוי','כינוי'),('לידה','תאריך לידה'),('מקום לידה','מקום לידה'),('פטירה','תאריך פטירה'),('מקום פטירה','מקום פטירה'),('מקום קבורה','מקום קבורה'),('מדינה','מדינה'),('השכלה','השכלה'),('מקום מגורים','מקום מגורים'),('מקום פעילות','מקום פעילות'),
           ('שנות הפעילות','שנות הפעילות'),('השתייכות','השתייכות'),('תחומי עיסוק','תחומי עיסוק'),('תפקיד','תפקיד'),('קודמו בתפקיד','קודמו בתפקיד'),('יורשו בתפקיד','יורשו בתפקיד'),('תפקידים נוספים','תפקידים נוספים'),('תפקידים בעבר','תפקידים בעבר'),
           ('רבותיו','רבותיו'),('תלמידיו','תלמידיו'),('בני דורו','בני דורו'),('חיבוריו','חיבוריו'),('בעל','בעל'),('אשה','אשה'),('אשה','אישה'),('בן זוג','בן זוג'),('אב','אב'),('אם','אם'),('ילדים','ילדים'),('צאצאים','צאצאים'),('חותן','חותן'),('חתנים','חתנים')]
        r=[]
        for a,b in L:
            v=g(b); v=re.sub(r'(?:<br>\s*)+$','',re.sub(r'\s*\n\s*[\x03\x04]*','<br>',s.go(v).strip(' \n\x03'))) if v is not None else ''
            if re.sub(r'<[^>]*>|\s','',v) and v.strip() not in('-','–'): r.append(f'<dt>{a}</dt><dd>{v}</dd>')
        return s.block('<dl>'+''.join(r)+'</dl>') if r else ''
    def node(s,n):
        if isinstance(n,Text): return s.text(str(n))
        if isinstance(n,HTMLEntity): return E(n.normalize()) if n.normalize() not in '\u200e\u200f' else ''
        if isinstance(n,(Comment,Argument)): return ''
        if isinstance(n,Wikilink):
            t=str(n.title).strip(); m=re.match(r'^:?([^:]{1,14}):',t)
            if m:
                k=m[1].strip()
                if k in('קובץ','תמונה','File','Image','file','image','קבץ') and t[0]!=':': return s.file(n)
                if k in('קטגוריה','Category') and t[0]!=':': return ''
                if k=='en' and t[0]!=':': s.en=t.split(':',1)[1].strip(); return ''
                if k in('yi','ru','fr','es','he') and t[0]!=':': return ''
                if k in('טקסט','תבנית','קטגוריה','משתמש','מיוחד','קובץ','תמונה'): return s.inline(n.text) if n.text is not None else ''
            shown=s.inline(n.text) if n.text is not None else E(t.lstrip(':').replace('_',' '))
            if n.text is not None and not shown: shown=E(re.sub(r'\s*\([^)]*\)$','',t))
            if not s.quote: shown=ziya(shown)
            return s.link(t,shown)
        if isinstance(n,ExternalLink):
            u=str(n.url).strip(); q=s.inline(n.title) if n.title is not None else ''
            if '<a' in q: q=re.sub(r'</?a[^>]*>','',q)
            return s.out(u,q or E(re.sub(r'^www\.','',urllib.parse.urlsplit(u).netloc)))
        if isinstance(n,Heading): return f'\n\x04{n.level}\x04{s.inline(n.title)}\n'
        if isinstance(n,Template): return s.tpl(n)
        if isinstance(n,Tag):
            t=str(n.tag).strip().lower(); w=n.wiki_markup
            if w in('*','#',':',';'): return {'*':'\x03','#':'\x05',':':'\x06',';':'\x0e'}[w]
            if t in('b','i','strong','em'): 
                q=s.go(n.contents) if n.contents is not None else ''; k='b' if t in('b','strong') else 'em'
                return q if '\n' in q or not q.strip() else f'<{k}>{q}</{k}>'
            if t=='ref':
                nm=next((str(a.value).strip('"\' ') for a in n.attributes if str(a.name).strip() in('name','שם')),None); c=n.contents
                return s.note(c if c is not None and str(c).strip() else None,nm) if (c is not None and str(c).strip()) or nm else ''
            if t=='br': return '<br>'
            if t=='hr' or t in('references','nowiki') and (n.contents is None or not str(n.contents)): return ''
            if t=='nowiki': return s.text(str(n.contents))
            if t=='gallery':
                q=[]
                for l in str(n.contents).split('\n'):
                    l=re.sub(r'^\s*(?:קובץ|תמונה|File|Image):','',l).strip()
                    if l: a=l.split('|',1); c=s.inline(M.parse(a[1])) if len(a)>1 else ''; q.append(f'<figure><img data-f="{pic(a[0])}" alt="" loading="lazy">'+(f'<figcaption>{c}</figcaption>' if c else '')+'</figure>')
                return s.block('<div class="gal">'+''.join(q)+'</div>') if q else ''
            if t=='table':
                rows=[]
                for r in n.contents.nodes if n.contents is not None else []:
                    if isinstance(r,Tag) and str(r.tag)=='tr': rows.append('<tr>'+''.join(f'<{str(c.tag)}>{s.inline(c.contents)}</{str(c.tag)}>' for c in r.contents.nodes if isinstance(c,Tag) and str(c.tag) in('td','th'))+'</tr>')
                return s.block('<div class="tab"><table>'+''.join(rows)+'</table></div>') if rows else ''
            if t=='small': return f'<small>{s.go(n.contents)}</small>' if '\n' not in str(n.contents) else s.go(n.contents)
            if t in('blockquote','poem'): return s.block(f'<blockquote>{s.lines(s.go(n.contents))}</blockquote>')
            return s.go(n.contents) if n.contents is not None else ''
        return ''
    def lines(s,t):
        """headings, lists and paragraphs, line by line"""
        out=[]; stack=[]; para=[]
        def flush():
            if para:
                q=' '.join(para).strip(); q=re.sub(r'^(?:<br>\s*)+|(?:\s*<br>)+$','',q)
                if re.sub(r'<(?!img)[^>]*>|[\s.,•\u200e\u200f|]','',q): out.append(f'<p>{q}</p>')
                para.clear()
        def close(k):
            while len(stack)>k: out.append('</li></%s>'%stack.pop())
        for l in t.split('\n'):
            l=l.strip()
            m=re.match(r'^([\x03\x05\x06\x0e]+)\s*(.*)$',l)
            if m and re.sub(r'<[^>]*>|\s','',m[2]):
                flush(); mk=m[1]; q=re.sub(r'[\x03\x05\x06\x0e]','',m[2])
                if mk[-1]=='\x0e': close(0); out.append(f'<h4>{q}</h4>'); continue
                if set(mk)=={'\x06'}: close(0); out.append(f'<p class="in">{q}</p>'); continue
                d=len(mk.replace('\x06','')) or 1; kind='ol' if mk[-1]=='\x05' else 'ul'
                d=min(d,len(stack)+1); close(d)
                if len(stack)==d:
                    if stack[-1]!=kind: close(d-1); out.append(f'<{kind}><li>'); stack.append(kind)
                    else: out.append('</li><li>')
                else: out.append(f'<{kind}><li>'); stack.append(kind)
                out.append(q); continue
            l=re.sub(r'[\x03\x05\x06\x0e]','',l) if l[:1]!='\x04' and l[:1]!='\x07' else l
            if not l:
                flush()
                continue
            h=re.match(r'^\x04(\d)\x04(.*)$',l)
            if h: flush(); close(0); k=min(max(int(h[1]),2),4); out.append(f'<h{k}>{h[2]}</h{k}>'); continue
            b=re.match(r'^\x07(\d+)\x07$',l)
            if b: flush(); close(0); out.append(s.blocks[int(b[1])]); continue
            close(0); para.append(re.sub(r'[\x03-\x07\x0e]','',l))
        flush(); close(0)
        return '\n'.join(out)
def tidy(h):
    h=re.sub(r'[\x03-\x07\x0e]','',h)
    h=re.sub(r'\(\s*[,;]?\s*\)','',h)
    # headings with nothing under them
    P=re.split(r'(?=<h[2-4]>)',h); P=[p for p in P]
    for _ in range(3):
        out=[]
        for i,p in enumerate(P):
            m=re.match(r'<h([2-4])>(.*?)</h\1>\s*$',p,re.S)
            if m:
                nx=re.match(r'<h([2-4])>',P[i+1]) if i+1<len(P) else None
                if not nx or int(nx[1])<=int(m[1]): continue
            out.append(p)
        if len(out)==len(P): break
        P=out
    h=''.join(P)
    # pictures one after another: together
    h=re.sub(r'(?:<figure>(?:(?!</figure>).)*</figure>\s*){2,}',lambda m: '<div class="gal">'+m[0].strip()+'</div>\n' ,re.sub(r'<div class="gal">(.*?)</div>',r'\1',h,flags=re.S),flags=re.S)
    # (pictures ahead of the opening words: after them)
    m=re.match(r'((?:<figure>(?:(?!</figure>).)*</figure>\s*|<div class="gal">.*?</div>\s*)+)(<p>.*?</p>\s*)',h,re.S)
    if m: h=m[2]+m[1]+h[m.end():]
    h=re.sub(r'[ \t]+([,.;:])(?=[\s<]|$)',r'\1',h); h=re.sub(r'[ \t]{2,}',' ',h); h=re.sub(r'\n+','\n',h)
    return h.strip()
def one(t):
    unknown.clear()
    w=open(C+IDX[t]).read(); w=rebbe(w) if t==REBBE_ART else w; w=re.sub(r'<!--.*?-->|</?(?:includeonly|onlyinclude)>','',w,flags=re.S); w=re.sub(r'<noinclude>.*?</noinclude>','',w,flags=re.S)
    w=w.replace('{{!}}','–')
    c=Conv(t); body=c.lines(c.go(M.parse(w))); body=tidy(body)
    if any(c.notes): body+='\n<ol class="notes">'+''.join(f'<li id="n{i+1}"><a href="#r{i+1}">{i+1}</a>{tidy(n)}</li>' for i,n in enumerate(c.notes))+'</ol>'
    o={'h':body}
    if c.lead: o['i']=c.lead[0]; o['c']=c.lead[1]
    if c.en: o['e']=c.en
    return t,o,dict(unknown)
if __name__=='__main__':
    U=collections.Counter(); B=collections.defaultdict(dict); T=sorted(PEOPLE&set(IDX))
    with ProcessPoolExecutor(4) as ex:
        for t,o,u in ex.map(one,T,chunksize=40): B[fnv(t)][t]=o; U.update(u)
    d=W+'data/articles/'; os.makedirs(d,exist_ok=True)
    for f in os.listdir(d): os.remove(d+f)
    n=0
    for k in range(PACKS):
        z=json.dumps(B[k],ensure_ascii=False,separators=(',',':')).encode(); n+=len(gzip.compress(z)); open(f'{d}{k}.json','wb').write(z)
    print(len(T),'articles',round(n/1e6,1),'MB on the way'); print(U.most_common(80))
