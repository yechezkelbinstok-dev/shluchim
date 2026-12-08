#!/bin/bash
# Fetch Lechaim's archive (lechaim.ru/ARHIV, issues 83-265 = March 1999-May 2014; plain curl, free) into a scratch dir:
# the issue list, each issue's contents page, then the news/community pages (FJC news "fede*", "Возрождение" vzr/,
# "Хроника" hrono*, and pages whose title names a community, synagogue, school, center, rabbi or Chabad).
# Usage: bash fetch.sh <scratch dir>; then python3 -I scan.py <scratch dir>; python3 -I match.py <dir> undated|weak RUS,UKR
set -e; D=$1; mkdir -p $D/toc $D/p; cd $D
curl -s -A 'Mozilla/5.0' https://lechaim.ru/ARHIV/arhiv.html -o arh.html
python3 -I -c "import re;s=open('arh.html','rb').read().decode('cp1251','ignore');print('\n'.join(sorted(set(re.findall(r'\.\./ARHIV/(\d+)/\1\.html',s)),key=int)))" > issues.txt
xargs -P 6 -I{} sh -c '[ -s toc/{}.html ] || curl -s -A "Mozilla/5.0" --max-time 30 "https://lechaim.ru/ARHIV/{}/{}.html" -o toc/{}.html' < issues.txt
python3 -I - <<'PY'
import re,html,glob,os,json
def dec(b):
    for e in ('utf-8','cp1251'):
        try: return b.decode(e)
        except Exception: pass
    return b.decode('cp1251','ignore')
rows=[]; months={}
for f in glob.glob('toc/*.html'):
    n=os.path.basename(f)[:-5]; s=dec(open(f,'rb').read()); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)))
    m=re.search(r'(ЯНВАРЬ|ФЕВРАЛЬ|МАРТ|АПРЕЛЬ|МАЙ|ИЮНЬ|ИЮЛЬ|АВГУСТ|СЕНТЯБРЬ|ОКТЯБРЬ|НОЯБРЬ|ДЕКАБРЬ)\s+(\d{4})',t,re.I)
    months[n]=(m.group(1).lower(),m.group(2)) if m else None
    for h,x in re.findall(r'href="?([^" >]+)"?[^>]*>(.*?)</a>',s,flags=re.I|re.S):
        rows.append((n,h,re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()))
json.dump(dict(rows=rows,months=months),open('toc.json','w'),ensure_ascii=False)
hp=re.compile(r'fede|news|hron|vzr|vozr|msc|moscow|gazeta|obsh|region|goroda|city',re.I)
tp=re.compile(r'федерац|возрожд|хроник|новост|общин|синагог|открыт|школ|центр|город|раввин|хабад|любавич',re.I)
sel=sorted({(n,h) for n,h,x in rows if not ('.files' in h or h.startswith('..') or h.startswith('http') or not h.lower().endswith(('.htm','.html'))) and (hp.search(h) or tp.search(x))},key=lambda r:(int(r[0]),r[1]))
open('pages.txt','w').write('\n'.join(f'{n}/{h}' for n,h in sel)+'\n')
PY
xargs -P 6 -I{} sh -c 'f=p/$(echo {} | tr / _); [ -s $f ] || curl -s -A "Mozilla/5.0" --max-time 30 "https://lechaim.ru/ARHIV/{}" -o $f' < pages.txt
echo "$(ls p | wc -l) pages"
