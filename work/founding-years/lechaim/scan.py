# Scan Lechaim's archive news pages (FJC news, "Возрождение", "Хроника", 1999-2014) for openings in the cities of our
# FSU listings. Input: the pages saved by fetch (scratch dir given as argv[1]). Output: candidates.json (city, issue, sentence).
import json, re, html, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from cities import RU
D = sys.argv[1]
T = json.load(open(f'{D}/toc.json'))
MON = dict(январь=1, февраль=2, март=3, апрель=4, май=5, июнь=6, июль=7, август=8, сентябрь=9, октябрь=10, ноябрь=11, декабрь=12)
def dec(b):
    for e in ('utf-8', 'cp1251'):
        try: return b.decode(e)
        except Exception: pass
    return b.decode('cp1251', 'ignore')
OPEN = re.compile(r'открыл|открыт|открывает|открытие|первый звонок|торжественн|заложен|закладк|освящ|начал[аио]? (свою )?работ|появил|приехал|прибыл|назначен|основан|создан|организован|начал[аио]? действовать|вселил|переехал|новоселье|ханукат а-?баит|хануккат', re.I)
CITY = {k: re.compile(v) for k, v in RU.items()}
out = []
for f in sorted(glob.glob(f'{D}/p/*')):
    n = os.path.basename(f).split('_')[0]
    mon = T['months'].get(n)
    t = dec(open(f, 'rb').read())
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S | re.I)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    sents = re.split(r'(?<=[.!?»])\s+(?=[А-ЯЁ«])', t)
    for i, s in enumerate(sents):
        if not OPEN.search(s): continue
        ctx = ' '.join(sents[max(0, i - 1): i + 2])
        for city, rx in CITY.items():
            if rx.search(s) or (rx.search(sents[i - 1]) if i else False):
                out.append(dict(issue=n, month=mon, page=os.path.basename(f), city=city, s=s[:600], ctx=ctx[:1200]))
json.dump(out, open(f'{D}/candidates.json', 'w'), ensure_ascii=False, indent=0)
import collections
print(len(out), collections.Counter(o['city'] for o in out).most_common(40))
