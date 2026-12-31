# every line of the articles where the words stand (regex)
import sys,pickle,re
T=pickle.load(open('/tmp/claude-0/s/934799549803/scratchpad/corpus.pkl','rb'))
n=int(sys.argv[1])
for k in sys.argv[2:]:
    print('##',k); c=0
    for a,t in T:
        for m in re.finditer(k,t):
            print(f"  {a}: {t[max(0,m.start()-70):m.end()+80]}".replace('\n',' / ')); c+=1
            if c>=n: break
        if c>=n: break
