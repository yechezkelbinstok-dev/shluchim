#!/usr/bin/env python3
"""web/data/head-ages.json, for the main map's cards: from data/head-ages.json (the heads' birth dates and their sources),
each head's earliest and latest possible birth date, by shetach and sub-shetach id."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(ROOT, 'data/head-ages.json')))
out = {'shetachim': {}, 'subs': {}}
for r in src['heads']:
    out['shetachim' if r['kind'] == 'shetach' else 'subs'].setdefault(r['id'], []).append([r['name'], r['from'], r['to']])
path = os.path.join(ROOT, 'web/data/head-ages.json')
json.dump(out, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print(f"web/data/head-ages.json: {len(src['heads'])} heads, {os.path.getsize(path)} bytes")
