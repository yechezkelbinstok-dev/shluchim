# short.sh CODEDIR MAPDIR CLIP FROM TO OUTPREFIX: a piece of a clip drawn here, 500 frames a process, 4 at a time
S=/tmp/claude-0/s/744041121381/scratchpad; cd $1; for a in $(seq $4 500 $(($5-1))); do echo $a; done | xargs -P 4 -I{} sh -c "python3 layers.py top $2 $3 {} \$(({}+500)) $6.\$(printf %05d {}).mp4 1 > $6.{}.log 2>&1"; echo END > $6.done
