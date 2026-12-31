import json,random,sys
o=json.load(open('/home/user/shluchim/work/family/bio.json')); random.seed(int(sys.argv[2])); k=random.sample(sorted(o),int(sys.argv[1])) if len(sys.argv)<4 else [a for a in o if sys.argv[3] in a]
for a in k:
    print('##',a)
    for f,v in o[a].items():
        if f=='y':
            for q in v: [print('   ',*z,sep=' | ') for z in q]; 
        elif f=='g': print('   g',len(v),v[:2])
        else: print('  ',f,json.dumps(v,ensure_ascii=False))
