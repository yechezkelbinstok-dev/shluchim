#!/bin/bash
# a sheet of every finished piece, as it comes
S=/tmp/claude-0/s/744041121381/scratchpad; mkdir -p $S/sh2; cd $S/sh2
while true; do
 for d in review review1 review3; do for o in $S/$d/*.ok; do [ -e "$o" ] || continue; f=${o%.ok}; b=$d.$(basename $f .mp4); [ -e $b.done ] || { nice -n 5 bash $S/sheet.sh $f $b >/dev/null 2>&1; touch $b.done; }; done; done
 [ -e $S/review/part2.done ] && [ -e $S/review1/part1.done ] && [ -e $S/review3/part3.done ] && break; sleep 15
done
