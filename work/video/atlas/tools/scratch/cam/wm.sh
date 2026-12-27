# wm.sh PART TAG "CLIP F0 F1 STEP NAME"...: where a name stands, by frame
cd /home/user/shetachim/work/video/atlas; p=$1; t=$2; shift 2
for a in "$@"; do set -- $a; n="${@:5}"; echo "$1 $n: $(timeout 100 python3 tools/scratch/where_px.py $p /tmp/claude-0/s/744041121381/scratchpad/cmp/${t}_$p.npz $1 $2 $3 $4 "$n" 2>&1 | grep "^w" | grep -o "[0-9]*:.*")" & done; wait
