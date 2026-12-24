#!/bin/bash
# the map alone of Parts 1 and 2, in pieces; what is there already is left alone
S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/map
nice -n 8 python3 $S/frozen5m/layers.py map $S/map 4 rashab alter_rebbe frierdiker_rebbe tzemach_tzedek mitteler_rebbe rr1930 poland france chicago paris maharash && echo ALLDONE
