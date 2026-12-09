# Batch mk-01 (Dec 9): Merkos L'Inyonei Chinuch's printed school directories ("Founded YYYY" per school; editions
# 2011-12, 2017-18, 2019-20, 2022-23, 2023-24 on chinuchoffice.org), matched by parse.py and match.py, each match read
# by hand. Only listings with no year or a weak one, a sure match and editions agreeing; MEDIUM (Merkos's record, as
# the Rebbe's Impact's are).
import json, sys, collections
sys.path.insert(0, 'work/founding-years/world')
from common import e, listed, dump
M = json.load(open(sys.argv[1]))['matches']
F = "(the PDF read Dec 9, the entry checked)"
def dirnote(i, extra=''):
    ms = M[i]; yrs = collections.Counter(m['year'] for m in ms)
    eds = '; '.join(f"{m['ed']}: {m['year']}" for m in ms)
    return (f"Merkos L'Inyonei Chinuch's 'Directory: Chabad Educational Institutions' ({ms[0]['url']} and the other "
            f"editions) {F}: the entry '{' / '.join(ms[0]['entry'][:3])}' gives Founded {yrs.most_common(1)[0][0]} "
            f"(editions: {eds}). {extra}{listed(i)} MEDIUM (Merkos's record).")
PICK = {'268517': 2000, '409084': 1980, '421156': 1980, '2567221': 1996, '118912': 1998, '118649': 1997,
        '1422814': 2006, 'extra-us-cincinnati-yeshivas-lubavitch': 2022}
EXTRA = {'2567221': "One edition says 1997. ", '118912': "One edition says 1999. "}
B = dict(e(i, y, 'stated', M[i][0]['url'], 'medium', dirnote(i, EXTRA.get(i, ''))) for i, y in PICK.items())
dump(B, 'work/founding-years/batches/mk-01.json')
