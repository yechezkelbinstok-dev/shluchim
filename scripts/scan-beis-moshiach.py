# Scan the Beis Moshiach (English) archive for sentences that date the start of a Chabad house we list.
# Input: .cache/beis-moshiach/search.html, the site's own search page (https://beismoshiach.org/search), which carries
# the whole archive (about 3,500 articles, 2001-2026, full text) as one gzipped JSON payload.
# Output: data/sources/beis-moshiach-candidates.json: each sentence with a year (or "N years") and a start word, in an
# article that names the city of one of our listings; USED records, by hand, what was applied (Dec 7, 2026).
import json, re, collections, base64, gzip, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(R + '/.cache/beis-moshiach/search.html', encoding='utf-8').read()
DB = json.loads(gzip.decompress(base64.b64decode(re.search(r'<script id="payload"[^>]*>(.*?)</script>', h, re.S).group(1).strip())))
g = json.load(open(R + '/web/data/centers.geojson'))
C=[c for f in g['features'] for c in f['properties']['centers']]
def low(s): return re.sub(r"[’'`]","",s.lower())
city=collections.defaultdict(set)
for c in C:
    k=low((c.get('city') or '').split(',')[0].strip())
    if len(k.replace(' ',''))>=4: city[k].add(c['id'])
AL={'tzfas':'safed','tzfat':'safed','yerushalayim':'jerusalem','beer sheva':'beer sheva','beersheva':'beer sheva','lud':'lod','teveria':'tiberias','chevron':'hebron',
 'natzrat illit':'nof hagalil','natzeres illit':'nof hagalil','nazareth illit':'nof hagalil','rishon letziyon':'rishon lezion','rishon ltziyon':'rishon lezion',
 'rishon lezion':'rishon lezion','petach tikva':'petach tikva','petach tikvah':'petach tikva','hertzliya':'herzliya','rechovot':'rehovot','tirat hacarmel':'tirat carmel',
 'maalot':'maalot-tarshiha','nachalat har chabad':'kiryat malachi','mevaseret':'mevaseret zion','beitar':'beitar illit','tzfas':'safed','kiryat shmona':'kiryat shmona'}
for a,b in AL.items():
    if b in city: city[a]=city[b]
BAD={'media','reading','surprise','sharon','goodyear','tours','destin','essen','andes','porto','orsha','motza','porat','almon','ewing','acton','globe','normal','hope','paradise','commerce','union','liberty','victoria','florence','marion','aurora','eden','mission','independence','monroe','manchester','franklin','sandr','york','lincoln','jackson','salem','dover','orange','auburn','hudson','alexandria','richmond','jericho','bethlehem','hebron','canaan','goshen','shiloh','lebanon','cairo','athens','rome','vienna','berlin','moscow','paris','london','brooklyn','new york','kfar chabad','crown heights','tashkent','samarkand','montreal'}
keys=[k for k in city if k not in BAD]
PL=re.compile(r'\b('+'|'.join(re.escape(k).replace(r'\ ',r"[\s\-]+") for k in sorted(keys,key=len,reverse=True))+r')\b')
YR=re.compile(r"\b(19[4-9]\d|20[0-2]\d|57[0-8]\d)\b")
CNT=re.compile(r"\b(\d{1,2}|ten|fifteen|twenty|twenty-five|thirty|thirty-five|forty|forty-five|fifty)\s+years\b",re.I)
ST=re.compile(r"\b(opened|founded|established|arrived|moved|came to|went on shlichus|on shlichus to|on shlichus in|settled|set up|began|started|launched|sent (?:him|them|us) to|has been|have been|since|ago)\b",re.I)
out=[]
for r in DB:
    b=r.get('b') or ''
    S=re.split(r'(?<=[.!?”"])\s+',b)
    for i,s in enumerate(S):
        if len(s)>600 or not (YR.search(s) or CNT.search(s)) or not ST.search(s): continue
        w=' '.join(S[max(0,i-1):i+1])
        hit={m.group(1) for m in PL.finditer(low(w))}
        if hit: out.append(dict(u=r.get('u'),t=r['t'],d=r.get('d'),s=s.strip(),prev=S[i-1].strip() if i else '',places=sorted(re.sub(r'[\s\-]+',' ',h) for h in hit)))
