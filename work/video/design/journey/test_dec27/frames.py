# the looks of towns.json by date -> by frame of the part: python3 frames.py CLIP CLIPSTART FROM TO towns.json
import sys,os,json,numpy as np; sys.path.insert(0,os.getcwd()); import film
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]; s=film.Film(sys.argv[1]); c0,A,B=map(int,sys.argv[2:5]); W=json.load(open(sys.argv[5])); d=np.array([str(np.datetime64(int(v),'ms'))[:10] for v in s.date[A:B]])
for n,q in W['towns'].items():
    o=[]
    for g,k in q['look']:
        i=int(np.searchsorted(d,g)); 
        if i>=len(d): break
        if i==0: o=[[A+c0,k]]
        else: o.append([A+c0+i,k])
    q['frames']=o
json.dump(W,open(sys.argv[5],'w')); print({n:q['frames'] for n,q in W['towns'].items() if len(q['frames'])>1})
