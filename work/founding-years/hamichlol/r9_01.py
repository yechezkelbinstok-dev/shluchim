# Batch r9-01 (Dec 10): one more undated listing dated from the news (owner: "most efficiently find undated ones and
# date them"). Read with a plain fetch.
#   python3 -I work/founding-years/hamichlol/r9_01.py  -> work/founding-years/batches/r9-01.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, who, listed, dump

B = dict([
    e('6763970', 2006, 'anniversary', 'https://www.ynetnews.com/jewish-world/article/3522522', 'medium',
      "Ynet News, 23 Mar 2008, 'Jewish learning returns to Europe' (read Dec 10 with a plain fetch, its datePublished "
      "2008-03-23): 'Two years ago, however, European rabbis decided to fight back against growing assimilation and "
      "alienation in European Jewish communities by establishing the European Jewish Study Network in Brussels', with "
      "its chairman Rabbi Sholom Liberow ('we started off by holding video-conference lessons for smaller Jewish "
      "communities'). So about 2006. " + listed('6763970') + " MEDIUM ('two years ago' in a dated article).",
      [who('Rabbi Sholom Liberow', 'chairman')]),
])

if __name__ == '__main__':
    dump(B, 'work/founding-years/batches/r9-01.json')
