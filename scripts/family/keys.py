# one name in Hebrew and in English letters: the consonants they may stand for (Dovid/דוד, Basya/בתיה, Junik/יוניק, Reichik/רייטשיק)
import re,itertools
from functools import lru_cache
nq=lambda s:s.replace('״','"').replace('׳',"'").replace('’',"'").replace('‘',"'")
EM=[('tsch','S'),('tch','S'),('sch','S'),('tz','S'),('ts','S'),('sh','S'),('zh','S'),('ck','k'),('kh','k'),('ch','kS'),('ph','p'),('th','t'),('qu','kb'),('dg','g')]
E1={'b':['b'],'c':['k','S'],'d':['t'],'f':['p'],'g':['g'],'h':['.'],'j':['g','.'],'k':['k'],'l':['l'],'m':['m'],'n':['n'],'p':['p'],'q':['k'],'r':['r'],'s':['S'],'t':['t'],'v':['b'],'w':['b','.'],'x':['kS'],'z':['S'],'y':['.']}
@lru_cache(None)
def ek(w):
    w=re.sub(r"[^a-z]",'',nq(w).lower().replace('é','e').replace('ö','o').replace('ü','u').replace('á','a').replace('ł','l')); out=[]; i=0
    while i<len(w):
        for a,b in EM:
            if w.startswith(a,i): out.append(['k','S'] if a=='ch' else ['kb'] if a=='qu' else [b]); i+=len(a); break
        else: out.append(E1.get(w[i],['.'])); i+=1
    if sum(len(o)>1 for o in out)>5: out=[o[:1] for o in out]
    return frozenset(z for z in (re.sub(r'\.','',re.sub(r'(.)\1+',r'\1',''.join(p))) for p in itertools.product(*out)))
H1={'ב':['b'],'ג':['g'],'ד':['t'],'ה':['.'],'ו':['.','b'],'ז':['S'],'ח':['k'],'ט':['t'],'י':['.'],'כ':['k'],'ך':['k'],'ל':['l'],'מ':['m'],'ם':['m'],'נ':['n'],'ן':['n'],'ס':['S'],'ע':['.'],'פ':['p'],'ף':['p'],'צ':['S'],'ץ':['S'],'ק':['k'],'ר':['r'],'ש':['S'],'ת':['t','S'],'א':['.']}
HM=[('דזש','g'),("ג'",'g'),('טש','S'),("צ'",'S'),("ץ'",'S'),("ז'",'S'),('טס','S'),('טז','S'),('וו','b')]
@lru_cache(None)
def hk(w):
    w=re.sub(r"[^א-ת']",'',nq(w)); out=[]; i=0
    while i<len(w):
        for a,b in HM:
            if w.startswith(a,i): out.append([b] if a!='וו' or i==0 else ['b','.']); i+=len(a); break
        else:
            if w[i]!="'": out.append(['b'] if w[i]=='ו' and i==0 else H1.get(w[i],['.']))
            i+=1
    if sum(len(o)>1 for o in out)>6: out=[o[:1] for o in out]
    # (two of one letter with no vowel written between them: Chanan/חנן, or one doubled)
    return frozenset(z for p in itertools.product(*out) for z in (re.sub(r'\.','',re.sub(r'(.)\1+',r'\1',''.join(p))),re.sub(r'\.','',''.join(p))))
alike=lambda e,h:bool(ek(e)&hk(h))
ee=lambda a,b:bool(ek(a)&ek(b))
if __name__=='__main__':
    for e,h in 'Dovid דוד|Levi לוי|Junik יוניק|Reichik רייטשיק|Basya בתיה|Rus רות|Yehudis יהודית|Axelrod אקסלרוד|Chava חווה|Varda ורדה|Yehuda יהודה|Toiba טויבא|Tzirel צירל|Yaakov יעקב|Avrohom אברהם|Mochkin מוצ\'קין|Zelig זעליג|Wolf וואלף|Yecheskel יחזקאל|Greenwald גרינוואלד|Chaya חיה|Teichtel טייכטל|Shaul שאול'.replace("\\'","'").split('|') and [z.split(' ') for z in 'Dovid דוד|Levi לוי|Junik יוניק|Reichik רייטשיק|Basya בתיה|Rus רות|Yehudis יהודית|Axelrod אקסלרוד|Chava חווה|Varda ורדה|Yehuda יהודה|Toiba טויבא|Yaakov יעקב|Wolf וואלף|Greenwald גרינוואלד|Shaul שאול'.split('|')]: print(e,h,alike(e,h),sorted(ek(e)),sorted(hk(h)))
    print('should be False:',alike('Odessa','אשת'),alike('Yehuda','אשת'),alike('Eida','דוד'),alike('Daba','שב'),alike('Toiba','טוביה'))
