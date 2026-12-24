import sys, xml.etree.ElementTree as E
t=open(sys.argv[1]).read(); r=E.fromstring(t); out=[]
def inline(e):
    s=e.text or ''
    for c in e:
        if c.tag=='text': s+=inline(c)
        elif c.tag=='bold': s+='**'+inline(c)+'**'
        elif c.tag=='italic': s+='*'+inline(c)+'*'
        elif c.tag=='date': s+=c.get('value','')
        elif c.tag=='mention': pass
        elif c.tag=='link': s+=inline(c)
        else: s+=inline(c)
        s+=c.tail or ''
    return s
def para(p,pre=''):
    h=p.get('heading'); s=inline(p).strip(); return (('#'*int(h)+' ') if h else pre)+s
def block(e,ind=0):
    if e.tag=='paragraph': out.append('  '*ind+para(e)); out.append('')
    elif e.tag=='list':
        for i,li in enumerate(e.findall('listItem'),1):
            mark=(f'{i}. ' if e.get('kind')=='ordered' else '[x] ' if li.get('checked')=='true' else '- ')
            first=True
            for c in li:
                if c.tag=='paragraph': out.append('  '*ind+(mark if first else '   ')+inline(c).strip()); first=False
                else: block(c,ind+1)
        out.append('')
    elif e.tag=='table':
        for n,row in enumerate(e.findall('row')):
            cells=[' '.join(inline(p).strip() for p in c.findall('paragraph')) for c in row.findall('cell')]
            out.append('| '+' | '.join(cells)+' |')
            if n==0: out.append('|'+'---|'*len(cells))
        out.append('')
    else: out.append(f'[{e.tag}] '+' '.join(x.strip() for x in e.itertext() if x.strip())); out.append('')
for c in r: block(c)
open(sys.argv[2],'w').write('\n'.join(out)); print(len('\n'.join(out)), 'characters', sum(1 for c in r.iter('listItem')), 'list items', set(x.tag for x in r.iter()))
