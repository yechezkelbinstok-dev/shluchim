# the English and Hebrew boxes (father, mother, spouse, children) against the tree: what's missing, what differs
import json,re,sys
sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools'); from f import nf,sk,low
W='/tmp/claude-0/s/483723518809/scratchpad/w/'
B=json.load(open('/home/user/shluchim/work/family/box.json')); D=json.load(open(W+'fam0.json')); P=D['p']; A={}
for i,x in enumerate(P):
    if x.get('a'): A.setdefault(x['a'],i)
def cl(v): v=re.sub(r'<ref.*?(</ref>|/>)','',v,flags=re.S); v=re.sub(r'\{\{(הערה|הע|efn)[^{}]*\}\}','',v); v=re.sub(r'\{\{[^{}]*\}\}','',v); v=re.sub(r'\[\[([^\]|]*\|)?([^\]]*)\]\]',r'\2',v); v=re.sub(r'<br ?/?>',' ; ',v); return re.sub(r'\s+',' ',v).strip()
BAD={'rabbi','r','rav','mr','mrs','rebbetzin','dr','reb','the','of','of','and','daughter','son','ne','nee','a','h','hy','d','she','his','her','from','family','house','ben','bar','bas','bat','hacohen','hakohen','halevi','hamekubal','gaon','late','chassid','prof','professor','first','second','marriage','wife','husband','m','b','ah','obm','zl','ztl','shlita'}
def toks(v): return [w for w in re.findall(r"[A-Za-z'’é]+",re.sub(r'\([^)]*\)','',v)) if low(w) and low(w) not in BAD]
def like(v,i):
    a=toks(v); 
    if not a: return True
    b=(P[i]['n'][0] or '').split()+([P[i]['m'][0]] if P[i].get('m') else [])
    B1={nf(z) for z in b}; B2={sk(z) for z in b}
    return any(nf(z) in B1 or sk(z) in B2 for z in a[:3])
if __name__=='__main__':
    out={'father':[],'mother':[],'spouse':[]}; mis={'father':[],'mother':[],'spouse':[]}
    HF={'father':('אב',),'mother':('אם',),'spouse':('אשה','בת זוג','בן זוג')}
    for a,v in B.items():
        if a not in A: continue
        i=A[a]; x=P[i]; q=x.get('p',[-1,-1])
        for f in out:
            en=cl(v['e'].get(f,'')); he=next((cl(v['h'][k]) for k in HF[f] if v['h'].get(k)),'')
            if not en and not he: continue
            on=[q[0]] if f=='father' else [q[1]] if f=='mother' else x.get('s',[])
            on=[z for z in on if z>=0]
            if not on: mis[f].append((i,x['n'][0],en,he))
            elif en and not any(like(en,z) for z in on) and any(P[z]['n'][0] for z in on): out[f].append((i,x['n'][0],en,he,[f"#{z} {P[z]['n'][0]}" for z in on]))
            elif en and all(not P[z]['n'][0] for z in on): mis[f].append((i,x['n'][0],en,he,[f"#{z}" for z in on]))
    w=sys.argv[1]; k=sys.argv[2] if len(sys.argv)>2 else 'mis'; l=(mis if k=='mis' else out)[w]; print(len(l))
    for z in l: print(z)
