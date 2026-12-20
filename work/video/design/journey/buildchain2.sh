#!/bin/bash
# build one or more pieces in the working folder and run the checks: draw check, caption speed, last names
# (kept in the repo: the working folder is not kept between sessions)
W=${W:-/tmp/claude-0/s/744041121381/scratchpad/jw/design}; cd $W; export NODE_PATH=$(npm root -g)
for c in "$@"; do
  echo "== $c"; CAMDBG=1 timeout 2500 python3 -I journey.py $c > out/build_$c.log 2>&1; echo "exit $?"
  grep "others:" out/build_$c.log | sort -u
  rm -f out/drawcheck_$c.txt; CLIP=$c timeout 900 node drawcheck.js > /dev/null 2>&1; sed -n 1,40p out/drawcheck_$c.txt
  python3 -I capspeed.py $c
  CLIP=$c timeout 900 node lastnames.js > /dev/null 2>&1; echo "lastnames: $(cat out/${c}_lastnames.json) $(cat out/${c}_lastsides.json 2>/dev/null)"
done
