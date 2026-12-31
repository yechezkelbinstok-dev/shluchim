# for each town read out of a Hebrew line, one or two of the lines
import sys,collections; sys.argv=['x']
src=open('/home/user/shluchim/scripts/family/info.py').read().split('# ---------- everyone')[0]
sys.path.insert(0,'/home/user/shluchim/scripts/family'); __file__='/home/user/shluchim/scripts/family/info.py'
exec(src)
c=collections.defaultdict(list)
for f in CR.F:
    if len(f)>7 and f[5]:
        s,t=line_h(f[5])
        if t: c[t].append(f[5][:80])
print(len(c),sum(map(len,c.values())))
for t,l in sorted(c.items(),key=lambda z:-len(z[1])):
    if len(hq(t[1]).split())==1 and len(hq(t[1]))<=5 or len(l)>12 and t[0] not in('Crown Heights','Kfar Chabad','Jerusalem'): print(len(l),t,'|',' || '.join(l[i] for i in sorted({0,len(l)//2})))
