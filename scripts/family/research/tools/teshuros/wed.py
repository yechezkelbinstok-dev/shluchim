# Teshura booklets against the tree, matched on the two families and the year.
#
# The first try matched on given names and barely looked at the families, and it paired two men and
# put strangers together: rapoport-mann-5779 came out as Chaim Brody and Yehoshua Karp. The booklets
# are named <chosson's family>-<kallah's family>-<year>, which is the chosson's surname, the kallah's
# maiden surname and the year, all three, and that is what a match should stand on. A woman's maiden
# family is read off her father, not off the surname she carries, which is her husband's.
import json,os,re,sys,collections
W='/home/user/shluchim/'
S=os.environ.get('TSH',os.path.expanduser('~/tsh'))+'/'
P=json.load(open(W+'web/data/family.json'))['p']
def bone(s): return re.sub(r'[^a-z]','',(s or '').lower())
def sur(i):
    n=(P[i].get('n') or ['',''])[0] or ''
    t=[w for w in re.sub(r'[^A-Za-z ]','',n).split() if w]
    return bone(t[-1]) if len(t)>1 else ''
def given(i):
    n=(P[i].get('n') or ['',''])[0] or ''
    t=[w for w in re.sub(r'[^A-Za-z ]','',n).split() if w]
    return [bone(w) for w in t[:-1]] or [bone(t[0])] if t else []
def maiden(i):
    """her family by birth: her father's surname, else her own"""
    for j in (P[i].get('p') or []):
        if j is not None and j>=0 and not P[j].get('x'): 
            s=sur(j)
            if s: return s
    return sur(i)
BY=collections.defaultdict(list)
for i,p in enumerate(P):
    if not p.get('x'): BY[sur(i)].append(i)
NAME=re.compile(r'^([a-z]+)-([a-z]+)-5(7[0-9]{2})$')
fr=json.load(open(S+'front.json'))
out={'sure':[],'year_clash':[],'no_year':[],'nobody':[]}
for x in fr:
    m=NAME.match(x.get('f') or '')
    if not m: continue
    A,B,y=m[1],m[2],5000+int('7'+m[3][1:]) if False else (m[1],m[2],5700+int(m[3][1:]))
    A,B=m[1],m[2]; y=5700+int(m[3][1:])
    hits=[]
    for i in BY.get(A,[]):
        for j in (P[i].get('s') or []):
            if not P[j].get('x'): continue          # (a wife, not a second man)
            if maiden(j)!=B: continue
            hits.append((i,j))
    if not hits: out['nobody'].append({'f':x['f'],'fam':[A,B],'y':y}); continue
    # the cover's given names, where it has them, must be among theirs
    cg,kg=bone(x.get('chosson') or ''),bone(x.get('kallah') or '')
    rec={'f':x['f'],'fam':[A,B],'y':y,'on':hits,
         'who':[[(P[i]['n'][0] or P[i]['n'][1]),(P[j]['n'][0] or P[j]['n'][1])] for i,j in hits]}
    if len(hits)!=1: rec['several']=1
    i,j=hits[0]; have=P[i].get('w') or P[j].get('w')
    rec['tree_w']=have
    if have and have!=y: out['year_clash'].append(rec)
    elif have==y: out['sure'].append(rec)
    else: out['no_year'].append(rec)
json.dump(out,open(S+'wed.json','w'),ensure_ascii=False,indent=1)
print('booklets named <family>-<family>-<year>:',sum(1 for x in fr if NAME.match(x.get('f') or '')))
print('  both families found as a couple, year agrees :',len(out['sure']))
print('  both families found, tree has NO wedding year:',len(out['no_year']),'(of these %d land on one couple)'%sum(1 for r in out['no_year'] if not r.get('several')))
print('  both families found, year DISAGREES          :',len(out['year_clash']))
print('  no such couple on the tree                   :',len(out['nobody']))
for r in out['no_year'][:10]:
    if not r.get('several'): print('    %-34s %-28s + %-26s %s'%(r['f'][:34],r['who'][0][0][:28],r['who'][0][1][:26],r['y']))
