# rew.py PART NAME CLIP FROM TO : what each look of a country's name is worth in names_plan, with coming and going
import sys,os; A='/home/user/shetachim/work/video/atlas'; sys.path.insert(0,A); os.chdir(A)
import names_plan as N,numpy as np,json
p,nm,c,a,b=sys.argv[1:6]; P=N.Part(int(p)); I=P.pack(sorted(range(len(P.items)),key=lambda i:P.items[i]['pr'])); J=json.load(open(f'names_plan/part{p}.json')); o=int(P.n0[P.clips.index(c)]); j=next(k for k,q in enumerate(I) if q['name'].replace('\n',' ')==nm)
side=np.array([0 if q['land'] else min(J['towns'].get(q['name'],{}).get('side',0),P.ns[k]-1) for k,q in enumerate(I)])
s=open('names_plan.py').read(); s=s[s.index('def lay('):s.index("if __name__ == '__main__'")]; s=s.replace("            t, o = walk(rew, cin, cout, on[i], cuts[i])","            REW.append((rew.copy(),cin.copy(),cout.copy())); t, o = walk(rew, cin, cout, on[i], cuts[i])")
up,sc=P.go(side); REW=[]; g=dict(vars(N),REW=REW); exec(s,g); s2=np.zeros(len(side))
u2=up.copy(); g['lay'](P.X,P.Y,P.on,P.ok,P.bi,P.r,P.w,P.here,P.land,P.near,P.stop,P.B,P.ns,P.ln,P.title,P.cap,P.sc[P.fr],np.hypot(P.pan,np.abs(P.zoom)*500),P.cost,P.ev,side,u2,s2,P.want,False,j,j+1,P.cuts)
r,ci,co=REW[0]; last=None
for m in range(np.searchsorted(P.fr,o+int(a)),np.searchsorted(P.fr,o+int(b))):
    t=(bool(up[j,m]),bool(u2[j,m]),round(float(r[m]),1),round(float(ci[m])),round(float(co[m])))
    if t!=last: print(P.fr[m]-o,'up',t[0],t[1],'worth',round(float(r[m]),2),'come',t[3],'go',t[4]); last=t
