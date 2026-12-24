# the world clip again once paris's names are final (it opens on paris's last picture): build, then render all of it
S=/tmp/claude-0/s/744041121381/scratchpad; J=/home/user/shetachim/work/video/design/journey; R=$S/renders/v2
cd $S/jw/design; export NODE_PATH=$(npm root -g)
T0=$(date -d "2026-12-23 12:01" +%s)
while [ ! -f $J/journeys/names/log_paris.txt ] || [ $(stat -c %Y $J/journeys/names/log_paris.txt) -lt $T0 ]; do sleep 30; done
sleep 10; cp $J/journeys/world.py journeys/world.py; cp $J/journey.py $J/journey.html .
echo "== world build $(date +%H:%M)"; timeout 3000 python3 -I journey.py world > out/build_world.log 2>&1; echo "build exit $?"
s=$(date +%s); echo "== world render start $(date +%H:%M)"
NF=$(python3 -I -c "import json; print(len(json.load(open('out/world_clip.json'))['frames']['date']))"); echo "frames $NF"
CLIP=world FA=0 FB=$NF PD=$R/parts_world node $S/render_range.cjs $R/world_raw.mp4 2 > $R/world.log 2>&1
echo "world exit $? $(( $(date +%s) - s )) s"; echo WORLD_DONE $(date +%H:%M)
