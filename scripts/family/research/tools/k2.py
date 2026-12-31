# k2.py "TITLE|WORDS" ... : short context of words in Hebrew articles whose title starts with TITLE
import sys,re,os
sys.path.insert(0,os.path.dirname(__file__))
from T import A
W=int(os.environ.get('W','130'))
def cl(s):
    s=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|\{\{הערה.*?\}\}','',s,flags=re.S)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s); return re.sub(r"'''|\s+",' ',s)
for q in sys.argv[1:]:
    t,w=q.split('|',1); w=w.replace(';','|')
    hits=[k for k in A if re.match(t,k)]
    print('##',q)
    for k in hits[:4]:
        s=cl(A[k]); last=-999;n=0
        for m in re.finditer(w,s):
            if m.start()-last<W: continue
            last=m.start(); n+=1
            print('  [%s] …%s…'%(k,s[max(0,m.start()-W):m.end()+W].strip()))
            if n>=3: break
