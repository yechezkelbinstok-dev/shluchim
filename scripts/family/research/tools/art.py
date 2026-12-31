# art.py "title" [regex|from] [width] : an article of Chabadpedia as plain text; with a regex only the text around it, with -f only its family parts
import sys,re,pickle
T=pickle.load(open('/tmp/claude-0/s/483723518809/scratchpad/w/chp.pkl','rb')); a=[z for z in sys.argv[1:] if z not in('-f','-a')]
def plain(s):
    s=re.sub(r'<ref[^>/]*/>','',s); s=re.sub(r'<ref.*?</ref>','',s,flags=re.S); s=re.sub(r'\{\{(הערה|מקור)[^{}]*\}\}','',s); s=re.sub(r'\[\[(קובץ|תמונה|קטגוריה|File)[^\[\]]*(\[\[[^\]]*\]\][^\[\]]*)*\]\]','',s)
    s=re.sub(r'\[\[([^\]|]*\|)?([^\]]*)\]\]',r'\2',s); s=re.sub(r"'''?",'',s); return re.sub(r'[ \t]+',' ',s)
def get(t):
    for k in T:
        if k.endswith('/'+t+'.wiki'): return plain(T[k])
if __name__=='__main__':
    s=get(a[0])
    if s is None: print('none; near:',[k.split('/')[-1][:-5] for k in T if a[0] in k][:20]); sys.exit()
    if '-f' in sys.argv:
        L=s.split('\n'); on=0
        for i,l in enumerate(L):
            if re.match(r'=+',l): on=bool(re.search('משפח|צאצא|ילד|בני|אחי|הורי|נישוא|קרוב',l))
            if on or re.search(r'נולד|נפטר|נישא|התחתן|חתנ|בתו|בנו|אביו|אמו|אחי|אשתו|רעיית|זוגתו|נכד|גיס',l): print(l.strip()[:700])
    elif len(a)>1 and not a[1].isdigit():
        w=int(a[2]) if len(a)>2 else 300
        for m in list(re.finditer(a[1],s))[:8]: print('…',re.sub(r'\s+',' ',s[max(0,m.start()-w):m.end()+w]),'\n')
    else: f=int(a[1]) if len(a)>1 else 0; n=int(a[2]) if len(a)>2 else 5000; print(f'[{len(s)}]',s[f:f+n])
