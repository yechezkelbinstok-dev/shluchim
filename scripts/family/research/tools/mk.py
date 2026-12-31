import csv,sys,re
L={r['key']:r['link'] for r in csv.DictReader(open('/home/user/shluchim/scripts/family/research/teshuros.csv'))}
L['x_vr']='https://col.org.il/files/uploads/original/2023/08/64eb515760546_1693143383.pdf'
import json
for r in json.load(open('/tmp/claude-0/s/934799549803/scratchpad/new.json')): L.setdefault(r[0],r[1])
o=[]
for l in open(sys.argv[1]):
    if l.startswith('== '):
        k,w,u=[z.strip() for z in l[3:].split('|')]; L[k]=u or L.get(k); o.append(f'== {k} | {w} | {L.get(k,"") or ""}\n'); 
        if not L.get(k): print('no link',k)
    else: o.append(l)
open(sys.argv[1].replace('.txt','l.txt'),'w').writelines(o)
