S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex
(timeout 70 python3 $S/w/state.py alter_rebbe $S/w/st_c3.npz > $S/w/st3.log 2>&1; grep -i "error" $S/w/st3.log) & (timeout 70 python3 $S/w/dates.py alter_rebbe 10160 14600 > $S/w/d3.log 2>&1) & (timeout 70 python3 $S/w/path2.py alter_rebbe 10160 12400 40 > $S/w/p3.log 2>&1) & (timeout 70 python3 $S/w/pace.py alter_rebbe 10160 14520 > $S/w/pc3.log 2>&1) & wait
grep average $S/w/pc3.log; grep "largest\|never\|out of\|Error" $S/w/p3.log
