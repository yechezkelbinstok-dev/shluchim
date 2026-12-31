# every Hebrew word of a name against its English one: the pairs that don't sound alike
import json,re,sys,collections,difflib
sys.path.insert(0,'tools')
from f import P
HM={'א':'','ב':'B','ג':'K','ד':'D','ה':'','ו':'B','ז':'S','ח':'K','ט':'D','י':'','כ':'K','ך':'K','ל':'L','מ':'M','ם':'M','נ':'N','ן':'N','ס':'S','ע':'','פ':'B','ף':'B','צ':'S','ץ':'S','ק':'K','ר':'R','ש':'S','ת':'D'}
def hk(w):
    w=re.sub("[\"'׳״]",'',w); w=re.sub('ו(?!ו)','',w.replace('וו','V')) ; w=w.replace('V','ב')
    return re.sub(r'(.)\1',r'\1',''.join(HM.get(c,'') for c in w))
def ek(w):
    w=w.lower(); w=re.sub('[^a-z]','',w)
    for a,b in(('tch','S'),('sch','S'),('tsh','S'),('tz','S'),('ts','S'),('sh','S'),('ch','K'),('ck','K'),('ph','B'),('th','D'),('x','KS'),('zh','S'),('dt','D'),('gh','K')): w=w.replace(a,b)
    m={'b':'B','c':'K','d':'D','f':'B','g':'K','h':'','j':'','k':'K','l':'L','m':'M','n':'N','p':'B','q':'K','r':'R','s':'S','t':'D','v':'B','w':'B','z':'S'}
    return re.sub(r'(.)\1',r'\1',''.join(m.get(c,c if c.isupper() else '') for c in w))
def alt(a,b):   # (loose: ת = s, ו = v or not)
    if a==b: return 1.
    r=difflib.SequenceMatcher(None,a,b).ratio(); r2=difflib.SequenceMatcher(None,a.replace('D','S'),b.replace('D','S')).ratio(); r3=difflib.SequenceMatcher(None,a.replace('B',''),b.replace('B','')).ratio()
    return max(r,r2,r3 if len(a)>2 else 0)
if __name__=='__main__':
    C=collections.Counter(); ex=collections.defaultdict(list); L=collections.Counter()
    for i,x in enumerate(P):
        for e,h in ([x['n']]+([x['m']] if x.get('m') else [])):
            if not e or not h: continue
            E=e.replace('-',' ').split(); W=h.replace('-',' ').replace('־',' ').split()
            if len(E)!=len(W): L[(e,h)]+=1; ex[(e,h)].append(i); continue
            for a,b in zip(E,W): C[(a,b)]+=1; ex[(a,b)].append(i)
    bad=[]
    for (a,b),n in C.items():
        k,l=hk(b),ek(a); r=alt(k,l)
        if r<.67: bad.append((round(r,2),b,a,n,ex[(a,b)][:4]))
    bad.sort(key=lambda z:(-z[3],z[0]))
    json.dump(bad,open('w/words.json','w'),ensure_ascii=False)
    print(len(C),'pairs',len(bad),'far,',len(L),'names of another length')
    json.dump([[a,b,ex[(a,b)][:3]] for a,b in L],open('w/words_len.json','w'),ensure_ascii=False)
