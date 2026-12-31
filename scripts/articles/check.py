# Every article: no wiki code left in it, every tag closed, no empty article.
import json,re,glob,os,collections
from html.parser import HTMLParser
D=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/web/data/articles/'
V={'img','br'}; bad=collections.defaultdict(list); n=0
class P(HTMLParser):
    def __init__(s): super().__init__(); s.k=[]; s.e=None
    def handle_starttag(s,t,a):
        if t not in V: s.k.append(t)
    def handle_endtag(s,t):
        if t in V: return
        if not s.k or s.k[-1]!=t: s.e=s.e or (t,s.k[-3:],s.getpos())
        else: s.k.pop()
for f in glob.glob(D+'*.json'):
    for t,a in json.load(open(f)).items():
        n+=1; h=a['h']; x=re.sub(r'<[^>]*>',' ',h)
        for k,r in (('{{',r'\{\{|\}\}'),('[[',r'\[\[|\]\]'),("'''",r"'''"),('table',r'\{\||\|\}'),('file',r'ממוזער|\d+px|קובץ:'),('tag',r'&lt;/?[a-z]+'),('noinclude','include'),('ctrl',r'[\x00-\x08\x0e-\x1f]'),('pipe',r'\|'),('Rebbe',r'''(?:אדמו"ר|הרבי)[^".]{0,14} שליט"א''')):
            m=re.search(r,x)
            if m: bad[k].append((t,re.sub(r'\s+',' ',x[max(0,m.start()-50):m.end()+60])))
        p=P(); p.feed(h); p.close()
        if p.e or p.k: bad['tags'].append((t,p.e,p.k))
        if len(re.sub(r'\s','',x))<60: bad['short'].append((t,x[:80]))
print(n,{k:len(v) for k,v in bad.items()})
for k,v in bad.items():
    print('##',k)
    for z in v[:7]: print('  ',z)
