# goall.sh LOG CLIP ...: the upper layer (names, dots, lines, captions) of these clips over map16 on Modal, into rev20; log $S/cam/LOG.log ending END
S=/tmp/claude-0/s/744041121381/scratchpad; L=$S/cam/$1.log; shift; cd /home/user/shetachim/work/video/atlas; for c in "$@"; do rm -f $S/rev20/$c.mp4 $S/rev20/pieces/$c.*; done
python3 modal_map.py top ${CODE:-$S/frozenN} $S/map16 $S/rev20 "$@" > $L 2>&1; echo END >> $L
