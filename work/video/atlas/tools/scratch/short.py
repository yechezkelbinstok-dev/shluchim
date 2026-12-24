# short.py: names that show for less than N seconds
import json,sys
for p in (1,2):
    Q=json.load(open(f'/home/user/shetachim/work/video/atlas/names_plan/part{p}.json')); C=Q['clips']; n=float(sys.argv[1]); R=[]
    for g in ('towns','lands'):
        for k,v in Q[g].items():
            for a,b,*z in v['on']:
                if b-a<n*60 and a>=0: c=[c for c,o in C.items() if o['from']<=a<o['from']+o['n']]; c=c[0] if c else '?'; R.append((a,c,a-C[c]['from'] if c!='?' else a,b-a,v.get('name',k).replace('\n',' ')))
    R.sort(); print('part',p,len(R)); [print(' ',*r[1:]) for r in R]
