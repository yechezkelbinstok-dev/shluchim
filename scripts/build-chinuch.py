#!/usr/bin/env python3
"""web/data/chinuch.json: the main map's chinuch places, drawn in purple as the growth map draws them.

Run after scripts/build-growth.py (it reads web/data/growth-world.json for the years, and web/data/centers.geojson):

    python3 -I scripts/build-chinuch.py

A place (the main map's dot: its centers at one address) is chinuch (a school, a yeshiva, a cheder, a preschool, a
kollel, a seminary) when its oldest center there is, by chabad.org's type, or by its name where it has no type; and a
place that a yeshiva or school of the history is (data/history-records.json, drawn at that place). The same rule as
web/growth.html's isEduRow and its m.hd.edu: keep the two in step. The main map draws a dot purple when any of its
centers is listed here (owner, Dec 24: "Make chinuch moisdois purple also on the main map").
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORLD = os.path.join(ROOT, 'web/data/growth-world.json')
CENTERS = os.path.join(ROOT, 'web/data/centers.geojson')
OUT = os.path.join(ROOT, 'web/data/chinuch.json')

EDU_TYPE = re.compile(r'School|Yeshiv|Cheder|Seminary|Semichah|Hebrew High|Kollel|Preschool')
EDU_NAME = re.compile(r'Yeshiv|Jeshiv|Cheder|Heder|Talmud Tor|Rivk[ah]|Mesivt|Tomchei|Temimim|School|Schule|Academy|Seminar|'
                      r'Kollel|Kolel|Kindergar|Creche|Crèche|Ohr Menachem|Oholei|Lev Tmimim', re.I)
NOT_EDU_NAME = re.compile(r'^(Chabad (of|on|at)|Camp|C-teens)|Shul|Law School|Academic College|Summer Camp|Tiferet Z', re.I)
EDU_BY_HAND = {'119602', '117831', '117752', '998343', '117769', '119608', '119943'}
NOT_EDU_BY_HAND = {'4443863', '465934', '119619', '7125662', '118186'}  # (and Jewish Educational Media, typed a preschool)


def is_edu(r):
    rid, name, kind = str(r[0]), r[1] or '', r[2] or ''
    if rid in NOT_EDU_BY_HAND:
        return False
    if rid in EDU_BY_HAND:
        return True
    return bool((EDU_TYPE.search(kind) if kind else EDU_NAME.search(name)) and not NOT_EDU_NAME.search(name))


def main():
    g = json.load(open(WORLD, encoding='utf-8'))
    dots, rows, hk = g['dots'], g['listings'], g['historyKeys']
    year = {str(r[0]): r[4] for r in rows}
    # (the growth map's places that a yeshiva or school of the history is)
    hd, f = hk.index('hd'), hk.index('f')
    by_history = {str(rows[j][0]) for m in g['history'] if m[hd] is not None and m[hd] >= 0 and 'e' in (m[f] or '')
                  for j in dots[m[hd]][6]}
    # (the main map's own dots, its centers at one address, mushrooms and the kicked off left out as the page leaves them
    # out of the colour: by the oldest there, a center with no year counting only where none there has one)
    centers = json.load(open(CENTERS, encoding='utf-8'))['features']
    ids, places = set(), 0
    for ft in centers:
        here = [c for c in ft['properties']['centers'] if not c.get('mushroom') and not c.get('formerly')]
        dated = [c for c in here if year.get(str(c['id']))]
        y0 = min(year[str(c['id'])] for c in dated) if dated else None
        oldest = [c for c in dated if year[str(c['id'])] == y0] if dated else here
        if any(is_edu([c['id'], c.get('name'), c.get('type')]) for c in oldest) or any(str(c['id']) in by_history for c in here):
            places += 1
            ids.update(str(c['id']) for c in here)
    ids = sorted(ids, key=lambda x: (len(x), x))
    out = {'about': 'Built by scripts/build-chinuch.py from web/data/centers.geojson and web/data/growth-world.json (the '
                    'years): the centers at the main map\'s places that are chinuch (a school, a yeshiva, a cheder, a '
                    'preschool, a kollel, a seminary, by the oldest there), drawn purple as on the growth map.',
           'ids': ids}
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
        fh.write('\n')
    print(f'{places} of {len(centers)} places chinuch, {len(ids)} centers; {os.path.getsize(OUT) // 1024} KB', file=sys.stderr)


if __name__ == '__main__':
    main()
