# a.py N REGEX [width] [n]: what the article of person N (number of fam0) says around the words
import sys,re,json; sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from art import get
P=json.load(open('/tmp/claude-0/s/483723518809/scratchpad/w/fam0.json'))['p']
def a(n,rx='.',w=200,k=3):
    t=P[n].get('a'); s=get(t) if t else None
    if not s: print(f'#{n} no article',P[n]['n'],t); return
    s=re.sub(r'\s+',' ',s); q=0; last=-1
    for m in re.finditer(rx,s):
        if m.start()<last: continue
        print(f'#{n} [{t}] …{s[max(0,m.start()-w):m.end()+w]}…'); q+=1; last=m.end()+w
        if q>=k: break
    if not q: print(f'#{n} [{t}] nothing for',rx)
if __name__=='__main__':
    i=1
    while i<len(sys.argv):
        n=int(sys.argv[i].lstrip('#')); rx=sys.argv[i+1]; w=int(sys.argv[i+2]); k=int(sys.argv[i+3]); a(n,rx,w,k); i+=4
