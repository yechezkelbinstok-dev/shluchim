# front.py [-nN] [-wW] KEY...|A:B : the couple, the parents and the grandparents of each teshura (first pages), in short windows
import re,sys,json
S='/tmp/claude-0/s/483723518809/scratchpad/'
ix=[json.loads(l) for l in open(S+'index.jsonl')]
K=re.compile(r"(?:זקני|סבו|סבא|סבתא|סבתו|סב) (?:רבא )?(?:של )?(?:ה?חתן|ה?כלה)|(?:ה?חתן|ה?כלה) (?:ה?תמים|הת'|הרה\"ת|מרת|מ'|המהוללה|תחי|שי')|הורי ה(?:חתן|כלה)|נישואי (?:צאצאי|בנ|בת|ה|ש|של)|עב\"ג|עם בחירת|ב\"ג|לבית|שם משפח|צאצאינו|אבי ה(?:חתן|כלה)|אבות ה(?:חתן|כלה)|בר[ -]מצוה של|לרגל|בר מצוה|יום הולדת|wedding of|marriage of|[Gg]rand(?:father|parents|mother)s? of the|[Cc]hoss?on|[Kk]all?ah|Bar Mitzvah of|\b[Gg]randparents\b")
a=[x for x in sys.argv[1:] if x[0]!='-']; N=int(next((x[2:] for x in sys.argv if x.startswith('-n')),900)); W=int(next((x[2:] for x in sys.argv if x.startswith('-w')),110))
keys=[]
for x in a:
    if ':' in x:
        import os
        ent=set(re.findall(r'== (\w{10}) ',' '.join(open(S+'w/t/'+f).read() for f in os.listdir(S+'w/t') if f.endswith('.txt'))))
        left=sorted([z for z in ix if z.get('ok') and z['k'] not in ent],key=lambda z:-z['n']); i,j=x.split(':'); keys+=[z['k'] for z in left[int(i or 0):int(j or len(left))]]
    else: keys.append(x)
seen={}
for k in keys:
    t=open(S+f'txt/{k}.txt',errors='replace').read(); t=re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069]','',t); t=re.sub(r'\s+',' ',t); z=next((z for z in ix if z['k']==k),{})
    h=hash(t[2000:6000])
    if h in seen: print(f'##### {k} = {seen[h]}'); continue
    seen[h]=k
    head=t[:14000]+' … '+t[-5000:]; out=[]; last=-1; n=0
    for m in K.finditer(head):
        if m.start()<last: continue
        a_=max(0,m.start()-W); b_=min(len(head),m.end()+W*2); s=head[max(a_,last if last>0 else 0):b_]; out.append(s); last=b_; n+=len(s)
        if n>N: break
    print(f"##### {k} {len(t)} {z.get('u','').split('/')[2] if '//' in z.get('u','') else ''} [{(z.get('a') or [''])[0]}]"); print(t[:160].strip(),'¦',' … '.join(out))
