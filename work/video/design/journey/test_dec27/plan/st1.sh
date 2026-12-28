S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; cp $S/w/part1_v7.json names_plan/part1.json; cp $S/w/ways1_v7.npz names_plan/ways1.npz
timeout 60 python3 $S/w/putw.py 1 0 0 5934 $S/w/w1.json $S/w/o1.json east alter_rebbe
timeout 60 python3 $S/w/setland.py 1 alter_rebbe 0 1540 2930 'AUSTRIA|1745-01-01' 2300 170 1000; timeout 60 python3 $S/w/setland.py 1 alter_rebbe 0 1540 2930 'PRUSSIA|1745-01-01' 2300 410 200; timeout 60 python3 $S/w/setland.py 1 alter_rebbe 0 3300 5934 'AUSTRIA|1745-01-01' 3900 195 905
