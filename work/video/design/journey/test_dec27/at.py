# where places stand on the picture at some frames: python3 at.py CLIP F,F,.. NAME|lon,lat ...
import sys,os; sys.path.insert(0,os.getcwd()); import film,numpy as np,json,prep_common as pc
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); G={v[0]:v[1:3] for v in s.T}; A=json.load(open('/tmp/claude-0/s/744041121381/scratchpad/w/w1.json'))['at']
for n in sys.argv[3:]:
    p=np.array(pc.ll2(*map(float,n.split(',')),s.area)).ravel() if ',' in n else np.array(G[n]) if n in G else np.array(pc.ll2(*A[n],s.area)).ravel()
    print(n,[tuple(s.view(int(f))(np.atleast_2d(p))[0].round().astype(int)) for f in sys.argv[2].split(',')])
