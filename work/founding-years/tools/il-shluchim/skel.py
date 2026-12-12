import re, unicodedata
asc = lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
def skel(s):
    s = re.sub(r'[^a-z]', '', asc(s))
    for a, b in (('sch', 's'), ('tz', 'z'), ('ts', 'z'), ('ch', 'h'), ('kh', 'h'), ('ck', 'k'), ('sh', 's'), ('w', 'v'), ('ph', 'f'), ('c', 'k'), ('q', 'k'), ('j', 'y'), ('x', 'ks')):
        s = s.replace(a, b)
    s = re.sub(r'[aeiouy]', '', s); return re.sub(r'(.)\1+', r'\1', s)
def couple(t):
    parts = re.split(r'\s*&\s*', t); last = parts[-1].split()[-1] if parts[-1].split() else ''
    return (parts[0].strip() if parts[0].split() else ''), last
