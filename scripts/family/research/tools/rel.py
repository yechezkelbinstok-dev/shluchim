import re,sys
S='/tmp/claude-0/s/483723518809/scratchpad/txt/'
EN=re.compile(r"(?i)\b(born|married|marry|marriage|wedding of|son[- ]in[- ]law|father[- ]in[- ]law|brother[- ]in[- ]law|daughters?|sons?|children|siblings?|brothers?|sisters?|grandson|granddaughter|grandfather|grandmother|great[- ]grand\w+|parents|wife|husband|uncle|nephew|descend\w+|n[ée]e|passed away|zeide|bubby|yahrtzeit)\b")
HE=re.compile(r"(?<![א-ת])(?:ו|ש|ל|ה|מ|ב|כ)?(?:נולד[הו]?|נישא[הו]?|נשא|חתנו|חתנם|חתן|חותנו|חמיו|בנו|בתו|בנם|בתם|אחיו|אחותו|גיסו|אשתו|רעייתו|זוגתו|הוריו|אביו|אמו|אימו|סבו|סבתו|סבא|סב|זקנ[ויה]|נכדו|נינו|ילדיו|ילדיהם|צאצאי\w*|אשת|בן ר'|בת ר'|ב\"ר|משפחת|נפטר[ה]?|לבית|דודו)(?![א-ת])")
CAPS=re.compile(r"[A-Z][a-z]+ [A-Z][a-z]+|(?:R'|Reb|Rabbi|Rebbetzin|Mrs\.) [A-Z]")
def load(k):
    t=open(S+k+'.txt',errors='replace').read(); t=re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069]','',t); return [re.sub(r'\s+',' ',l).strip() for l in t.split('\n') if l.strip()]
def run(k,ctx=1,a=0,b=10**9,heb=0):
    L=load(k)[a:b]; keep=set()
    for i,l in enumerate(L):
        if heb and HE.search(l) or not heb and EN.search(l) and CAPS.search(' '.join(L[max(0,i-1):i+2])):
            keep|=set(range(max(0,i-(ctx if not heb else 0)),min(len(L),i+1)))
    out=[];last=-2
    for i in sorted(keep):
        if i!=last+1: out.append(f'[{i+a}]')
        out.append(L[i]); last=i
    print('#####',k,len(L)); print(' '.join(out))
if __name__=='__main__':
    heb='-h' in sys.argv; A=[x for x in sys.argv[1:] if x!='-h']
    for x in A:
        k,*r=x.split(':'); run(k,1,*(int(z) for z in r),heb=heb)
