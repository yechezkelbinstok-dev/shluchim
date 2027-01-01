# The years the teshuros give for a birth or a passing, set against the tree.
#
# Same name-finding as kin.py: the tree is written in both languages, so it says which Hebrew family
# name goes with which English one, and a Hebrew name in a booklet can find the person here. What is
# wanted is the ones the tree has no year for.
#
#   python3 -I dates.py BODY.json > dates.json
import json,os,re,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kin.py'),encoding='utf8').read()
src=src[:src.index("b=json.load(open(sys.argv[1]))")]
g={'__name__':'kin','sys':sys}; exec(compile(src,'kin','exec'),g)
look,P=g['look'],g['P']
HL='\u05d0-\u05ea'
V={'\u05d0':1,'\u05d1':2,'\u05d2':3,'\u05d3':4,'\u05d4':5,'\u05d5':6,'\u05d6':7,'\u05d7':8,'\u05d8':9,'\u05d9':10,
   '\u05db':20,'\u05dc':30,'\u05de':40,'\u05e0':50,'\u05e1':60,'\u05e2':70,'\u05e4':80,'\u05e6':90,'\u05e7':100,
   '\u05e8':200,'\u05e9':300,'\u05ea':400,'\u05da':20,'\u05dd':40,'\u05df':50,'\u05e3':80,'\u05e5':90}
def year(s):
    """a Jewish year out of its letters: תשע"ו, ה'תשפ"ה, תרע"ג"""
    # a year reads תק, תר, תש or תת and then its letters: without that, תהלים is a year
    m=re.search(r"(?:\u05d4['\u05f3]?)?(\u05ea[\u05e7\u05e8\u05e9\u05ea][\"'\u05f4\u05f3]?[" + HL + r"][\"'\u05f4\u05f3]?[" + HL + r"]?)",s or '')
    if not m: return None
    w=re.sub(r"[\"'\u05f4\u05f3]",'',m.group(1))
    if not w or any(c not in V for c in w): return None
    n=sum(V[c] for c in w)
    if 400<=n<=999: n+=5000
    return n if 5300<=n<=5800 else None
b=json.load(open(sys.argv[1]))
out={'born':[],'died':[]}
for f,r in b.items():
    for k in ('born','died'):
        for nm,said in r.get(k,[]):
            y=year(said)
            if not y: continue
            who=look(nm)
            if not who: continue
            i=who[0]; q='b' if k=='born' else 'd'
            out[k].append({'f':f,'name':nm,'said':said,'year':y,'tree':i,'on':P[i]['n'][0] or P[i]['n'][1],
                           'tree_has':P[i].get(q),'agrees':P[i].get(q)==y})
for k in out:
    new=[x for x in out[k] if x['tree_has'] is None]
    clash=[x for x in out[k] if x['tree_has'] is not None and not x['agrees']]
    same=[x for x in out[k] if x['agrees']]
    print('%-5s found on the tree: %3d   the tree has no year: %3d   agrees: %3d   differs: %3d'%(k,len(out[k]),len(new),len(same),len(clash)),file=sys.stderr)
json.dump(out,sys.stdout,ensure_ascii=False)
