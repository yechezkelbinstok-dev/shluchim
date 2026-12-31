import json,random,sys
o=json.load(open('/home/user/shluchim/work/family/bio.json')); l=int(sys.argv[1]); random.seed(int(sys.argv[3])); k=sorted(a for a in o if o[a].get('y') and o[a]['y'][l])
for a in random.sample(k,int(sys.argv[2])): print('##',a); [print('  ',x[0],'|',x[1]) for x in o[a]['y'][l]]
