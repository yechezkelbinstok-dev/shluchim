# The parents Geni has for people on our tree who are missing one, nearly all of them mothers:
# the tree often carries a man's father and not his mother. Run after years.py, which makes the
# match. Geni's empty stand-ins - Unknown, a bare question mark, one letter - are left out, and a
# parent is only taken where that side is empty, never beside one already there.
#
# The walk itself is not in this repo. Point S at it to run this again.
S='/tmp/claude-0/s/933244837806/scratchpad/'
st=json.load(open(S+'geni/state.json')); W=st['who']; FAM=st['fam']
P=json.load(open('/home/user/shluchim/web/data/family.json'))['p']
M={k:int(v) for k,v in json.load(open(S+'gmatch.json')).items()}
nm=lambda i:(P[i]['n'][0] or P[i]['n'][1] or '')
JUNK=re.compile(r'^\s*(unknown|n\.?n\.?|private|\?+|[a-z]\.?|[\u05d0-\u05ea])\s*$',re.I)
def realname(v):
    g=' '.join(((v.get('g') or '')+' '+(v.get('f') or '')).split())
    h=' '.join(((v.get('hg') or '')+' '+(v.get('hf') or '')).split())
    g=re.sub(r'\?+','',g).strip(); h=h.strip()
    if g and not JUNK.match(g) and len(g)>2: return g,h
    if h and not JUNK.match(h) and len(h)>2: return '',h
    return None,None
rows=[]; c=collections.Counter()
for k,i in M.items():
    f=FAM.get(k) or {}
    have=[z for z in (P[i].get('p') or []) if z is not None and z>=0]
    if len(have)>=2: c['he has both already']+=1; continue
    hav_x={1 if P[z].get('x') else 0 for z in have}
    for pair in (f.get('p') or []):
        for x in pair:
            if not x or x in M or x not in W: continue
            v=W[x]; sex=v.get('x',0)
            if sex in hav_x: c['that side is filled']+=1; continue
            g,h=realname(v)
            if not (g or h): c['no name worth adding']+=1; continue
            rows.append([nm(i),[nm(z) for z in have],g,h,sex,
                         (v['b']+3760) if v.get('b') else None,(v['d']+3760) if v.get('d') else None,
                         v.get('u') or x])
            hav_x.add(sex); c['to add']+=1
key=collections.Counter((r[0],tuple(r[1])) for r in rows)
rows=[r for r in rows if key[(r[0],tuple(r[1]))]==1]
# and the child must stand alone on the tree under that name and those parents
BY=collections.Counter()
for i,p in enumerate(P):
    BY[(nm(i),tuple(sorted(nm(z) for z in (p.get('p') or []) if z is not None and z>=0)))]+=1
rows=[r for r in rows if BY[(r[0],tuple(sorted(r[1])))]==1]
out={'_about':'Parents on Geni for people on our tree who are missing that parent. The match to'
     ' Geni was made on name and year and then spread through the family. Each row is [the child as'
     ' the tree names him, the parents he already has, the new parent in English, in Hebrew,'
     ' 1 if a woman, born, passed away, the Geni profile]. Kept by the child\'s name and his'
     ' parents\' names: the tree is renumbered at every build. Geni\'s empty stand-ins - Unknown,'
     ' a bare question mark, one letter - are left out.','p':rows}
json.dump(out,open('/home/user/shluchim/data/geni-parents.json','w'),ensure_ascii=False,indent=1)
print('parents to add:',len(rows),dict(c))
for r in rows[:8]: print('   %-28s <- %-28s %s/%s'%(r[0][:28],(r[2] or r[3])[:28],r[5] or '',r[6] or ''))
