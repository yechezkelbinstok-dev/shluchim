cd /tmp/claude-0/s/938014850218/scratchpad/film
TOTAL=24094
node render4.js 4920 6024 25 > r0.log 2>&1 &
node render4.js 10988 12048 25 > r1.log 2>&1 &
node render4.js 17002 18072 25 > r2.log 2>&1 &
node render4.js 22524 $TOTAL 25 > r3.log 2>&1 &
wait
pack() { a=$1; b=$2; s=$a; while [ $s -le $b ]; do e=$((s+999)); [ $e -gt $b ] && e=$b; n=$((e-s+1));
  ffmpeg -v error -y -framerate 25 -start_number $s -i frames/f%05d.jpg -frames:v $n -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p segs/s$(printf %05d $s).mp4 || { echo FAIL $s; exit 1; }
  rm -f $(seq -f "frames/f%05g.jpg" $s $e); s=$((e+1)); done; }
pack 4920 6023; pack 10988 12047; pack 17002 18071; pack 22524 $((TOTAL-1))
ls segs/*.mp4 | sort | sed "s/^/file '/; s/$/'/" > segs.txt
ffmpeg -v error -y -f concat -safe 0 -i segs.txt -c copy video_only.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video_only.mp4)
ffmpeg -v error -y -i video_only.mp4 -stream_loop -1 -i "/home/user/shetachim/work/video/music/Clear Air - Somewhere Sunny.mp3" -map 0:v -map 1:a -t $D -af "afade=t=in:d=2,afade=t=out:st=$(python3 -c "print($D-3)"):d=3" -c:v copy -c:a aac -b:a 160k -movflags +faststart film_v1.mp4
ls -la film_v1.mp4; echo dur $D
