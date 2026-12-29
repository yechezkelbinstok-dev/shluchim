#!/usr/bin/env python3
"""web/data/chinuch.json: the main map's chinuch places, drawn in purple as the growth map draws them.

Run after scripts/build-growth.py (it reads web/data/growth-world.json for the years, and web/data/centers.geojson):

    python3 -I scripts/build-chinuch.py

A place (the main map's dot: its centers at one address) is chinuch when any center there is a school, a yeshiva, a
cheder, a preschool, a kollel or a seminary, by chabad.org's type, or by its name where it has no type (owner, Dec 24:
"Every single chinuch moisid should be purple"); and a place that a yeshiva or school of the history is (data/history-records.json, drawn at that place). The same rule as
web/growth.html's isEduRow and its m.hd.edu: keep the two in step. The main map draws a dot purple when any of its
centers is listed here (owner, Dec 24: "Make chinuch moisdois purple also on the main map").

A place with a Chabad house is purple only when its chinuch outnumbers its Chabad houses (owner, Dec 29, of the
Tri-Valley's Chabad house and its cheder: "the main thing over here is the center. If it's just one thing or two things
that are both chinuch, then that's fine. But the main thing's the Chabad house here"). Its shuls, camps, mikvaos and the
rest count for neither. A listing typed as a Chabad house whose name is a school's ("Yeshivas Tomchei Tmimim", typed a
community center) counts as chinuch.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORLD = os.path.join(ROOT, 'web/data/growth-world.json')
CENTERS = os.path.join(ROOT, 'web/data/centers.geojson')
OUT = os.path.join(ROOT, 'web/data/chinuch.json')

EDU_TYPE = re.compile(r'School|Yeshiv|Mesivta|Beis Medrash|Cheder|Seminary|Semichah|Hebrew High|Kollel|Preschool')
EDU_NAME = re.compile(r'Yeshiv|Jeshiv|Ieshiv|Cheder|Heder|Talmud Tor|Rivk[ah]|Mesivt|Tomchei|Temimim|School|Schule|Academy|Seminar|'
                      r'Kollel|Kolel|Kindergar|Creche|Crèche|Ohr Menachem|Oholei|Lev Tmimim', re.I)
NOT_EDU_NAME = re.compile(r'^(Chabad (of|on|at)|Camp|C-teens|Mikv)|Shul|Law School|Academic College|Summer Camp|Tiferet Z', re.I)
# (and kollelim typed a shul or a community center: Elad, Vienna, Panama; Rechovot's Mosdos Chinuch Chabad; Machon Chaya
# Mushka, the women's seminary in Jerusalem, typed adult education; Ganei Chabad, Beit Shemesh's preschools)
EDU_BY_HAND = {'119602', '117831', '117752', '998343', '117769', '119608', '119943', '1150876', '3369562', '5604369', '118428',
               '119030', '5071180'}
# (and Jewish Educational Media, typed a preschool; the Shaloh yeshiva camp; Torat Chabad Lebenei Hayeshivot, a publisher)
NOT_EDU_BY_HAND = {'4443863', '465934', '119619', '7125662', '118186', '119804', '761582'}


def is_edu(r):
    rid, name, kind = str(r[0]), r[1] or '', r[2] or ''
    if rid in NOT_EDU_BY_HAND:
        return False
    if rid in EDU_BY_HAND:
        return True
    return bool((EDU_TYPE.search(kind) if kind else EDU_NAME.search(name)) and not NOT_EDU_NAME.search(name))


# chabad.org's types for a Chabad house, the place's outreach centre
HOUSE_TYPE = {'Chabad House', 'Campus Chabad House', 'Jewish Community Center', 'Russian Jewry Center', 'Israeli Center'}
# (a school's name, under a Chabad house's type: the plain words only, not "Ohr Menachem" and the like)
SCHOOL_NAME = re.compile(r'Yeshiv|Jeshiv|Tomchei|Temimim|Mesivt|Cheder|School|Schule|Academy|Seminar|Kollel|Kolel', re.I)


def edu_listing(c):
    """A listing that is chinuch itself: by its type (or name, with none), or a school's name under a Chabad house's type."""
    name, kind = c.get('name') or '', c.get('type') or ''
    if is_edu([c['id'], name, kind]):
        return True
    return kind in HOUSE_TYPE and str(c['id']) not in NOT_EDU_BY_HAND and bool(SCHOOL_NAME.search(name)) and not NOT_EDU_NAME.search(name)


def main():
    g = json.load(open(WORLD, encoding='utf-8'))
    dots, rows, hk = g['dots'], g['listings'], g['historyKeys']
    # (the growth map's places that a yeshiva or school of the history is)
    hd, f = hk.index('hd'), hk.index('f')
    by_history = {str(rows[j][0]) for m in g['history'] if m[hd] is not None and m[hd] >= 0 and 'e' in (m[f] or '')
                  for j in dots[m[hd]][6]}
    # (the main map's own dots, its centers at one address, mushrooms and the kicked off left out as the page leaves them
    # out of the colour: purple when any of them is chinuch, owner, Dec 24: "Every single chinuch moisid should be purple")
    centers = json.load(open(CENTERS, encoding='utf-8'))['features']
    ids, places = set(), 0
    for ft in centers:
        here = [c for c in ft['properties']['centers'] if not c.get('mushroom') and not c.get('formerly')]
        if not here:
            continue
        edu = sum(edu_listing(c) for c in here)
        houses = sum((c.get('type') or '') in HOUSE_TYPE and not edu_listing(c) for c in here)
        # (a place of the history's yeshivos or schools with neither a school nor a Chabad house listed: purple, as before)
        if edu > houses or (not edu and not houses and any(str(c['id']) in by_history for c in here)):
            places += 1
            ids.update(str(c['id']) for c in here)
    ids = sorted(ids, key=lambda x: (len(x), x))
    out = {'about': 'Built by scripts/build-chinuch.py from web/data/centers.geojson and web/data/growth-world.json (the '
                    'history\'s places): the centers at the main map\'s places that are chinuch (a school, a yeshiva, a cheder, a '
                    'preschool, a kollel, a seminary) where they outnumber its Chabad houses, drawn purple.',
           'ids': ids}
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
        fh.write('\n')
    print(f'{places} of {len(centers)} places chinuch, {len(ids)} centers; {os.path.getsize(OUT) // 1024} KB', file=sys.stderr)


if __name__ == '__main__':
    main()
