# names compared: the given ones (Mushky is Chaya Mushka), the family's (Schtroks, Shtrox); used by lchaim.py and keep2.py
import re,difflib
from told import nick as k1
DROP={'halevi','hacohen','hakohen',''}
def gk(s): return frozenset(z for z in(k1(w) for w in re.split(r'[\s\-]+',s) if w.lower() not in DROP and len(re.sub('[^A-Za-z]','',w))>1) if z)
vow=lambda w:re.sub(r'(.)\1+',r'\1',re.sub(r"[^a-z]",'',w.lower()))
def sk(w):
    w=re.sub(r"[^a-z]",'',w.lower()); w=re.sub('sch|sh|sz|cz','s',w.replace('tch','c').replace('tsch','c')); w=re.sub('tz|ts|z','z',w).replace('ch','h').replace('kh','h').replace('ph','f').replace('ck','k').replace('w','v').replace('c','k').replace('dt','t').replace('q','k')
    return re.sub(r'(.)\1+',r'\1',re.sub('(?!^)[aeiouyh]','',re.sub('^[aeiouy]+','a',w)))
def sur(a,b):
    a,b=a.split('-')[-1].strip(),b.split('-')[-1].strip()
    return bool(a and b) and (vow(a)==vow(b) or sk(a)==sk(b) and difflib.SequenceMatcher(None,vow(a),vow(b)).ratio()>=.6)
ok=lambda a,b:bool(a) and bool(b) and (a<=b or b<=a)
