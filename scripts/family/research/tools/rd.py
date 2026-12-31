# rd.py KEY [from] [len]: the text of a teshura, tidied, characters from..; rd.py KEY -g REGEX [w]: where
import re,sys,os
S='/tmp/claude-0/s/483723518809/scratchpad/'
def txt(k):
    p=S+'txt/'+k+'.txt'
    if not os.path.exists(p): p=S+k if os.path.exists(S+k) else S+'col/'+k+'.txt'
    t=open(p,errors='replace').read(); t=re.sub(r'[\u200e\u200f\u202a-\u202e\u2066-\u2069\ufeff]','',t); t=re.sub(r'[ \t\xa0]+',' ',t); return re.sub(r'\n\s*\n+','\n',t)
if __name__=='__main__':
    k=sys.argv[1]; t=txt(k)
    if len(sys.argv)>2 and sys.argv[2]=='-g':
        w=int(sys.argv[4]) if len(sys.argv)>4 else 120; n=0
        for m in re.finditer(sys.argv[3],t):
            print(m.start(),t[max(0,m.start()-w):m.end()+w].replace('\n',' ')); print('--'); n+=1
            if n>60: break
    else:
        a=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 21000
        print(f'[{len(t)}]'); print(t[a:a+n])
