# the dates in the corner beside the captions: python3 dates.py CLIP FROM TO
import sys,os; sys.path.insert(0,os.getcwd()); import film,numpy as np
F=film.Film(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); E=[]; last=None
for f in range(a,b):
    d=tuple(F.DS[f][:2])
    if d!=last: E.append((f,'   '+' | '.join(d)+'  '+str(np.datetime64(int(F.date[f]),'ms'))[:10])); last=d
for q in F.C['captions']:
    if a<=q['f0']<b:
        E+= [(int(q['f0']),'>> '+q['text'][:60]),(int(q['f1']),'<< '+q['text'][:30])]; n=len({tuple(F.DS[f][:2]) for f in range(int(q['f0'])+5,int(q['f1'])-25) if f<len(F.DS)}); 
        if n>1: print('CHANGES DURING',q['text'][:50],n)
for f,t in sorted(E): print(f,round(f/60,1),t)
print('jumps back',int((np.diff(F.date)<0).sum()),'pushes',[p.f0 for p in F.push])
