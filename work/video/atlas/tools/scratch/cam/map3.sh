# map3.sh LOG CLIP:FROM-TO ...: draws map pieces from $S/frozenN into $S/map16 on Modal, log $S/cam/LOG.log
S=/tmp/claude-0/s/744041121381/scratchpad; L=$S/cam/$1.log; shift; cd $S/frozenN; ~/.local/bin/modal --version > /dev/null 2>&1; python3 modal_map.py map $S/frozenN $S/map16 "$@" > $L 2>&1; echo END >> $L
