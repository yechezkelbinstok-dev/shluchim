# every town's or land's name that begins or ends (fading or not) while any of it is inside the picture: python3 strict.py CLIP PART FROM TO
import sys,os,json,numpy as np; sys.path.insert(0,os.getcwd()); import film,landways
film.at.Atlas=lambda a:None; film.FRONTS={}; film.co.PUSH=[]
c,part,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); F=film.Film(c); J=json.load(open(f'names_plan/part{part}.json')); z=np.load(f'names_plan/ways{part}.npz'); cl=[str(x) for x in z['clips']]; n0=int(z['n0'][cl.index(c)]); M=landways.moving(F)
def scr(f,p): t=F.cam[f,3]; d=(np.array(p)-F.ck[f])*F.sc[f]; return 960+np.cos(t)*d[0]-np.sin(t)*d[1],540+np.sin(t)*d[0]+np.cos(t)*d[1]
n=0; I=[('town',k,v,lambda f,v=v:v['at']) for k,v in J['towns'].items() if 'at' in v]+[('land',v['name'].replace('\n',' '),v,lambda f,i=int(k):M[i][f] if i in M else (9e9,9e9)) for k,v in J['lands'].items()]
for kind,k,v,at in I:
    w=110 if kind=='town' else 130
    for s in v['on']:
        for e,what in ((s[0]-n0,'comes'),(s[1]-n0,'goes')):
            if A<=e<=B:
                n+=1; g=[min(max(e,A),len(F.sc)-1)]; fd=s[2] if what=='comes' else s[3]; q=60 if fd is True else int(fd or 0); g+=[max(A,min(B,e+(q if what=='comes' else -q)))]
                for f in g:
                    x,y=scr(f,at(f))
                    if -w<x<1920+w and -30<y<1110: print(' ',c,kind,k,what,e,'at',round(x),round(y),'fade',fd); break
print(c,A,B,'edges looked at',n)
