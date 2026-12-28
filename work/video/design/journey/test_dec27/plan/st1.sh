S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; cp $S/w/part1_v7.json names_plan/part1.json; cp $S/w/ways1_v7.npz names_plan/ways1.npz
timeout 60 python3 $S/w/putw.py 1 0 0 6600 $S/w/w1.json $S/w/o1.json east alter_rebbe
L() { timeout 60 python3 $S/w/setland.py 1 alter_rebbe 0 "$@"; }
L 1540 2905 'AUSTRIA|1745-01-01' 2300 170 1000; L 1540 2905 'PRUSSIA|1745-01-01' 2300 410 200
L 3700 5200 'RUSSIAN EMPIRE|1745-01-01' 4500 1625 560; L 3700 5200 'POLAND–LITHUANIA|1745-01-01' 4500 330 650
L 5405 6190 'RUSSIAN EMPIRE|1745-01-01' 5750 1730 230; L 5405 6190 'POLAND–LITHUANIA|1745-01-01' 5750 560 745
