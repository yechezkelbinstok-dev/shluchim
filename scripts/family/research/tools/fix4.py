# fix4.py: w/t/fix4.txt out of w/pairs.ok ("i j // why" lines: numbers of cur.json or =label) ; more by-hand lines in w/t/fix4.add
import json,re
W='/tmp/claude-0/s/483723518809/scratchpad/w/'
P=json.load(open(W+'fam0.json'))['p']; C=json.load(open(W+'cur.json'))['p']
out=['== doubles | one person told of in two places, put together |']; seen=set(); up={}
def T(i):
    while i in up: i=up[i]
    return i
for l in open(W+'pairs.ok',encoding='utf8'):
    a=l.split('//')[0].split()
    if len(a)<2: continue
    i,j=[z.lstrip('#') for z in a[:2]]
    k=lambda z:int(z) if z.isdigit() else z
    i,j=T(k(i)),T(k(j))
    if i==j: continue
    key=lambda q:(isinstance(q,int),bool(P[q].get('a')) if isinstance(q,int) else 0,bool(P[q].get('c')) if isinstance(q,int) else 0,len(P[q]['n'][1].split()) if isinstance(q,int) else 0,-q if isinstance(q,int) else 0)
    if key(j)>key(i): i,j=j,i
    up[j]=i; r=lambda z:f'#{z}' if isinstance(z,int) else z.lstrip('=')
    out.append(f'{r(i)} isx {r(j)}')
import os
if os.path.exists(W+'t/fix4.add'): out+=open(W+'t/fix4.add',encoding='utf8').read().rstrip('\n').split('\n')
open(W+'t/fix4.txt','w',encoding='utf8').write('\n'.join(out)+'\n'); print(len(out)-1,'lines')
