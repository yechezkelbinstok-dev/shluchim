cd /tmp/claude-0/s/744041121381/scratchpad/review3
N=$(python3 ../frozen3/part3.py scenes 2>/dev/null | grep -o "^frames [0-9]*" | cut -d' ' -f2); W=${1:-1}; : > list.txt
for a in $(seq 0 1500 $((N-1))); do b=$((a+1500)); f=p$(printf %05d $a).mp4
  [ -s $f.ok ] || { python3 ../frozen3/part3.py film $a $b $f $W > $f.log 2>&1 && echo ok > $f.ok; }
  echo "file '$PWD/$f'" >> list.txt
done
ffmpeg -y -v error -f concat -safe 0 -i list.txt -c copy -movflags +faststart part3.mp4 && echo DONE > part3.done
