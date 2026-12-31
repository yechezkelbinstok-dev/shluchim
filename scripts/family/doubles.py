# Couples who may stand on the tree twice: his family name and her maiden name sound the same, and his names or hers agree. Read by check.py;
# by itself it prints them all. Those looked at and found to be two couples: LOOKED (his name and hers, both times).
import json,re,collections,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../')
def key(s):
    s=re.sub(r'[^a-z]','',(s or '').lower())
    for a,b in(('tsch','c'),('tch','c'),('sch','s'),('sh','s'),('ch','h'),('kh','h'),('tz','z'),('ts','z'),('cz','c'),('ph','f'),('ck','k'),('ow','ov'),('w','v'),('y','i'),('ie','i'),('ei','i'),('ey','i'),('ou','u'),('q','k'),('x','ks')): s=s.replace(a,b)
    s=re.sub(r'(.)\1',r'\1',s); return s[:1]+re.sub(r'[aeiouh]','',s[1:]).replace('c','k')
ALT=[set(z.split()) for z in """shalom sholom sholem ber dovber berel beryl berl dov|menachem menahem mendel mendy mendi mendl|yosef yitzchok yossi yitzchak itzik yitzik yitzy joseph yossef yitschok|shneur schneur shneor chneor zalman zalmy zalmi zalmen shnear shnai|yehuda leib leibel leiby yudi yudel label levi|chaya haya mushka mushky mushkie mushki mouchka moussia musia mussie mussi musie chaia|shterna sterna sterni shterni sara sarah soro surah sorah|avrohom avraham avremel avi avremi avromi abraham|yisroel israel yisrael srolik sruli yisrolik|shmuel shmuly shmuli samuel shmulik shmulie|moshe moishe moshi moishy|yaakov yankel yankee yanky yacov jacob yankie|eliyahu eli elya|chana hani chanie hannah chani channa hana hanna|rivka rivky rivkah rivkie|devorah dvora leah lea deborah devora devoiry dassi|yechezkel chezky hezki|esther esty ettie eti estee|rochel rachel ruchie|nechama dina dini dinie|mordechai motti mottel moti|yehoshua shuki shua shuie|zev zeev wolf velvel volf|tzvi hirsh hirshel hershel heshy zvi hersh|chaim haim|aharon aaron ahron aron arele|dovid david dovi|baruch boruch|shlomo shlomie shloime shlomy|refael rephoel rafi refoel raphael|bracha brocha|batsheva bassheva bat-sheva basheva|miriam miri|tzipora tzippy tzipi feigel feige|chava eva chavi|michoel michael|shimon simon|binyomin benjamin benny binyamin beni|nosson nussi nathan natan|yonah yona|asher usher osher|pinchas pinny pinchos|yekusiel kushi|gittel gitty gita|fruma frumie|shaina sheina shaindel shaindy|golda goldie|malka malky|perel perl|zelda zeldy""".split('|')]
def G(n): return re.sub(r"[^a-z\- ]",'',n.lower()).replace('-',' ').split()
def ag(a,b):
    A,B=set(a),set(b)
    if A&B or any(A&e and B&e for e in ALT): return 2
    return int(any(key(x) and key(x)==key(y) and x[:1]==y[:1] for x in A for y in B))
def find(P):
    cut=lambda i:(P[i]['n'][0].split(),P[i].get('k',[1,1])[0]); giv=lambda i:(lambda w,k:G(' '.join(w[:-k] if k else w)))(*cut(i)); fam=lambda i:(lambda w,k:' '.join(w[-k:]) if k else '')(*cut(i))
    W=collections.defaultdict(list); o=[]
    for i,x in enumerate(P):
        if x.get('x') or not x['n'][0]: continue
        for w in x.get('s') or []:
            m=P[w].get('m')
            if m and m[0]: W[key(fam(i)),key(m[0])].append((i,w))
    for L in W.values():
        for a,(i,u) in enumerate(L):
            for j,v in L[a+1:]:
                if i==j or u==v: continue
                q=ag(giv(i),giv(j)); r=ag(giv(u),giv(v)) if P[u]['n'][0] and P[v]['n'][0] else 1
                if q and r or r>1 and not(P[i].get('p') and P[j].get('p')): o.append((q,r,i,u,j,v))
    return o
def show(P,i,w):
    f=lambda z:next((P[q]['n'][0] for q in (P[z].get('p') or [])[:1] if q>=0),'-')
    return f"{P[i]['n'][0]} <{f(i)} + {P[w]['n'][0]} née {P[w]['m'][0]} <{f(w)}"
LOOKED={tuple(l.split(' | ')) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'doubles.txt'),encoding='utf8').read().split('\n') if l and l[0]!='#'}
def new(P): return [(q,r,show(P,i,u),show(P,j,v),i,j) for q,r,i,u,j,v in find(P) if tuple(sorted((show(P,i,u),show(P,j,v)))) not in LOOKED]
if __name__=='__main__':
    P=json.load(open(R+'web/data/family.json'))['p']; N=new(P)
    for q,r,a,b,i,j in N: print(q,r,f'#{i}',a,' == ',f'#{j}',b)
    print(len(N),'to look at;',len(LOOKED),'looked at before, two couples')
