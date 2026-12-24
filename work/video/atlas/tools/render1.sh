# Part 1's review copy, clip by clip in pieces of 1500 frames (a finished piece is kept: run again to go on)
cd /tmp/claude-0/s/744041121381/scratchpad/review1; W=${1:-4}; : > part1.txt
while [ ! -e ../review/part2.done ] && [ ! -e go ]; do sleep 10; done
for q in alter_rebbe:22241 mitteler_rebbe:4755 tzemach_tzedek:5207 maharash:1801 rashab:8583 frierdiker_rebbe:10799; do c=${q%:*}; n=${q#*:}
  for a in $(seq 0 3000 $((n-1))); do b=$((a+3000)); f=$c.$(printf %05d $a).mp4
    [ -s $f.ok ] || { python3 ../frozen1/clip.py $c $a $b $f $W > $f.log 2>&1 && echo ok > $f.ok; }
    echo "file '$PWD/$f'" >> part1.txt
  done
done
ffmpeg -y -v error -f concat -safe 0 -i part1.txt -c copy -movflags +faststart part1.mp4 && echo DONE > part1.done
