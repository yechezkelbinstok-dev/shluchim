import sys,os; os.environ['MAPONLY']='1'; O=set(); S='/tmp/claude-0/s/744041121381/scratchpad'
sys.addaudithook(lambda e,a: O.add(str(a[0])) if e=='open' and str(a[0]).startswith(S) else None)
sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film,glob,modal_map as mm
for q in sys.argv[1:]:
    c,*fr=q.split(':'); F=film.Film(c)
    for f in fr: F.draw(int(f),'map')
have=set(mm.files()); print('NOT SENT:',sorted(os.path.relpath(p,S) for p in O if p not in have and os.path.isfile(p)),'read',len(O))
