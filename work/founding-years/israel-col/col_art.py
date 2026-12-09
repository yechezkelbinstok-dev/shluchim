# Fetch COL articles by id: datePublished (JSON-LD) and the body text, cached in <dir>/<id>.json.
#   python3 col_art.py <dir> <id> [<id> ...]   -> prints id, date, title, first 600 chars (or grep with -g <regex>)
import json, re, sys, html, subprocess, os
D = sys.argv[1]; args = sys.argv[2:]; G = None
if args and args[0] == '-g': G = re.compile(args[1]); args = args[2:]
for a in args:
    p = os.path.join(D, a + '.json')
    if not os.path.exists(p):
        t = subprocess.run(['curl', '-sS', '-L', '-A', 'Mozilla/5.0', '--max-time', '30', f'https://col.org.il/news/{a}'],
                           capture_output=True).stdout.decode('utf-8', 'ignore')
        dm = re.search(r'"datePublished"\s*:\s*"([^"]+)"', t)
        tm = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
        body = re.search(r'<div[^>]*class="[^"]*(?:article_text|articleBody|content_text|news_text)[^"]*"[^>]*>(.*?)</div>\s*(?:<div class="(?:tags|share))', t, re.S)
        txt = body.group(1) if body else t
        txt = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', txt, flags=re.S)
        txt = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', txt))).strip()
        json.dump({'date': dm.group(1) if dm else None, 'title': html.unescape(re.sub(r'<[^>]+>', '', tm.group(1))).strip() if tm else '',
                   'text': txt}, open(p, 'w'), ensure_ascii=False)
    d = json.load(open(p))
    if G:
        segs = [d['text'][max(0, m.start() - 250):m.end() + 250] for m in G.finditer(d['text'])][:3]
        print(a, d['date'], d['title'][:90], '\n   ', '\n    '.join(segs))
    else:
        print(a, d['date'], d['title'][:90], '\n   ', d['text'][:600])
