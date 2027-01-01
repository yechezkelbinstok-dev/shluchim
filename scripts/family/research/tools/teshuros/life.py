# What the teshura booklets say of a man's life: that he sat in Siberia, that he learned in Tomchei
# Tmimim, where he lived. This tool only pulls those lines out of the extraction and writes them to
# data/teshuros-life.json by NAME. It does not name anybody on the tree, because the tree is
# renumbered at every build - ids written down today land on other people tomorrow - so the matching
# to a person is done at build time, in scripts/family/tsh.py.
import json,collections,os,sys
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../../')
SRC=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/s/933244837806/scratchpad/tsh/life.json'
L=json.load(open(SRC))
out={'_about':'Lines from the teshura booklets. jail: he was arrested or sat in Siberia. learn: he'
     ' learned in Tomchei Tmimim. Each row is [the name the booklet gives, the booklet]. Who each'
     ' one is on the tree is worked out at build time by scripts/family/tsh.py, from the name:'
     ' tree numbers change at every build. The towns the booklets give are not kept - they come up'
     ' as two-word names, which are not name enough to tell one man from another here.',
     'jail':[],'learn':[]}
for b,v in sorted(L.items()):
    for kind in ('jail','learn'):
        for r in v.get(kind,[]):
            row=[r[0],b]
            if row not in out[kind]: out[kind].append(row)
json.dump(out,open(W+'data/teshuros-life.json','w'),ensure_ascii=False,indent=1)
for k in ('jail','learn'): print('%-6s %d lines'%(k,len(out[k])))
