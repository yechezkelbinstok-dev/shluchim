# For listings in a set (argv: scratch dir, then 'undated' or 'weak' and a country list), show Lechaim candidates in
# the listing's city whose sentence names the same kind of place.
import json, re, sys, collections
D = sys.argv[1]; mode = sys.argv[2]; countries = set(sys.argv[3].split(','))
cand = json.load(open(f'{D}/candidates.json'))
C = json.load(open('data/founding-years.json'))['centers']
G = json.load(open('web/data/centers.geojson'))
KIND = [  # (English words in a listing's name/type, Russian words in the sentence)
 (r'kindergarten|preschool|gan\b|day care|nursery', r'детск[а-я]* сад|садик'),
 (r'sunday school', r'воскресн[а-я]* школ'),
 (r'school|cheder|gymnas|lyceum|high school', r'школ|лице|гимнази|хедер'),
 (r'yeshiva|kollel', r'ешив|колел'),
 (r'camp', r'лагер|мах[ае]н'),
 (r'soup kitchen|kitchen', r'столов|бесплатн[а-я]* (обед|питан)|благотворительн[а-я]* столов'),
 (r'mikva', r'микв'),
 (r'synagogue|shul|beit hakneset', r'синагог'),
 (r'youth|club|teen|student|hillel', r'молод[её]жн|клуб|студент'),
 (r'kashrut|kosher', r'кашрут|кошерн'),
 (r'cemetery', r'кладбищ'),
 (r'ghetto|prisoner', r'гетто|узник'),
 (r'publish|newspaper|web site|magazine', r'издательств|газет|сайт|журнал'),
 (r'community|center|centre|beit chabad|chabad house|jewish community|lubavitch|chabad', r'общин|центр|Бейт[ -]Хабад|Хабад|раввин'),
]
seen = {}
for f in G['features']:
    if f['properties']['country'] not in countries: continue
    for c in f['properties']['centers']:
        v = C.get(c['id']) or {}
        conf = v.get('confidence', 'none')
        if mode == 'undated' and v.get('year'): continue
        if mode == "weak" and (conf == "high" or not v.get("year")): continue
        name = f"{c.get('name')} {c.get('type') or ''}"
        kinds = [ru for en, ru in KIND if re.search(en, name, re.I)][:2] or [KIND[-1][1]]
        hits = [x for x in cand if x['city'] == c.get('city') and any(re.search(k, x['s'], re.I) for k in kinds)]
        print(f"\n## {c['id']} | {c.get('name')} | {c.get('city')} | {conf} {v.get('year') or ''} | {len(hits)} hits")
        shown = set()
        for x in sorted(hits, key=lambda x: int(x['issue']))[:6]:
            if x['s'][:80] in shown: continue
            shown.add(x['s'][:80]); print(f"  [{x['issue']} {x['month']}] {x['s'][:330]}")
