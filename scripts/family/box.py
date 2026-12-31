# the boxes and family lists of both Chabadpedias, for everyone on the tree with an article: work/family/box.json
# {Hebrew title: {en: English title, e: {field: text}, h: {field: text}, el: [[depth, line]], hl: [[depth, line]], s: short description}}
import csv,json,re,os,sys,collections
FAM=os.environ.get('FAM','/home/user/shluchim/work/family'); CB='/home/user/chabadpedia/en/'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'parse.py')).read().split('def name(')[0])
rd=lambda f:csv.DictReader(open(CB+f,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE)
EP={r['title']:r['path'] for r in rd('index.tsv')}; H2E={nq(r['hebrew']).replace('_',' ').strip():r['english'] for r in rd('hebrew.tsv')}
def box(t):
    # the fields of the first {{Infobox / {{אישיות ...}} at the top, nested templates and links kept whole
    m=re.search(r'\{\{\s*(?:Infobox|תבנית:|אישיות|אדמו|חסיד|רב|שליח|דמות|משפיע|איש|מידע)[^\n|}]*',t)
    if not m or m.start()>2500: return {}
    i=m.end(); d=1; b=0; parts=[]; cur=''
    while i<len(t) and d:
        c=t[i:i+2]
        if c=='{{': d+=1; cur+=c; i+=2; continue
        if c=='}}': d-=1; cur+=c if d else ''; i+=2; continue
        if c=='[[': b+=1; cur+=c; i+=2; continue
        if c==']]': b-=1; cur+=c; i+=2; continue
        if t[i]=='|' and d==1 and b<=0: parts.append(cur); cur=''
        else: cur+=t[i]
        i+=1
    parts.append(cur); o={}
    for p in parts:
        if '=' in p:
            k,v=p.split('=',1); v=v.strip()
            if v: o[k.strip().lower() if re.match('[ -~]+$',k.strip()) else k.strip()]=v
    return o
def flist(t,sec):
    out=[]
    for m in sec.finditer(t):
        l=len(m.group(1)); e=re.search(r'^={2,%d}[^=]'%max(2,l),t[m.end():],re.M)
        for x in t[m.end():m.end()+(e.start() if e else 99999)].split('\n'):
            x=x.strip()
            if x.startswith('*'): out.append([len(re.match(r'\*+',x)[0]),re.sub(r'^[*#:\s]+','',x)[:600]])
            elif x and x[0] in "=;'": out.append([0,x[:120]])
    return out
SEC=re.compile(r'^(=+)\s*([^=\n]*(?:משפח|צאצא|ילדיו|בני ביתו|קרובי)[^=\n]*?)\s*=+\s*$',re.M)
ESEC=re.compile(r'^(=+)\s*([^=\n]*(?:[Ff]amily|[Cc]hildren|[Dd]escendants|[Oo]ffspring|[Ss]ons)[^=\n]*?)\s*=+\s*$',re.M)
if __name__=='__main__':
    P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']; out={}
    for a in sorted({p['a'] for p in P if p.get('a')}|{f[0] for f in json.load(open(FAM+'/facts.json'))['facts'] if f[0][0]!='#'}):
        r=res(a); h=nq(open(idx[r]).read()) if r else ''; e=H2E.get(nq(a)); et=nq(open(CB+EP[e],encoding='utf8').read()) if e in EP else ''
        s=re.search(r'\{\{Short description\|([^}]*)\}\}',et)
        out[a]={'en':e if et else None,'e':box(et),'h':box(h),'s':s[1].strip() if s else '','el':flist(re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->','',et,flags=re.S),ESEC),'hl':flist(strip_t(h),SEC)}
    json.dump(out,open(FAM+'/box.json','w'),ensure_ascii=False)
    n=len(out); print(n,'english',sum(bool(v['en']) for v in out.values()),'box en',sum(bool(v['e']) for v in out.values()),'box he',sum(bool(v['h']) for v in out.values()))
    for k in 'eh': print(collections.Counter(z for v in out.values() for z in v[k]).most_common(45))
    same=[a for a,v in out.items() if v['hl'] and len(v['hl'])==len(v['el'])]; print('lists',sum(bool(v['hl']) for v in out.values()),'en',sum(bool(v['el']) for v in out.values()),'same length',len(same))
    print('lines',sum(len(v['hl']) for v in out.values()),sum(len(v['el']) for v in out.values()),sum(len(out[a]['hl']) for a in same))
