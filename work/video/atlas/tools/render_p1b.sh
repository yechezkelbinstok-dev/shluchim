cd /tmp/claude-0/s/744041121381/scratchpad/jw/design; export NODE_PATH=$(npm root -g)
while pgrep -f render_p1.sh > /dev/null; do sleep 20; done
c=frierdiker_rebbe; s=$(date +%s); echo "== $c start $(date +%H:%M)"
timeout 3000 python3 -I journey.py $c > out/build_$c.log 2>&1 && CLIP=$c timeout 20000 node render_journey.js /tmp/claude-0/s/744041121381/scratchpad/renders/${c}_raw.mp4 3 > /tmp/claude-0/s/744041121381/scratchpad/renders/$c.log 2>&1; echo "$c exit $? $(( $(date +%s) - s )) s"
# joins: each piece blended in from the one before (the first as it is)
P="alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe"; prev=""
for c in $P; do
  if [ -z "$prev" ]; then cp /tmp/claude-0/s/744041121381/scratchpad/renders/${c}_raw.mp4 /tmp/claude-0/s/744041121381/scratchpad/renders/$c.mp4
  else timeout 3000 python3 -I /home/user/shetachim/work/video/design/journey/morph_join.py $prev $c /tmp/claude-0/s/744041121381/scratchpad/renders/$prev.mp4 /tmp/claude-0/s/744041121381/scratchpad/renders/${c}_raw.mp4 /tmp/claude-0/s/744041121381/scratchpad/renders/$c.mp4 > /tmp/claude-0/s/744041121381/scratchpad/renders/join_$c.log 2>&1; echo "join $c exit $?"; fi
  prev=$c
done
echo JOINS_DONE $(date +%H:%M)
