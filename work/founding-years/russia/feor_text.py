import re, html, sys, os
def text(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->', '', t, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '\n', t)); t = re.sub(r'[ \t\xa0]+', ' ', t); t = re.sub(r'\n\s*\n+', '\n', t)
    # cut site chrome: keep from first 'Административно' or page title to footer
    return t
d = sys.argv[1]
for s in sys.argv[2:]:
    p = os.path.join(d, s + '.html')
    if not os.path.exists(p): print('#####', s, 'MISSING'); continue
    t = text(p)
    print('#####', s)
    seen = set()
    for line in t.split('\n'):
        for sen in re.split(r'(?<=[.!?])\s+', line):
            if re.search(r'\b(19[89]\d|20[0-2]\d)\b', sen) and len(sen) > 25 and sen not in seen and 'Copyright' not in sen and '©' not in sen:
                seen.add(sen); print('  ', sen.strip()[:400])
