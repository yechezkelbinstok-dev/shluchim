# every check of the names on one piece, planned once:  allchk.py OUTDIR CLIP
import sys,runpy,io,contextlib,time,os; T=os.path.dirname(os.path.abspath(__file__)); A=os.path.dirname(T); sys.path.insert(0,A); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; o,c=sys.argv[1:3]; F=film.Film(c); film.Film=lambda *a,**k:F
for k in 'crowd edge missing names_chk ontown online'.split():
    t=time.time(); b=io.StringIO(); sys.argv=[k]+([A] if k=='crowd' else [])+[c]
    try:
        with contextlib.redirect_stdout(b): runpy.run_path(f'{T}/{k}.py',run_name='__main__')
    except Exception as e: b.write('CHECK FAILED '+repr(e))
    open(f'{o}/{k}.{c}.txt','w').write(b.getvalue()); print(c,k,round(time.time()-t),'s',flush=True)
