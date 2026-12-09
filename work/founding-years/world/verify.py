# Check each agent finding's quote on its page: fetch with curl (pages saved under verify/), strip tags, normalise, and
# look for the quote (or its longest pieces). Prints OK / PARTIAL / MISSING / FETCH-FAIL per finding.
import json, re, sys, subprocess, hashlib, html, os, unicodedata
D = '/tmp/claude-0/s/938014850218/scratchpad/verify'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
def norm(s):
    s = unicodedata.normalize('NFKC', html.unescape(s)).lower()
    s = re.sub(r'[‘’“”«»"\'`´]', '', s)
    s = re.sub(r'[‐-―\-]', '-', s)
    return re.sub(r'\s+', ' ', s).strip()
def fetch(url):
    f = os.path.join(D, hashlib.md5(url.encode()).hexdigest() + '.html')
    if not os.path.exists(f) or os.path.getsize(f) < 500:
        subprocess.run(['curl', '-sS', '-L', '-A', UA, '--compressed', '--max-time', '40', '-o', f, url], capture_output=True)
    try:
        raw = open(f, 'rb').read()
    except Exception:
        return None
    if url.lower().endswith('.pdf') or raw[:4] == b'%PDF':
        r = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True)
        return r.stdout.decode('utf-8', 'ignore')
    for enc in ('utf-8', 'cp1251', 'latin-1'):
        try:
            t = raw.decode(enc); break
        except Exception:
            continue
    t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t)
    return re.sub(r'<[^>]+>', ' ', t)
fs = json.load(open(sys.argv[1]))
fs = fs.get('findings', fs) if isinstance(fs, dict) else fs
for x in fs:
    t = fetch(x['url'])
    q = norm(x['quote'])
    if not t or len(t) < 300:
        st = 'FETCH-FAIL'
    else:
        T = norm(t)
        if q[:80] in T or q in T: st = 'OK'
        else:
            parts = [p for p in re.split(r'[.;:!?…]|\.\.\.', q) if len(p.strip()) > 25]
            hit = sum(1 for p in parts if p.strip() in T)
            st = f'PARTIAL {hit}/{len(parts)}' if hit else 'MISSING'
            if parts and hit == len(parts): st = 'OK'
    x['_check'] = st
    print(f"{st:12} {x['listing_id']:12} {x['year']} {x['url'][:90]}")
json.dump(fs, open(sys.argv[1].replace('.json', '-checked.json'), 'w'), ensure_ascii=False, indent=1)
