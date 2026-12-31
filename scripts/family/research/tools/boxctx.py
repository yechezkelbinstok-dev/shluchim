# for the box people who aren't on the tree: how the Hebrew article names them
import sys,re,ast; sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from art import get
from f import P
w=sys.argv[1]; a,b=map(int,sys.argv[2].split(':')); L=[ast.literal_eval(l) for l in open(f'w/box/{w}.mis') if l[0]=='(']
L=[z for z in L if len(z)<5]; print(len(L))
R={'father':r'נולד|נולדה|בן ר|בנו של|אביו|להוריו','mother':r'נולד|נולדה|להוריו|אמו|לאביו|אביו','spouse':r'נישא|נשא|התחתן|אשתו|רעיית|זוגתו|חתנו של|חתן'}[w]
for z in L[a:b]:
    s=get(P[z[0]]['a']) or ''; o=[]
    for m in re.finditer(R,s):
        t=re.sub(r'\s+',' ',s[max(0,m.start()-10):m.end()+(120 if w!='father' else 95)])
        if not o or m.start()>last+90: o.append(t); last=m.start()
        if len(o)>=(2 if w!='spouse' else 2): break
    print(f"#{z[0]} {z[1]} | {P[z[0]]['n'][1]} | {z[2]} | {z[3]} || "+' … '.join(o))
