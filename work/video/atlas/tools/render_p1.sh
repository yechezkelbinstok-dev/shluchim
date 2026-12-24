cd /tmp/claude-0/s/744041121381/scratchpad/jw/design; export NODE_PATH=$(npm root -g)
for c in alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab; do
  s=$(date +%s); echo "== $c start $(date +%H:%M)"
  timeout 14000 python3 -I journey.py $c > out/build_$c.log 2>&1 || { echo "BUILD FAILED $c"; continue; }
  CLIP=$c timeout 20000 node render_journey.js /tmp/claude-0/s/744041121381/scratchpad/renders/${c}_raw.mp4 3 > /tmp/claude-0/s/744041121381/scratchpad/renders/$c.log 2>&1; echo "$c exit $? $(( $(date +%s) - s )) s"
done
