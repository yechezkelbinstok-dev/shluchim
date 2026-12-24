#!/bin/bash
# when a part is drawn: its stills of every scene and its copies for sending (60 fps, crf 21), split where one Rebbe or trip ends and the next begins
S=/tmp/claude-0/s/744041121381/scratchpad; cd $S; T=/home/user/shetachim/work/video/atlas/tools
cut() { # FILE FIRSTFRAME FRAMES OUT
  [ -e send/$4.mp4.ok ] && return; ffmpeg -v error -y -ss $(python3 -c "print(f'{$2/60:.6f}')") -i $1 -frames:v $3 -an -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -movflags +faststart send/$4.mp4 && touch send/$4.mp4.ok; }
until [ -e review/part2.done ]; do sleep 15; done
[ -e stills/p2.ok ] || { python3 $T/scenes.py sheets review/part2.mp4 stills/p2.json stills/part2 > stills/p2.log 2>&1 && touch stills/p2.ok; }
cut review/part2.mp4 0 15928 Part_2a_1929-1930; cut review/part2.mp4 15928 19447 Part_2b_1930-1947
until [ -e review1/part1.done ]; do sleep 15; done
[ -e stills/p1.ok ] || { python3 $T/scenes.py sheets review1/part1.mp4 stills/p1.json stills/part1 > stills/p1.log 2>&1 && touch stills/p1.ok; }
cut review1/part1.mp4 0 22241 Part_1a_Alter_Rebbe; cut review1/part1.mp4 22241 20346 Part_1b_Mitteler_Rebbe_to_Rebbe_Rashab; cut review1/part1.mp4 42587 10799 Part_1c_Frierdiker_Rebbe
touch send/all.done
