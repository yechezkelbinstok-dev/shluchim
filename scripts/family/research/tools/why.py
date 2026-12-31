# why.py i/j [i/j ...]: both people with the lines the articles have of them, their husband/wife and their children
import sys,json
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
import src
from f import P,ch,H,yr
TX=src.TX
def ln(n,k=2,w=150):
    return ' // '.join(f"{f[0]}·{f[1]}·{(f[5] or '')[:w]}" for f in TX.get(n,[])[:k])
def one(i):
    x=P[i]; print(f"  #{i} {x['n'][0]} [{x['n'][1]}]{yr(x)} {'art:'+x['a'] if x.get('a') else ''} {'@'+' '.join(H.get(str(c[0]),['?'])[0]+' ('+str(c[1])+')' for c in x['c']) if x.get('c') else ''}  {ln(i,3)}")
    for q,t in zip(x.get('p',[-1,-1]),('f','m')):
        if q>=0: print(f"      {t} #{q} {P[q]['n'][0]}{yr(P[q])}{'*' if P[q].get('a') else ''}")
    for q in x.get('s',[]):
        f=P[q].get('p',[-1,-1])[0]; print(f"      s #{q} {P[q]['n'][0]} [{P[q]['n'][1]}]{' née '+P[q]['m'][0] if P[q].get('m') else ''}{yr(P[q])} < {('#'+str(f)+' '+(P[f]['n'][0] or '?')+('*' if P[f].get('a') else '')) if f>=0 else '-'}  {ln(q,2)}")
    for q in ch[i][:5]: print(f"      k #{q} {P[q]['n'][0]}{yr(P[q])}{'*' if P[q].get('a') else ''} {'@'+str(P[q]['c'][0][1]) if P[q].get('c') else ''} {ln(q,1,90)}")
for a in sys.argv[1:]:
    print('==',a)
    for i in a.split('/'): one(int(i.lstrip('#')))
