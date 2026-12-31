#!/bin/sh
# The families, start to end (about 30 s; "fast" skips reading Chabadpedia again): web/data/family.json, family-map.json.
# Needs /home/user/chabadpedia (private repo). Its working files go to work/family, which isn't committed.
cd "$(dirname "$0")"; export PYTHONHASHSEED=0 FAM="${FAM:-$(cd ../.. && pwd)/work/family}"; mkdir -p "$FAM"; set -e
[ "$1" = fast ] || { python3 -s parse.py >"$FAM/p.log"; python3 -s graph.py >"$FAM/g.log"; }
python3 -s match.py 3 >"$FAM/m.log"; python3 -s apply.py >"$FAM/a.log"; python3 -s tree.py >"$FAM/t.log"
python3 -s fixtree.py >"$FAM/fx.log"; python3 -s wives.py >"$FAM/w.log"; python3 -s charts.py >"$FAM/c.log"; python3 -s own.py >"$FAM/o.log"; python3 -s keep2.py >"$FAM/k.log"; python3 -s export.py >"$FAM/e.log"; python3 -s check.py
