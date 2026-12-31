# pairs5.py: a son's line that names his father-in-law, a son-in-law's line that names his father: the two are one.  writes w/pairs.auto2
import sys; av=sys.argv[1:]; sys.argv=['x']
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools')
from pairs import *
from pairs2 import giv_s,famw
import src
TX=src.TX
q=lambda t:re.sub('["׳״\']','',re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',t or ''))
def spell(w):
    """the ways a family name or a given name may be written"""
    return nz(w)
def says_of(t,who,cue):
    """the line t says: <cue> ... <given> ... <family> of the person `who`"""
    t=q(t); f=famw(who); g=giv_s(who)
    if not t or not f or not g: return None
    W_=[(m.group(0),m.start()) for m in re.finditer('[א-ת]+',t)]
    fz=nz(f); gz={nz(z) for z in g}|{nz(y) for z in g for y in NICK.get(z,z).split()}
    for m in re.finditer(cue,t):
        after=[(w,p) for w,p in W_ if m.end()<=p<m.end()+75]
        fam_=next((k for k,(w,p) in enumerate(after) if nz(w)==fz or nz(w.lstrip('ו'))==fz),None)
        if fam_ is None: continue
        given=[nz(w) for w,p in after[:fam_]]+[nz(y) for w,p in after[:fam_] for y in NICK.get(w,w).split()]
        if any(z in gz for z in given): return t[max(0,m.start()-20):m.end()+70]
    return None
SIL=r'(?<![א-ת])(?:ו?חתן|ו?חתנו|ו?חתנם|חתנא|חותנו|וחותנו|ממלא מקום חותנו|נשוי ל|נשא את|נשא|התחתן עם|אשתו|רעייתו|ורעייתו|זוגתו|בת|לבת)(?![א-ת])'
SON=r'(?<![א-ת])(?:בן|ב"ר|בר|בנו|בנם|בהר|בהרב|בן הר)(?![א-ת])'
def rule5(i,j):
    """i with his father, j with his father-in-law"""
    out=[]
    for w in P[j].get('s',[]):
        f=par(w,0)
        if f is None: continue
        for z in TX.get(i,[]):
            e=says_of(z[5],f,SIL)
            if e: out.append(('L5',e))
        # (i's own article)
        t=tx(i)
        if t:
            e=says_of(t[:6000],f,r'(?<![א-ת])(?:בת|בתו|חתן|חתנו|חותנו|לבת|בתם)(?![א-ת])')
            if e: out.append(('A5',e))
    f=par(i,0)
    if f is not None:
        for z in TX.get(j,[]):
            e=says_of(z[5],f,SON)
            if e: out.append(('L6',e))
        t=tx(j)
        if t:
            e=says_of(t[:1800],f,r'(?<![א-ת])(?:בן|בנו|לאביו|להוריו|אביו|לרב|לר|להרב|נולד)(?![א-ת])')
            if e: out.append(('A6',e))
    # (each told of with the town or the office: the same words in both lines)
    return out
if __name__=='__main__':
    auto=[]; fn=lambda q_:(P[q_]['n'][0] or '?') if q_ is not None and q_>=0 else '-'
    for sex in(False,True):
        for sc,n,i,j in pairs(sex):
            r=rule5(i,j)+rule5(j,i)
            if r: auto.append((i,j,r[0][0],r[0][1],sc,n))
    print(len(auto),collections.Counter(z[2] for z in auto))
    json.dump(auto,open(W+'pairs.auto2','w'),ensure_ascii=False)
    for i,j,r,z,sc,n in auto:
        print(r,sc,f"#{i}/#{j} {P[i]['n'][0]}{'/'+P[j]['n'][0] if P[i]['n'][0]!=P[j]['n'][0] else ''} f:{fn(par(i,0))}/{fn(par(j,0))} s:{','.join(fn(q_)+'<'+fn(par(q_,0)) for q_ in P[i].get('s',[]))}/{','.join(fn(q_)+'<'+fn(par(q_,0)) for q_ in P[j].get('s',[]))} ~{A.get(i,'?')}/{A.get(j,'?')} «{z[:95]}»")
