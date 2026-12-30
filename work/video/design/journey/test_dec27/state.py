# camera, way, dates and captions of a clip into a file, to compare: python3 state.py CLIP OUT.npz
import sys,os; sys.path.insert(0,os.getcwd()); import film,numpy as np,json
film.at.Atlas=lambda a:None; film.FRONTS={}
F=film.Film(sys.argv[1]); np.savez(sys.argv[2],ck=F.ck,sc=F.sc,ro=F.cam[:,3],dist=F.dist,date=F.date,ds=np.array(['|'.join(x) for x in F.DS]),caps=np.array(json.dumps([[q['text'],round(q['f0'],2),round(q['f1'],2)] for q in F.C['captions']])))
