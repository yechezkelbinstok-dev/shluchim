# kw.py TITLE-REGEX WORD-REGEX [width] [n]: the words in the Hebrew articles whose title matches
import re,sys
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from T import A
w=int(sys.argv[3]) if len(sys.argv)>3 else 160; n=int(sys.argv[4]) if len(sys.argv)>4 else 4
for a in A:
    if re.search(sys.argv[1],a):
        t=re.sub(r'\s+',' ',A[a]); 
        for m in list(re.finditer(sys.argv[2],t))[:n]: print(f'[{a}] …',t[max(0,m.start()-w):m.end()+w])
