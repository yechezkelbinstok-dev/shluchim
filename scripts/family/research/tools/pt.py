# pt.py FILE FROM TO: lines of a pdftotext file without the direction marks and empty lines
import sys,re
t=open(sys.argv[1],encoding='utf8',errors='ignore').read().split('\n'); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,l in enumerate(t[a:b],a):
    l=re.sub('[\u200e\u200f\u202a-\u202e]','',l); l=re.sub(r'\s+',' ',l).strip()
    if l: print(i,l[:260])
