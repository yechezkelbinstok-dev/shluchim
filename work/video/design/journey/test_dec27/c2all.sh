# all checks of clip 2's camera, pace, dates and towns side by side, then its names
S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; python3 $S/w/mk2.py >/dev/null
(bash $S/w/c2chk.sh | grep "first clip\|average\|largest\|never\|out of" | cut -c1-150 > $S/w/l1) & (timeout 110 python3 $S/w/whole.py alter_rebbe 5400 10165 $S/w/w2.json $S/w/o2.json 2>&1 | grep -v "Font\|^push\|names pl\|{}$" | cut -c1-170 > $S/w/l2) & wait; cat $S/w/l1 $S/w/l2
