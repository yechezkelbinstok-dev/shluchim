# Parse Shturem's 2016 weekly series "ספר השלוחים און-ליין" (one shliach family a week, Q&A form) from Internet Archive
# copies saved in .cache/shturem-sefer-hashluchim/<shturem id>.html  ->  data/sources/shturem-sefer-hashluchim.json
import re, html, glob, json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = R + '/.cache/shturem-sefer-hashluchim'
IDX = json.load(open(R + '/data/sources/shturem-sefer-hashluchim-index.json'))
def text(h):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S)
    t = re.sub(r'<br\s*/?>', '\n', t); t = re.sub(r'</(p|div|tr|td|h\d)>', '\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    t = re.sub(r'[ \t\r\xa0]+', ' ', t); return re.sub(r'\n\s*\n+', '\n', t)
out = []
for k, v in IDX['items'].items():
    e = dict(id=k, place=v['place'], url=f"http://www.shturem.net/index.php?section=news&id={k}", archive=v.get('archive'))
    p = f'{SRC}/{k}.html'
    if not os.path.exists(p):
        e['missing'] = 'not in the Internet Archive'; out.append(e); continue
    t = text(open(p, encoding='utf-8').read())
    i = t.find('משפחת השלוחים'); body = t[i:] if i >= 0 else t
    end = re.search(r'\n(?:Tweet|הוסף תגובה|תגובות)', body); body = body[:end.start()] if end else body
    m = re.search(r'\n ?([א-ת]{1,2}\'? ב?(?:תשרי|חשון|חשוון|מרחשון|כסלו|טבת|שבט|אדר(?: [אב]\')?|ניסן|אייר|סיון|סיוון|תמוז|אב|מנחם אב|אלול) תשע"[ו-ז])\s*\n', body)
    e['published_he'] = m.group(1) if m else None
    qa = []
    for mm in re.finditer(r'\n?\s*\*{0,2}([^\n?:]{3,80}[?:])\*{0,2}\s*\n(.*?)(?=\n\s*\*{0,2}[^\n?:]{3,80}[?:]\*{0,2}\s*\n|\Z)', '\n' + body, re.S):
        q = mm.group(1).strip(); a = mm.group(2).strip()
        if len(a) > 0: qa.append([q, a])
    e['qa'] = qa
    d = {q.rstrip('?:').strip(): a for q, a in qa}
    e['family'] = d.get('משפחת השלוחים'); e['where'] = d.get('מקום השליחות')
    e['since'] = d.get('מתי יצאתם לשליחות')
    if not e['since']:   # some pages run the questions together on one line
        m = re.search(r'מתי יצאתם לשליחות\?\s*(.{2,200}?)(?:\.(?=\S)|\n|$)', body)
        if m: e['since'] = m.group(1).strip()
    if not e['family']:
        head = body[:body.find('מקום השליחות')] if 'מקום השליחות' in body else body
        j = max(head.rfind('משפחת השלוחים'), head.rfind('שם השליח ורעייתו'))
        m = re.search(r'(?:משפחת השלוחים|שם השליח ורעייתו)[?:]?\s*(.{2,160}?)(?:\.(?=\S)|\.\s*\n|\n|$)', head[j:]) if j >= 0 else None
        if m: e['family'] = m.group(1).strip()
    out.append(e)
json.dump(dict(about=IDX['about'], items=out), open(R + '/data/sources/shturem-sefer-hashluchim.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'profiles;', sum(1 for e in out if e.get('since')), 'with "when did you go out"')
