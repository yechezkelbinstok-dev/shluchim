# every page read so far -> all.json for scripts/family/mazal.py
import json,re,glob,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
o=json.load(open(D+'pages.json')); o={k:v for k,v in o.items() if k.startswith('anash')}
for f in sorted(glob.glob(D+'e*.jsonl')):
    for l in open(f):
        r=json.loads(l); c=r.get('content') or r.get('markdown') or ''; m=re.search(r'page/(\d+)',r.get('url') or r.get('target') or '')
        if m and len(c)>3000: o['collive/'+m[1]]=c
d=json.load(open(glob.glob('/root/.claude/projects/-home-user-shluchim/*/tool-results/mcp-Firecrawl-blob-1798734838371-78lq8d.json')[0]))
for q in d['ops']: o['collive/'+re.search(r'page/(\d+)',q['target'])[1]]=(q.get('result') or q.get('data'))['markdown']
json.dump(o,open(D+'all.json','w'),ensure_ascii=False); h={int(k[8:]) for k in o if k.startswith('collive')}; print(len(o),'collive',len(h),'missing',len([x for x in range(2,790) if x not in h])); json.dump([x for x in range(2,790) if x not in h],open(D+'missing.json','w'))
