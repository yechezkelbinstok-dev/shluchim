#!/bin/bash
# the country-name pipeline for one piece: build, record the names drawn, plan, build, ask the page which planned stretches
# it would not name, plan again without them, build and check; the plan is copied back into the repo (journeys/names)
W=${W:-/tmp/claude-0/s/744041121381/scratchpad/jw/design}; J=/home/user/shetachim/work/video/design/journey
cd $W; export NODE_PATH=$(npm root -g); mkdir -p journeys/names
for c in "$@"; do
  cp $J/journeys/$c.py journeys/; cp $J/journey.py $J/journey.html $J/nameplan2.py $J/whys_all.js .; rm -f out/whys_$c.json
  # (an old clip must never stand in for a failed build: Dec 20, poland, france, chicago and paris planned nothing)
  rm -f out/${c}_clip.json
  echo "== $c build 1"; timeout 2500 python3 -I journey.py $c > out/build_$c.log 2>&1; e=$?; echo "exit $e"
  if [ $e != 0 ] || [ ! -s out/${c}_clip.json ]; then echo "BUILD FAILED: $c"; tail -5 out/build_$c.log; exit 1; fi
  CLIP=$c timeout 1500 node dumpdraw.js > /dev/null 2>&1
  for pass in 1 2; do
    echo "== $c plan $pass"; JDIR=$J timeout 7000 python3 -I $J/nameplan2.py $c $J/journeys/names/cfg/$c.json 2>&1 | grep -v "^    \[\|dbg"
    cp $J/journeys/names/$c.json journeys/names/ 2>/dev/null
    if [ $pass = 1 ]; then timeout 2500 python3 -I journey.py $c > out/build_$c.log 2>&1 || { echo "BUILD FAILED: $c (after plan 1)"; tail -5 out/build_$c.log; exit 1; }; CLIP=$c timeout 900 node whys_all.js > /dev/null 2>&1; fi
  done
  bash $J/buildchain2.sh $c
  CLIP=$c timeout 900 node whys_all.js > /dev/null 2>&1
  CLIP=$c timeout 1500 node dumpdraw.js > /dev/null 2>&1
  python3 -I $J/namegaps.py $c 2>&1 | grep -v Deprec | grep -v utcfrom
done
