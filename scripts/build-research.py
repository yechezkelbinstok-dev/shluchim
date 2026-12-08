#!/usr/bin/env python3
"""Builds web/data/research.json and web/data/research-notes.json, the data of web/research.html: the founding-years
research at a glance (owner, Dec 8: "some sort of visualization to see, what's researched, what's not, what has a date
... What the source is, viewing the sources").

Every listing of the main map (web/data/centers.geojson) but the mushrooms and the kicked-off, joined with its entry in
data/founding-years.json. Its status is the entry's confidence (high, medium, low, range, open, fallback) or 'none' (no
entry yet). Left out of the counts, as in work/founding-years/progress.py, but still shown: mikvahs ('mikvah') and the
Crown Heights listings the owner chose not to research ('skip'). The notes go in their own file, read only when a
listing is opened. Rerun after any change to data/founding-years.json:  python3 -I scripts/build-research.py
"""
import json, os, datetime

ROOT = os.getcwd()
CENTERS = os.path.join(ROOT, 'web/data/centers.geojson')
SHETACHIM = os.path.join(ROOT, 'web/data/shetachim.json')
YEARS = os.path.join(ROOT, 'data/founding-years.json')
OUT = os.path.join(ROOT, 'web/data/research.json')
NOTES = os.path.join(ROOT, 'web/data/research-notes.json')


def is_mikvah(c):
    return (c.get('type') or '').lower().startswith('mik') or 'mikv' in (c.get('name') or '').lower()


def director(c):
    ppl = [p for p in c.get('personnel') or [] if not p.get('isDeceased')]
    ppl.sort(key=lambda p: (not p.get('isDirector'), (p.get('title') or '') != 'Rabbi'))
    p = ppl[0] if ppl else None
    return f"{p.get('title') or ''} {p.get('firstName') or ''} {p.get('lastName') or ''}".strip() if p else ''


def main():
    g = json.load(open(CENTERS, encoding='utf-8'))
    fy = json.load(open(YEARS, encoding='utf-8'))['centers']
    sh = {s['id']: s for s in json.load(open(SHETACHIM, encoding='utf-8'))['shetachim']}
    rows, notes, seen = [], {}, set()
    for f in g['features']:
        p = f['properties']
        lon, lat = f['geometry']['coordinates']
        piece_sid = (p.get('piece') or ':').split(':')[-1]
        for c in p.get('centers') or []:
            if c.get('mushroom') or c.get('formerly'):
                continue
            i = str(c['id'])
            if i in seen:
                continue
            seen.add(i)
            e = fy.get(i) or {}
            sid = e.get('shetach') or piece_sid or ''
            kind = 'mikvah' if is_mikvah(c) else ('skip' if sid == 'crown-heights' and not e else '')
            status = e.get('confidence') or 'none'
            # [id, name, city, shetach, country, lat, lon, year, hebrewYear, date, status, how, source, by, after,
            #  director, kind, type]
            rows.append([i, c.get('name') or '', c.get('city') or '', sid, p.get('country') or '', round(lat, 4),
                         round(lon, 4), e.get('year'), e.get('hebrewYear'), e.get('date') or e.get('season') or '',
                         status, e.get('how') or '', e.get('source') or '', e.get('by'), e.get('after'), director(c),
                         kind, c.get('type') or ''])
            if e:
                n = {'note': e.get('note') or ''}
                for k in ('earlier', 'lead', 'listed', 'hebrewDate', 'people'):
                    if e.get(k):
                        n[k] = e[k]
                notes[i] = n
    shetachim = {k: {'name': s.get('name'), 'head': s.get('headShliach') or ''} for k, s in sh.items()}
    out = {'generated': datetime.date.today().isoformat(), 'shetachim': shetachim, 'rows': rows}
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(notes, open(NOTES, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f"{len(rows)} listings, {len(notes)} with an entry; {os.path.getsize(OUT) // 1024} KB + notes "
          f"{os.path.getsize(NOTES) // 1024} KB")


if __name__ == '__main__':
    main()
