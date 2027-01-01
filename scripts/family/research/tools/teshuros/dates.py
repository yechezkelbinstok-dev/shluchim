# The years the teshura booklets give: when a man was born, when he passed away. Kept by the name
# the booklet gives, not by tree number, because the tree is renumbered at every build. Who each
# one is, and whether the year can stand, is worked out at build time in scripts/family/tsh.py.
import json,os,sys
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../../')
SRC=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/s/933244837806/scratchpad/tsh/dates.json'
D=json.load(open(SRC))
out={'_about':'Years read out of the teshura booklets. born/died: [the name the booklet gives, the'
     ' year, the booklet, the words it was read from]. Who each one is on the tree is worked out at'
     ' build time by scripts/family/tsh.py, from the name, and a year is only written where the'
     ' tree has none and it sits right with the rest of his family.','born':[],'died':[]}
for kind in ('born','died'):
    seen=set()
    for r in D.get(kind,[]):
        k=(r['name'],r['year'])
        if k in seen or not r.get('year'): continue
        seen.add(k); out[kind].append([r['name'],r['year'],r.get('f',''),(r.get('said') or '')[:60]])
json.dump(out,open(W+'data/teshuros-dates.json','w'),ensure_ascii=False,indent=1)
for k in ('born','died'): print('%-5s %d years'%(k,len(out[k])))