USED = {  # article url: [(listing id, what was done)]
 'articles/and-avrohom-went-to-beer-sheva.html': [('118036', "Beit Mashiach Be'er Sheva 1976 -> 1975 (5 Teves 5736), now MEDIUM")],
 'articles/the-sound-of-torah-in-beer-sheva.html': [('1330598', "Yeshivas Chabad Be'er Sheva: new, 2002 (5762)")],
 'articles/and-i-return-in-peace-to-my-fathers-house-770.html': [('118056', 'Dimona 1986 confirmed (Av 5746), now HIGH')],
 'articles/the-extraordinary-growth-of-chabad-in-beit-shemesh.html': [('118039', 'Beit Shemesh 1987 confirmed (Simchas Torah 5748), now HIGH')],
 'articles/erroneous-citation.html': [('118060', 'Herzliya: new, 1984 ("33 years ago" in 2017)')],
 'articles/by-divine-providence.html': [('118155', 'Rosh Pina 1987: LOW -> MEDIUM')],
 'articles/the-chassidic-revolution.html': [('118162', 'Ramat Gan (Gal): new, 1983 ("33 years ago" in 2016)')],
 'articles/the-six-stolen-sifrei-torah-were-returned.html': [('119511', 'Kollel Tzemach Tzedek, Safed 1973 confirmed (Elul 5733), now HIGH')],
 'articles/have-you-met-r-tanchum-yet.html': [('118006', 'Kiryat Chabad Safed 1973 confirmed (summer 5733), now HIGH')],
 'articles/the-youthful-elderly-chassid.html': [('119334', 'Tomchei Tmimim Kiryat Gat: new, 1959 (began building 5719), MEDIUM')],
 'articles/the-chassid-who-battled-and-emerged-victorious.html': [('119042', 'Chabad shul Kiryat Matersdorf: new, about 1980, LOW')],
 'articles/chevron-is-ours.html': [('118582', 'note'), ('118146', 'note')],
 'articles/from-middle-america-to-shlichus-in-central-israel.html': [('118260', 'note')],
 'articles/a-single-soldier-cant-do-it-alone.html': [('118156', 'note')],
 'articles/chabad-empire-in-kazakhstan.html': [('4936718', 'Almaty (Cohen): new, 1994 (Av 5754)')],
 'articles/the-rebbetzin-gently-promised-the-bachur-i-will-speak-with-m.html': [('extra-us-cincinnati-yeshiva-gedolah', 'not used: that 5737 yeshiva closed a few years later (owner); today\'s is a later start')],
 'articles/russian-jewish-revival-in-the-center-of-german-enlightenment.html': [('118458', 'Kaliningrad 1998 confirmed, now HIGH')],
 'articles/seasonal-shluchim.html': [('extra-india-kasol', 'Kasol: new, 2004 (5764)')],
 'articles/jewish-revolution-in-volgograd.html': [('118456', 'Volgograd 1998 -> 1996 (5756), HIGH')],
 'articles/marketing-judaism-in-the-biggest-market-in-the-world.html': [('765255', 'Yiwu 2002 -> 2007 (Elul 5767), MEDIUM')],
 'articles/the-rebbes-covert-operative.html': [('427615', 'Cheider Amsterdam: new, 1974 (Tishrei 5735)')],
 'articles/the-clear-waters-of-the-caribbean-are-now-clearer.html': [('5274820', 'Bocas del Toro: earliest report 2020 -> 2019')],
 'articles/chabad-victory-in-kostroma.html': [('118303', 'not used: its "arrived in Kostroma in the winter of 5753" clashes with the same article (his family made aliya that winter, when he was a boy)')],
}
for o in out:
    if o['u'] in USED: o['used'] = USED[o['u']]
json.dump(dict(about="Beis Moshiach (English) archive, beismoshiach.org: sentences dating a start, in articles naming a city we list. A lead list, not checked one by one except where 'used' says so.", items=out),
          open(R + '/data/sources/beis-moshiach-candidates.json', 'w'), ensure_ascii=False, indent=0)
print(len(out), 'sentences in', len({o['u'] for o in out}), 'articles;', sum(1 for o in out if 'used' in o), 'from articles used')
