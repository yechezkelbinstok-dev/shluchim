# flat text of a teshura: fl.py KEY from len
import re,sys
t=open('txt/%s.txt'%sys.argv[1],errors='replace').read()
t=re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069]','',t); t=re.sub(r'\s+',' ',t); t=re.sub(r' ([,.;:])',r'\1 ',t); t=re.sub(r'  +',' ',t)
a=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 14000
print('[%d of %d]'%(a,len(t))); print(t[a:a+n])
