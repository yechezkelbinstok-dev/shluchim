import json,re,urllib.parse,os
S='/tmp/claude-0/s/483723518809/scratchpad/'; seen=set(); R=[]
for l in open(S+'index.jsonl'):
    r=json.loads(l)
    if not r['ok'] or r['k'] in seen: continue
    seen.add(r['k']); t=open(S+f"txt/{r['k']}.txt",errors='replace').read(); t=re.sub(r'[\u200e\u200f\u202a-\u202e]','',t)
    he=len(re.findall(r'אילן יוחסין|אילן היוחסין|צאצאי',t))*3+len(re.findall(r'נולד[הו]? ל|חתנו|חתנם|נישא[ה]? ל|נישאה|אשת ר|בתו מרת|בנו ר|בנם ר|אביו ר|אמו מרת|בן ר\'|בת ר\'|ילדיהם|ילדיו',t))
    en=len(re.findall(r'(?i)family tree|descendants of',t))*3+len(re.findall(r'(?i)was born|were born|born to|married|son-in-law|daughter of|son of|their (children|daughter|son)|grandson|granddaughter',t))
    R.append((he+en,he,en,len(t),r['k'],r['a'],urllib.parse.unquote(r['u'].split('/')[-1])[:60]))
R.sort(reverse=True); print(len(R)); 
for x in R[:75]: print(*x[:5],x[6],x[5][:2])
