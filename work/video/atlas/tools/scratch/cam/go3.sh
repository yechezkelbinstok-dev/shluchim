cd /home/user/shetachim/work/video/atlas
for c in $2 $3 $4; do rm -f /tmp/claude-0/s/744041121381/scratchpad/rev20/$c.mp4; done
python3 modal_map.py top /tmp/claude-0/s/744041121381/scratchpad/frozenN /tmp/claude-0/s/744041121381/scratchpad/map16 /tmp/claude-0/s/744041121381/scratchpad/rev20 $2 $3 $4 > /tmp/claude-0/s/744041121381/scratchpad/cam/$1.log 2>&1
echo END >> /tmp/claude-0/s/744041121381/scratchpad/cam/$1.log
