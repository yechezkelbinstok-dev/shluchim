# front2.py A:B : only the couple's line and who their grandparents are, whole text
import re,sys,json,os
S='/tmp/claude-0/s/483723518809/scratchpad/'; ix=[json.loads(l) for l in open(S+'index.jsonl')]
C=re.compile(r"(?:נישואי|נשואי|חתונת|חתונה|נישואין|הנישואין|הנשואין|בר[ -־]?מצוה|בר[ -־]?המצוה|wedding|Wedding|WEDDING|marriage|Bar Mitzvah)")
G=re.compile(r"(?<![א-ת])(?:סבו|סבא|סבם|סבתו|סבתא|סב|זקנו|זקינו|זקנם|זקני|זקנת|סבי|אבי|אביו|אביה|אבותי?|הורי|דודו?|נין|נכד|נכדת|נינת)[- ](?:רבא |זקנו |אביו |אמו |של )*(?:ה)?(?:חתן|כלה)(?![א-ת])|(?<![א-ת])ה?(?:חתן|כלה)(?![א-ת])[^.]{0,60}(?:נכד|נין|נכדת|נינת)|[Gg]rand\w+(?:'s)? of (?:the|our|both the) (?:[Cc]h|[Kk]|[Bb]ride|[Gg]room)|(?:[Cc]hoss?on|[Kk]all?ah|[Bb]ride|[Gg]room)(?:'s|’s) (?:great[- ])*(?:grand|father|mother)")
ent=set(re.findall(r'== (\w{10}) ',' '.join(open(S+'w/t/'+f).read() for f in os.listdir(S+'w/t') if f.endswith('.txt'))))
left=sorted([z for z in ix if z.get('ok') and z['k'] not in ent],key=lambda z:-z['n']); i,j=sys.argv[1].split(':'); seen={}
for z in left[int(i or 0):int(j or len(left))]:
    k=z['k']; t=open(S+f'txt/{k}.txt',errors='replace').read(); t=re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069]','',t); t=re.sub(r'\s+',' ',t); h=hash(t[1500:4000])
    if h in seen: continue
    seen[h]=k; out=[]
    for m in list(C.finditer(t[:9000]))[:2]: out.append('C: '+t[max(0,m.start()-60):m.end()+130])
    last=-1; n=0
    for m in G.finditer(t):
        if m.start()<last or n>4: continue
        out.append('G: '+t[max(0,m.start()-110):m.end()+130]); last=m.end()+130; n+=1
    if any(o[0]=='G' for o in out): print(f"##### {k} {len(t)} [{(z.get('a') or [''])[0][:30]}]"); print('\n'.join(out),flush=True)
