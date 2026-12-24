S=/tmp/claude-0/s/744041121381/scratchpad; W=$S/jw/design; cd $W; export NODE_PATH=$(npm root -g)
cp /home/user/shetachim/work/video/design/journey/journeys/world.py journeys/world.py
for sp in "$@"; do
  WSPOT="{\"UNITED\\nSTATES\": [$sp]}" timeout 3000 python3 -I journey.py world > out/build_world_try.log 2>&1 || { echo "build failed $sp"; continue; }
  echo "== spot $sp"; CLIP=world NAME="UNITED STATES" timeout 600 node $S/why_keys.cjs | python3 -I -c "
import json,sys
for L in json.load(sys.stdin):
    if L['text']=='UNITED\nSTATES': print('  shown at t=5,40,60,90,120:', L.get('_at')); print('  cuts', L.get('cuts')); print('  whys', [w[:6] for w in L.get('whys',[])])"
done
