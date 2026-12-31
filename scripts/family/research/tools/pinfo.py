import json,random,sys
D=json.load(open('/home/user/shluchim/web/data/family.json')); P=D['p']; I=json.load(open('/home/user/shluchim/work/family/info.json'))
def show(n):
    o=I[str(n)]; p=P[n]; pl=D['pl'][p['l']] if 'l' in p else ''
    print(f"## #{n} {p['n'][0]} / {p['n'][1]} [{p.get('b','')}-{p.get('d','')}] card={pl}")
    for k in 'skbdulwrtoh':
        if k in o: print('   ',k,json.dumps([P[z]['n'][0] if isinstance(z,int) else z for z in o[k]] if k=='t' else o[k],ensure_ascii=False)[:520])
if __name__=='__main__':
    kind,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); random.seed(seed)
    ks=[int(k) for k in I if (P[int(k)].get('a') and kind=='a') or (kind=='l' and not P[int(k)].get('a') and 's' in I[k]) or (kind=='p' and not P[int(k)].get('a') and 's' not in I[k])]
    for k in random.sample(ks,n): show(k)
