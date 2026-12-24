# render each piece as soon as its name chain step is done (its log copied into the repo after 10:08), Part 2's first
S=/tmp/claude-0/s/744041121381/scratchpad; J=/home/user/shetachim/work/video/design/journey; R=$S/renders/v2
cd $S/jw/design; export NODE_PATH=$(npm root -g)
T0=$(date -d "2026-12-23 12:01" +%s)
for c in rr1930 poland france chicago paris alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe; do
  while [ ! -f $J/journeys/names/log_$c.txt ] || [ $(stat -c %Y $J/journeys/names/log_$c.txt) -lt $T0 ]; do sleep 30; done
  sleep 5; NF=$(python3 -I -c "import json; print(len(json.load(open('out/${c}_clip.json'))['frames']['date']))")
  s=$(date +%s); echo "== $c ($NF frames) start $(date +%H:%M)"
  CLIP=$c FA=0 FB=$NF PD=$R/parts_$c node $S/render_range.cjs $R/${c}_raw.mp4 2 > $R/$c.log 2>&1
  echo "$c exit $? $(( $(date +%s) - s )) s"
done
echo RQUEUE_DONE $(date +%H:%M)
