#!/bin/sh
# The families, start to end (about two minutes; "fast" skips reading Chabadpedia again): web/data/family.json, family-map.json, people/.
# Needs /home/user/chabadpedia (private repo). Its working files go to work/family, which isn't committed.
cd "$(dirname "$0")"; export PYTHONHASHSEED=0 FAM="${FAM:-$(cd ../.. && pwd)/work/family}"; mkdir -p "$FAM"; set -e
[ "$1" = fast ] || { python3 -s parse.py >"$FAM/p.log"; python3 -s graph.py >"$FAM/g.log"; python3 -s box.py >"$FAM/x.log"; }
python3 -s match.py 3 >"$FAM/m.log"; python3 -s apply.py >"$FAM/a.log"; python3 -s tree.py >"$FAM/t.log"
python3 -s fixtree.py >"$FAM/fx.log"; python3 -s wives.py >"$FAM/w.log"; python3 -s charts.py >"$FAM/c.log"; python3 -s own.py >"$FAM/o.log"; python3 -s both.py >"$FAM/b.log"
NOSAME=1 python3 -s keep2.py >"$FAM/k1.log"; NOSAME=1 python3 -s export.py >"$FAM/e1.log"; python3 -s twice.py >"$FAM/tw.log"   # (a first pass, to find who stands on it twice)
NOLCH=1 python3 -s keep2.py >"$FAM/k2.log"; NOLCH=1 python3 -s export.py >"$FAM/e2.log"; python3 -s lchaim.py >"$FAM/lc.log"   # (a second, for the l'chaims to be matched to)
python3 -s keep2.py >"$FAM/k.log"; python3 -s export.py >"$FAM/e.log"
python3 -s bio.py >"$FAM/bio.log"; python3 -s info.py >"$FAM/info.log"; python3 -s wed.py >"$FAM/wed.log"; python3 -s tsh.py >"$FAM/tsh.log"; python3 -s geni.py >"$FAM/geni.log"; python3 -s gezh.py >"$FAM/gezh.log"; python3 -s check.py   # (each one's profile: web/data/people)
