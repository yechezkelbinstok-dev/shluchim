# Merkos L'Inyonei Chinuch's printed directories of Chabad schools ("Directory: Chabad Educational Institutions in the
# English-speaking world", chinuchoffice.org) give "Founded YYYY" for most schools and preschools. Parse each edition's
# text (pdftotext, reading order) into entries: the block with the Founded line, plus the block before it when that
# one starts with contact lines only.
#   python3 parse.py <dir with d1.txt..d5.txt> > entries.json
import json, re, sys
D = sys.argv[1]
ED = {'d5': '2011-12 (elementary)', 'd1': '2017-18', 'd3': '2019-20', 'd4': '2022-23', 'd2': '2023-24'}
URL = {'d1': 'https://www.chinuchoffice.org/media/pdf/997/vFfh9976117.pdf',
       'd3': 'https://www.chinuchoffice.org/media/pdf/1114/WRqC11144199.pdf',
       'd4': 'https://www.chinuchoffice.org/media/pdf/1212/cMjj12129302.pdf',
       'd2': 'https://www.chinuchoffice.org/media/pdf/1267/szkh12671837.pdf',
       'd5': 'http://www.chinuchoffice.org/media/pdf/351/xhic3515619.pdf'}
FOUND = re.compile(r'^\s*Founded:?\s*((?:19|20)\d\d)\b', re.I)
CONTACT = re.compile(r'^\s*(Phone|Fax|Email|E-mail|Website|P:|F:|E:|W:|www\.|Tel)', re.I)
out = []
for k in ED:
    lines = open(f'{D}/{k}.txt', encoding='utf-8', errors='ignore').read().replace('\f', '\n').split('\n')
    blocks, cur = [], []
    for l in lines:
        if l.strip():
            cur.append(l.strip())
        elif cur:
            blocks.append(cur); cur = []
    if cur: blocks.append(cur)
    for bi, b in enumerate(blocks):
        for li, l in enumerate(b):
            m = FOUND.match(l)
            if not m: continue
            ent = b[:li + 1]
            j = bi
            while ent and CONTACT.match(ent[0]) and j > 0:
                j -= 1; ent = blocks[j] + ent
            # the entry starts after an earlier Founded line in the same run
            for x in range(len(ent) - 2, -1, -1):
                if FOUND.match(ent[x]):
                    ent = ent[x + 1:]; break
            out.append({'ed': k, 'edition': ED[k], 'url': URL[k], 'year': int(m.group(1)), 'text': ent})
json.dump(out, sys.stdout, ensure_ascii=False, indent=0)
